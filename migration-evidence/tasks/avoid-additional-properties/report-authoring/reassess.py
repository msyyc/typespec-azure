"""Reassess frozen arm-no-record evidence without compiling or emitting specs."""

from __future__ import annotations

import argparse
import collections
import gzip
import hashlib
import io
import json
import math
import re
import tarfile
from pathlib import Path

ARCHIVE_003_SHA = "664befed33f067f97ef681fcf39c19bf1f2f8be92da693d634319d39dabea105"
ARCHIVE_005_SHA = "402fae41cb4a588a22b1d0d24e47aa5376c6aea8e3f4aa9c1e740dfa6628e966"
METADATA_SHA = "a148f7958f9f4917eada68bc6116e01b35cc31bf8b3c983cbae66af97321a44b"
BASELINE_ID = "7eebd1aed4f40d8305c29be3ecbf6b4ee4585db2f4b3b1b4fe5c800fac7583d8"
RULE_DOC = "https://github.com/Azure/azure-openapi-validator/blob/55717c46eebaa1e25b403510c9f131f3aaa395e9/docs/avoid-additional-properties.md"
EXEMPT_KEYS = frozenset(("tags", "delegatedResources", "userAssignedIdentities"))
REVIEWED_GROUPS = frozenset(
    ("resource-properties-fallback", "deviceregistry", "patch-multiplicity", "selector-collision")
)


def canonical(value):
    return json.dumps(value, ensure_ascii=True, sort_keys=True, separators=(",", ":"))


def digest(data):
    return hashlib.sha256(data).hexdigest()


def case_id(kind, key):
    return kind + "-" + digest(canonical(key).encode("utf-8"))[:20]


def truthy(value):
    return value is not None and value is not False and not (
        isinstance(value, (str, int, float)) and value in ("", 0)
    )


def schema_position(path):
    if len(path) < 2 or path[0] != "definitions":
        return False
    index = 2
    while index < len(path):
        token = path[index]
        if token == "properties" and index + 1 < len(path):
            index += 2
        elif token in ("items", "additionalProperties", "not"):
            index += 1
        elif (
            token in ("allOf", "anyOf", "oneOf")
            and index + 1 < len(path)
            and isinstance(path[index + 1], int)
        ):
            index += 2
        else:
            return False
    return True


def lookup(document, path):
    current = document
    for token in path:
        if isinstance(current, dict) and token in current:
            current = current[token]
        elif isinstance(current, list) and isinstance(token, int) and 0 <= token < len(current):
            current = current[token]
        else:
            return None
    return current


def swagger_key(row):
    return row["project"], row["rule"], tuple(row["path"])


def typespec_key(row):
    diagnostic = row["diagnostic"]
    return tuple(
        [row["project"]]
        + [
            diagnostic.get(key)
            for key in ("sourceFile", "line", "column", "rule", "message")
        ]
    )


class Archive:
    def __init__(self, path, expected_sha):
        self.sha256 = digest(path.read_bytes())
        assert self.sha256 == expected_sha, path.name
        self.archive = tarfile.open(path, "r:gz")
        self.members = {}

    def load(self, name):
        member = self.archive.getmember(name)
        assert member.isfile(), name
        data = self.archive.extractfile(member).read()
        self.members[name] = {"bytes": len(data), "sha256": digest(data)}
        return json.loads(data)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive-003", type=Path, required=True)
    parser.add_argument("--archive-005", type=Path, required=True)
    parser.add_argument("--baseline", type=Path, required=True)
    parser.add_argument("--dataset", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--verify-published", type=Path)
    args = parser.parse_args()
    assert not args.output.exists(), "Use a new output directory."

    a003 = Archive(args.archive_003, ARCHIVE_003_SHA)
    a005 = Archive(args.archive_005, ARCHIVE_005_SHA)
    raw = a003.load("observations/swagger-member-observations.json")
    sources = {
        row["observationId"]: row
        for row in a003.load("observations/source-excerpts.json")
    }
    ledger = a005.load("area/attribution-004/classification-006/scoped-ledger.json")
    original = a005.load("area/attribution-004/classification-006/summary.json")
    gaps = a005.load("results/count-gap-details-006.json")
    file_hashes = a005.load("inputs/used-swagger-hashes.json")
    metadata_bytes = (args.dataset / "_meta.json").read_bytes()
    assert digest(metadata_bytes) == METADATA_SHA
    metadata = json.loads(metadata_bytes)
    assert metadata["complete"] and metadata["specsCommit"] == original["frozenSpecs"]
    projects = {row["sourcePath"]: row for row in metadata["projects"]}
    assert len(projects) == 490 and all(
        row["compileStatus"] == "success" for row in projects.values()
    )
    baseline_bytes = args.baseline.read_bytes()
    baseline = json.loads(baseline_bytes)
    producer_json = json.dumps(baseline, ensure_ascii=False, separators=(",", ":"))
    assert digest(producer_json.encode("utf-8")) == BASELINE_ID
    hashes = {
        row["file"].replace("\\", "/"): row["sha256"]
        for row in baseline["files"]
    }
    assert len(hashes) == len(baseline["files"])
    subset_hashes = {
        row["path"]: row["sha256"]
        for key in ("primaryFiles", "sharedSourceCorroborationFiles")
        for row in file_hashes[key]
    }
    assert all(hashes.get(name) == value for name, value in subset_hashes.items())
    documents = {}
    version_proofs = {}

    def document(filename):
        if filename not in documents:
            path = args.dataset.joinpath(*filename.split("/"))
            data = path.read_bytes()
            assert filename in hashes and digest(data) == hashes[filename], filename
            documents[filename] = json.loads(data)
        return documents[filename]

    def selected_latest_source_proof(project, meta, extended):
        if project not in version_proofs:
            filename = projects[project]["typespecPath"] + "/main.tsp"
            data = args.dataset.joinpath(*filename.split("/")).read_bytes()
            assert digest(data) == hashes[filename]
            text = data.decode("utf-8-sig")
            text = re.sub(r"/\*.*?\*/|//[^\n]*", "", text, flags=re.DOTALL)
            namespace = re.search(r"\bnamespace\s+([A-Za-z0-9_.]+)\s*[;{]", text)
            enum = re.search(r"\benum\s+Versions\s*\{([^}]+)\}", text)
            assert namespace and enum and re.search(r"@versioned\s*\(\s*Versions\s*\)", text)
            members = re.findall(r'\b([A-Za-z0-9_]+)\s*:\s*"([^"]+)"', enum[1])
            assert members
            version_proofs[project] = {
                "file": filename,
                "sha256": hashes[filename],
                "serviceNamespace": namespace[1],
                "orderedMembers": members,
            }
        proof = version_proofs[project]
        selected_name, selected_value = proof["orderedMembers"][-1]
        available = meta["availability"]
        assert proof["serviceNamespace"] == meta["owner"]["namespace"]
        assert selected_value == projects[project]["apiVersion"] == available["selectedVersionValue"]
        assert selected_name == available["selectedEnumMember"]
        order = [value for name, value in proof["orderedMembers"]]
        history = extended.get("historicalPropertyTypes") or []
        assert history and all(
            item["version"] in order and order.index(item["version"]) < len(order) - 1
            for item in history
        )
        return {
            **proof,
            "selectedMember": selected_name,
            "selectedValue": selected_value,
            "historicalTypeVersions": [item["version"] for item in history],
            "currentSourceTypeActiveAtSelectedLatestVersion": True,
        }

    shared = {
        row["project"]: row["evidence"]["retainedCorroboratingSharedAsset"]
        for row in gaps["projects"]
        if row["cause"] == "shared-compute-identity-schema-fallback"
    }
    swagger_groups = collections.defaultdict(list)
    for row in raw:
        swagger_groups[swagger_key(row)].append(row)
    swagger_cases = {}
    for key, observations in swagger_groups.items():
        project, rule, path = key
        candidates = projects[project]["swaggerFiles"][:]
        if project in shared:
            candidates.append(shared[project]["asset"])
        witnesses = []
        for filename in candidates:
            node = lookup(document(filename), path)
            if (
                isinstance(node, dict)
                and truthy(node.get("additionalProperties"))
                and path[-1] not in EXEMPT_KEYS
            ):
                witnesses.append(
                    {
                        "file": filename,
                        "sha256": hashes[filename],
                        "type": node.get("type"),
                    }
                )
        assert witnesses, key
        schema_check = schema_position(path)
        if schema_check:
            assert any(row["type"] == "object" for row in witnesses), key
        else:
            assert path[-1] == "properties", key
        reference_pending = (
            project in shared and list(path) == shared[project]["path"]
        ) or (
            project == "specification/security/resource-manager/Microsoft.Security/Security/BatchPricingsAPI"
            and list(path) == [
                "definitions", "Extension", "properties", "additionalExtensionProperties"
            ]
        )
        swagger_cases[key] = {
            "id": case_id("swagger", key),
            "project": project,
            "path": list(path),
            "check": "dictionary-schema" if schema_check else "literal-property-name",
            "validity": "pending-predefined-reference-exception" if reference_pending else "valid",
            "rawOccurrences": len(observations),
            "witnesses": witnesses,
        }

    union_checks = []
    revised = {}
    native_groups = collections.defaultdict(list)
    for row in ledger:
        scope = row["scope"]
        meta = row.get("semanticMetadata") or {}
        extended = meta.get("extended") or {}
        owner = meta.get("owner") or {}
        prefix = row.get("evidence", {}).get("expectedPrefix")
        if scope == "included":
            if meta:
                assert meta.get("dictionaryPaths") or meta.get("resourceBodyDictionaryPaths")
                assert any(
                    schema_position(witness["path"])
                    and witness["truthy"]
                    and not witness["nameExempt"]
                    for witness in row["evidence"]["wireWitnesses"]
                ), row["observationId"]
            else:
                assert row["evidence"]["priorEvidenceGroup"] in REVIEWED_GROUPS
                assert row["observationId"] in sources
        first_types = extended.get("firstDictionaryTypes") or []
        if (
            scope == "unassessed"
            and meta.get("targetKind") == "ModelProperty"
            and meta.get("typeKind") == "Union"
            and meta.get("typeName") == "string | Record<unknown>"
            and meta.get("dictionaryPaths") == [[]]
            and (meta.get("availability") or {}).get("state") == "Available"
            and prefix
            and prefix[:2] == ["definitions", owner.get("schemaName")]
            and first_types
            and all(
                item.get("inline") is True
                and not any(
                    item.get(field)
                    for field in ("friendlyName", "autorestReference", "externalTypeReference")
                )
                for item in first_types
            )
            and row["evidence"].get("possibleForcedRecordRoots") == []
        ):
            candidates = []
            for filename in projects[row["project"]]["swaggerFiles"]:
                node = lookup(document(filename), prefix)
                if isinstance(node, dict) and set(node) <= {"description", "readOnly", "title"}:
                    candidates.append(
                        {"file": filename, "sha256": hashes[filename], "path": prefix, "schema": node}
                    )
            if candidates:
                version_proof = selected_latest_source_proof(row["project"], meta, extended)
                union_checks.append(
                    {
                        "observationId": row["observationId"],
                        "project": row["project"],
                        "originalScope": row["scope"],
                        "scopeChanged": False,
                        "nativePredicate": "structural-dictionary-branch-confirmed",
                        "independentValidity": "confirmed-active-source-policy-violation",
                        "versionEvidence": version_proof,
                        "reason": "The direct selected owner/property is an untyped schema, not a truthy additionalProperties node. This does not establish the absence of every generated/canonical representation; whole-owner correspondence remains pending.",
                        "sourceType": meta["typeName"],
                        "witnesses": candidates,
                    }
                )
        revised[row["observationId"]] = scope
        native_groups[typespec_key(row)].append(row)

    source_valid_ids = {row["observationId"] for row in union_checks}
    native_cases = {}
    edges = set()
    for key, observations in native_groups.items():
        scopes = {revised[row["observationId"]] for row in observations}
        status = (
            "confirmed-valid-shared-policy" if (
                "included" in scopes
                or any(row["observationId"] in source_valid_ids for row in observations)
            )
            else "pending-shared-policy" if "unassessed" in scopes
            else "outside-shared-policy"
        )
        native_id = case_id("typespec", key)
        native_cases[key] = {
            "id": native_id,
            "project": key[0],
            "sourceFile": key[1],
            "line": key[2],
            "column": key[3],
            "rule": key[4],
            "message": key[5],
            "status": status,
            "rawObservationIds": [row["observationId"] for row in observations],
        }
        for row in observations:
            if revised[row["observationId"]] != "included":
                continue
            for witness in row.get("evidence", {}).get("wireWitnesses", []):
                wire_key = row["project"], "AvoidAdditionalProperties", tuple(witness["path"])
                if (
                    wire_key in swagger_cases
                    and swagger_cases[wire_key]["validity"] == "valid"
                    and witness["truthy"]
                    and not witness["nameExempt"]
                ):
                    edges.add((swagger_cases[wire_key]["id"], native_id))

    confirmed = [row for row in native_cases.values() if row["status"] == "confirmed-valid-shared-policy"]
    pending = [row for row in native_cases.values() if row["status"] == "pending-shared-policy"]
    valid_swagger = [row for row in swagger_cases.values() if row["validity"] == "valid"]
    pending_swagger = [
        row for row in swagger_cases.values()
        if row["validity"] == "pending-predefined-reference-exception"
    ]
    paired_swagger = {pair[0] for pair in edges}
    paired_native = {pair[1] for pair in edges}
    literal_name_cases = {
        row["id"] for row in valid_swagger
        if row["check"] == "literal-property-name"
    }
    assert not literal_name_cases & paired_swagger
    counts = collections.Counter(revised.values())
    inventory = []
    for project, record in projects.items():
        prefix = record["typespecPath"] + "/"
        for filename in record["typespecFiles"]:
            if not filename.endswith(".tsp"):
                continue
            assert filename.startswith(prefix)
            data = args.dataset.joinpath(*filename.split("/")).read_bytes()
            assert digest(data) == hashes[filename], filename
            inventory.append(
                {
                    "project": project,
                    "sourcePath": project + "/" + filename[len(prefix):],
                    "snapshotPath": filename,
                    "sha256": hashes[filename],
                }
            )
    assert len(inventory) == len({row["snapshotPath"] for row in inventory}) == 4338
    assert len({row["sourcePath"] for row in inventory}) == 4338
    assert len(raw) == 1535 and len(ledger) == 1964
    assert len(swagger_cases) == 1121 and len(valid_swagger) == 1117
    assert len(pending_swagger) == 4 and len(literal_name_cases) == 9
    assert len(native_cases) == 1865 and len(confirmed) == 1065
    assert len(union_checks) == 8 and len(pending) == 13
    assert len(paired_swagger) == 1025 and len(paired_native) == 1001
    assert counts == {"included": 1113, "excluded": 825, "unassessed": 26}
    assert collections.Counter(row["capture"] for row in ledger) == {
        "rawDiagnostics": 131, "suppressedDiagnostics": 1833
    }
    copied_groups = {
        typespec_key(row) for row in ledger
        if row["reasonCode"] == "local-reference-wire-witness"
    }
    assert len(copied_groups) == 4
    assert all(
        any(
            row["scope"] == "included" and row["reasonCode"] == "exact-semantic-wire-witness"
            for row in native_groups[key]
        )
        for key in copied_groups
    )

    project_counts = []
    for project in projects:
        local = [row for row in ledger if row["project"] == project]
        scope = collections.Counter(revised[row["observationId"]] for row in local)
        swagger_count = sum(row["project"] == project for row in raw)
        project_counts.append(
            {
                "project": project,
                "swaggerRaw": swagger_count,
                "typeSpecIncluded": scope["included"],
                "typeSpecExcluded": scope["excluded"],
                "typeSpecPending": scope["unassessed"],
                "typeSpecImpacted": bool(local),
                "differenceBounds": [
                    swagger_count - scope["included"] - scope["unassessed"],
                    swagger_count - scope["included"],
                ],
            }
        )
    direct_union_ids = {row["observationId"] for row in union_checks}
    pending_rows = []
    for row in ledger:
        if revised[row["observationId"]] != "unassessed":
            continue
        meta = row["semanticMetadata"]
        owner = meta.get("owner") or {}
        prefix = row["evidence"].get("expectedPrefix")
        kind = meta["targetKind"]
        if row["observationId"] in direct_union_ids:
            question = (
                "Independent source validity is confirmed: the selected service version is "
                "the last declared enum member, after every recorded type change, and the "
                "source field has a Record branch. The direct wire property is untyped. Need the actual "
                "selected serialization/operation ownership of the Record branch, including "
                "possible generated or canonical representations, before claiming an exact "
                "cross-linter pairing or additional unmatched coverage. Raw scope is unchanged."
            )
        elif kind == "UnionVariant":
            question = (
                f"Need the selected serialized branch/use-site for union {meta.get('unionName')}; "
                "its computed definition root is absent. A generic dictionary variant is not "
                "paired by name alone."
            )
        elif not prefix or (
            (meta.get("extended") or {}).get("ownerSerialization") or {}
        ).get("inline"):
            question = (
                f"Need the actual selected operation/parent schema for the anonymous or inline "
                f"owner of {meta.get('targetName')}; preserve exact source-property ancestry and "
                "version/name guards. A source location is not emitted-owner identity."
            )
        else:
            target_name = owner.get("fullName")
            if kind != "Model":
                target_name = f"{target_name}.{meta.get('targetName')}"
            question = (
                f"Need an actual selected operation-to-schema or emitter projection relation "
                f"for {target_name}; "
                f"the literal {owner.get('schemaName')} definition is absent. "
                "Do not substitute a similarly named definition."
            )
        selected = []
        for filename in projects[row["project"]]["swaggerFiles"]:
            doc = document(filename)
            selected.append(
                {
                    "file": filename,
                    "sha256": hashes[filename],
                    "computedOwnerPresent": bool(prefix and lookup(doc, prefix[:2]) is not None),
                    "computedTargetPresent": bool(prefix and lookup(doc, prefix) is not None),
                }
            )
        pending_rows.append(
            {
                "observationId": row["observationId"],
                "project": row["project"],
                "target": row["diagnostic"],
                "targetKind": meta["targetKind"],
                "owner": owner.get("fullName"),
                "caseId": native_cases[typespec_key(row)]["id"],
                "groupAlreadyConfirmed": native_cases[typespec_key(row)]["status"]
                == "confirmed-valid-shared-policy",
                "selectedApiVersion": projects[row["project"]]["apiVersion"],
                "expectedPrefix": prefix,
                "dictionaryPaths": meta.get("dictionaryPaths"),
                "sourceType": meta.get("typeName"),
                "selectedSchemaChecks": selected,
                "missingEvidence": question,
            }
        )
    coverage_min = len(paired_swagger) / (len(valid_swagger) + len(pending_swagger))
    coverage_max = (len(valid_swagger) - len(literal_name_cases)) / len(valid_swagger)
    summary = {
        "method": "Saved C2/003 plus attribution005/class006 reassessment; no compiler, emitter, corpus, CI or production edits.",
        "assessmentSource": original["sourceCommit"],
        "specsCommit": original["frozenSpecs"],
        "archive003Sha256": a003.sha256,
        "archive005Sha256": a005.sha256,
        "datasetMetadataSha256": METADATA_SHA,
        "baselineContentIdentity": BASELINE_ID,
        "baselineFileSha256": digest(baseline_bytes),
        "reassessmentHelperSha256": digest(Path(__file__).read_bytes()),
        "sealedBaselineFileIndexEntries": len(hashes),
        "verifiedUsedSwaggerFiles": len(documents),
        "verifiedSourceSnapshotFiles": len(inventory),
        "inputMembers": {"003": a003.members, "005": a005.members},
        "requirement": {
            "swaggerDocumentation": RULE_DOC,
            "literalNameBehavior": "The original documentation explicitly marks a property named additionalProperties invalid; the selector reports its containing properties map even for a non-dictionary field value.",
            "literalNameGroups": len(literal_name_cases),
            "literalNameCasesAreAutomaticallyFalsePositives": False,
            "selectedTypeSpecRuleIndependentlyForbidsLiteralName": False,
            "typeSpecEvidence": "Source inspection of frozen arm-no-record: modelProperty calls containsRecord on the value type; a scalar value is rejected by its type-kind guard without inspecting the property name. No new compiler/control run is claimed.",
            "distinguishingCase": {
                "schema": {
                    "type": "object",
                    "properties": {"additionalProperties": {"type": "string"}},
                },
                "swaggerParentPredicateBySource": True,
                "typeSpecScalarContainsRecordBySource": False,
                "execution": "source reasoning only; not a new Swagger or TypeSpec execution",
            },
            "referenceException": "Original documentation permits predefined references such as common-types. The three Compute shared identities and one BatchPricings external key require an explicit applicability/ownership decision; do not assume valid findings or false positives from external-source cause alone.",
        },
        "grouping": {
            "swagger": ["project", "rule", "literal JSON path without input-file component"],
            "typeSpec": ["project", "retained sourceFile", "line", "column", "rule", "message"],
            "unit": "declared key with at least one valid finding, not individual defects or a raw-occurrence deduplication",
        },
        "coverage": {
            "swaggerValidGroups": len(valid_swagger),
            "swaggerValidityPendingGroups": len(pending_swagger),
            "swaggerValidGroupBounds": [
                len(valid_swagger), len(valid_swagger) + len(pending_swagger)
            ],
            "typeSpecConfirmedValidGroups": len(confirmed),
            "typeSpecGroupsWithRetainedWireValidityWitness": sum(
                any(row["scope"] == "included" for row in observations)
                for observations in native_groups.values()
            ),
            "typeSpecGroupsWithAdditionalActiveSourceValidity": len(source_valid_ids),
            "typeSpecPendingOnlyGroups": len(pending),
            "typeSpecValidGroupBounds": [len(confirmed), len(confirmed) + len(pending)],
            "countedKeyDifferenceBounds": [
                len(valid_swagger) - len(confirmed) - len(pending),
                len(valid_swagger) + len(pending_swagger) - len(confirmed),
            ],
            "impactedCompiledProjects": sum(row["typeSpecImpacted"] for row in project_counts),
            "projectSnapshotTypeSpecFiles": len(inventory),
            "fileBasis": "Unique .tsp files in the frozen 490-project source snapshot manifest. Excludes installed libraries and generator-excluded output directories; shared imports outside these snapshots are not an exhaustive compiler-input closure.",
        },
        "correspondence": {
            "pairedSwaggerValidKeys": len(paired_swagger),
            "pairedTypeSpecValidKeys": len(paired_native),
            "unpairedSwaggerObservedKeys": len(swagger_cases) - len(paired_swagger),
            "unpairedTypeSpecObservedKeys": len(native_cases) - len(paired_native),
            "uncoveredLiteralNameSwaggerKeys": sorted(literal_name_cases),
            "referenceExceptionPendingSwaggerKeys": sorted(row["id"] for row in pending_swagger),
            "validSwaggerKeysAwaitingPairing": len(valid_swagger) - len(paired_swagger) - len(literal_name_cases),
            "confirmedTypeSpecKeysAwaitingPairing": len(confirmed) - len(paired_native),
            "candidateAdditionalUnionGroups": len(direct_union_ids),
            "additionalUnionGroupsConfirmed": 0,
            "validKeyCoverageFractions": [
                [len(paired_swagger), len(valid_swagger) + len(pending_swagger)],
                [len(valid_swagger) - len(literal_name_cases), len(valid_swagger)],
            ],
            "outwardRoundedPercentageBounds": [
                math.floor(coverage_min * 10000) / 100,
                math.ceil(coverage_max * 10000) / 100,
            ],
            "metricIsOperationLevelRecall": False,
        },
        "raw": {
            "swagger": len(raw),
            "typeSpec": len(ledger),
            "originalScopeCounts": original["scopeCounts"],
            "reassessedScopeCounts": dict(counts),
            "reassessedOriginalPolicyRawBounds": [counts["included"], counts["included"] + counts["unassessed"]],
            "reassessedRawDifferenceBounds": [
                len(raw) - counts["included"] - counts["unassessed"],
                len(raw) - counts["included"],
            ],
            "occurrencesDiscarded": 0,
        },
        "directUnionWireChecks": union_checks,
        "pendingOccurrences": pending_rows,
        "retainedLimits": {
            "copiedOwnerOccurrences": 25,
            "copiedOwnerLocationGroups": 4,
            "ordinaryValidWitnessPresentInEachCopiedOwnerGroup": True,
            "duplicateOwnerWarningPolicyApproved": False,
            "sourceWorkflowPauseAndUnrunCheckpointBUnchanged": True,
        },
    }
    args.output.mkdir(parents=True)
    outputs = {
        "summary.json": summary,
        "case-ledger.json.gz": {
            "swagger": sorted(swagger_cases.values(), key=lambda row: row["id"]),
            "typeSpec": sorted(native_cases.values(), key=lambda row: row["id"]),
            "confirmedEdges": [
                {"swagger": swagger, "typeSpec": native}
                for swagger, native in sorted(edges)
            ],
        },
        "project-counts.json": project_counts,
        "input-files.json.gz": {
            "datasetMetadataSha256": METADATA_SHA,
            "basis": summary["coverage"]["fileBasis"],
            "uniqueTypeSpecFiles": len(inventory),
            "files": sorted(inventory, key=lambda row: row["sourcePath"]),
        },
    }
    receipt = {}
    for name, value in outputs.items():
        raw_data = (json.dumps(value, ensure_ascii=True, indent=2) + "\n").encode("utf-8")
        data = raw_data
        if name.endswith(".gz"):
            buffer = io.BytesIO()
            with gzip.GzipFile(fileobj=buffer, mode="wb", filename="", mtime=0) as compressed:
                compressed.write(raw_data)
            data = buffer.getvalue()
        (args.output / name).write_bytes(data)
        receipt[name] = {
            "bytes": len(data),
            "sha256": digest(data),
            "uncompressedBytes": len(raw_data),
            "canonicalJsonSha256": digest(canonical(value).encode("utf-8")),
        }
    (args.output / "generated-receipt.json").write_text(
        json.dumps(receipt, indent=2) + "\n", encoding="utf-8", newline="\n"
    )
    if args.verify_published:
        published = json.loads(
            (args.verify_published / "published-receipt.json").read_text(encoding="utf-8")
        )
        for name, value in outputs.items():
            path = args.verify_published / name
            actual_bytes = path.read_bytes()
            assert digest(actual_bytes) == published["files"][name]["publishedSha256"], name
            parsed_bytes = gzip.decompress(actual_bytes) if name.endswith(".gz") else actual_bytes
            actual = json.loads(parsed_bytes)
            assert canonical(actual) == canonical(value), name
            assert (
                digest(canonical(actual).encode("utf-8"))
                == published["files"][name]["canonicalJsonSha256"]
            ), name
        print("Published bytes and complete regenerated JSON values verified.")
    print(json.dumps({"coverage": summary["coverage"], "correspondence": summary["correspondence"], "files": receipt}, indent=2))


if __name__ == "__main__":
    main()
