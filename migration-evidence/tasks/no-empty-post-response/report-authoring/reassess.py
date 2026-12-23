"""Reassess frozen PostResponseCodes evidence without compiler or linter execution."""

import argparse
import collections
import gzip
import hashlib
import json
import pathlib
import zipfile

BASELINE_SHA = "b020ed9a5107a729553875838d0d7e0f8dcf116178199eb2c10eda548802d78a"
METADATA_SHA = "a148f7958f9f4917eada68bc6116e01b35cc31bf8b3c983cbae66af97321a44b"
NATIVE_ARCHIVE_SHA = "e35b7a0f6ca634f8455019de9113d8a6852ec8437ac3b480356e48f5179bd748"
RULE = "@azure-tools/typespec-azure-resource-manager/no-empty-post-response"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read(path):
    data = path.read_bytes()
    return json.loads(gzip.decompress(data) if path.suffix == ".gz" else data)


def pack(value):
    return gzip.compress(json.dumps(value, separators=(",", ":"), ensure_ascii=False).encode(), mtime=0)


def truthy(value):
    return isinstance(value, (dict, list)) or bool(value)


def key(row):
    return row["project"], row["sourceDocument"], row["apiVersion"], tuple(row["path"]), row["message"]


def wire_key(row):
    return row["project"], row["sourceDocument"], row["apiVersion"], tuple(row["path"])


def diagnostic_key(row):
    return tuple(row.get(name) for name in ("rule", "message", "sourceFile", "line", "column"))


def empty200(responses):
    return any(
        row["statusCodes"] == 200 and any(not item["hasBody"] or item["bodyIsVoid"] for item in row["variants"])
        for row in responses
    )


def predicates(node):
    responses = node.get("responses") or {}
    codes = set(responses)
    selected = truthy(responses.get("202")) or node.get("x-ms-long-running-operation") is True or truthy(node.get("x-ms-long-running-operation-options"))
    marker = node.get("x-ms-long-running-operation") is True
    early = selected and not marker
    return {
        "async-marker": early,
        "async-status-set": selected and marker and codes not in ({"202", "200", "default"}, {"202", "204", "default"}),
        "sync-status-set": not selected and codes not in ({"200", "default"}, {"204", "default"}),
        "missing-200-schema": not early and truthy(responses.get("200")) and not truthy(responses["200"].get("schema")),
        "202-schema": not early and truthy(responses.get("202", {}).get("schema")),
        "204-schema": not early and truthy(responses.get("204", {}).get("schema")),
    }, selected


def prepare(args, task):
    assert digest(args.baseline.read_bytes()) == BASELINE_SHA
    baseline = read(args.baseline)
    hashes = {row["file"].replace("\\", "/"): row["sha256"] for row in baseline["files"]}
    metadata_bytes = (args.dataset / "_meta.json").read_bytes()
    assert digest(metadata_bytes) == METADATA_SHA
    metadata = json.loads(metadata_bytes)
    saved = read(args.saved_assessment)
    analysis = task / "runs/run-2-20261221-55820832/analysis"
    native = read(analysis / "native-operation-correspondence.json")["records"]
    owned = read(analysis / "owned-swagger-correspondence.json")["records"]
    assert digest(args.native_archive.read_bytes()) == NATIVE_ARCHIVE_SHA
    counts = {}
    with zipfile.ZipFile(args.native_archive) as archive:
        for index in range(490):
            result = json.loads(archive.read(f"run/native-{index}.json"))
            assert result["status"] == "success" and not result["suppressedDiagnostics"]
            assert result["suppressionReconciliation"]["unmatchedConfiguredCount"] == 0
            actual = collections.Counter(diagnostic_key(row) for row in result["rawDiagnostics"])
            retained = collections.Counter(diagnostic_key(row["diagnostic"]) for row in native if row["project"] == result["project"])
            assert actual == retained, result["project"]
            counts[result["project"]] = len(result["rawDiagnostics"])
    documents = {}
    wires = {}
    for row in saved["observations"]:
        filename = row["sourceDocument"]
        if filename not in documents:
            data = args.dataset.joinpath(*filename.split("/")).read_bytes()
            assert digest(data) == hashes[filename], filename
            documents[filename] = json.loads(data)
        node = documents[filename]
        for token in row["path"]:
            node = node[token]
        assert not any(isinstance(value, dict) and "$ref" in value for value in node.get("responses", {}).values())
        wire = wire_key(row)
        wires[wire] = {
            "project": row["project"], "sourceDocument": filename, "sourceDocumentSha256": hashes[filename],
            "apiVersion": row["apiVersion"], "path": row["path"],
            "operation": {name: node[name] for name in ("operationId", "responses", "x-ms-long-running-operation", "x-ms-long-running-operation-options") if name in node},
        }
    inventory = []
    for project in metadata["projects"]:
        prefix = project["typespecPath"] + "/"
        for filename in project["typespecFiles"]:
            if not filename.endswith(".tsp"):
                continue
            assert filename.startswith(prefix)
            assert digest(args.dataset.joinpath(*filename.split("/")).read_bytes()) == hashes[filename]
            inventory.append({
                "project": project["sourcePath"], "snapshotPath": filename,
                "sourcePath": project["sourcePath"] + "/" + filename[len(prefix):],
                "sha256": hashes[filename],
            })
    assert len(documents) == 146 and len(wires) == 726 and len(inventory) == 4338
    historical = read(args.historical_recovery)
    return {
        "identity": {
            "assessedSource": "55820832e75f11c63c12a12469c6d4a15b561b47",
            "specs": "6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc",
            "baseline": "swagger-arm-20261117-6eeeaa99",
            "baselineFileSha256": BASELINE_SHA, "datasetMetadataSha256": METADATA_SHA,
            "nativeArchiveSha256": NATIVE_ARCHIVE_SHA,
            "savedAssessmentSha256": digest(args.saved_assessment.read_bytes()),
            "sourcePolicy": "Unprojected source-program findings; selected-version membership is a separate comparison tag.",
            "swaggerValidityPolicy": "Published frozen PostResponseCodes contract, not an approved replacement by a sibling rule's different policy.",
            "wireProjection": "Only operationId/responses/legacy async metadata are copied; full original document hashes remain bound.",
        },
        "observations": saved["observations"], "wires": list(wires.values()),
        "native": native, "owned": owned, "nativeProjectCounts": counts, "inventory": inventory,
        "historicalRecovery": {
            name: historical[name] for name in ("status", "verifiedAt", "evidenceCommit", "sourceRoles", "assets", "reanalysis", "freshCommittedBlobVerification")
        },
        "historicalLightweightControls": [
            {name: row[name] for name in ("case", "status", "configuredTargetDiagnostics", "suppressedTargetDiagnostics")}
            for row in historical["lightweightControls"]
        ],
    }


def assess(capture):
    observations = capture["observations"]
    native = {row["id"]: row for row in capture["native"]}
    wires = {wire_key(row): row for row in capture["wires"]}
    groups = collections.defaultdict(list)
    families = collections.defaultdict(lambda: {"raw": 0, "keys": set()})
    for row in observations:
        checks, selected = predicates(wires[wire_key(row)]["operation"])
        assert checks[row["family"]], row["ordinal"]
        assert selected == row["swaggerAsyncSelector"]
        family = row["family"]
        if family == "missing-200-schema":
            family += "-async" if selected else "-sync"
        groups[key(row)].append(row)
        families[family]["raw"] += 1
        families[family]["keys"].add(key(row))
    cases = {}
    ordinal_case = {}
    for case_key, rows in groups.items():
        identifier = "swagger-" + digest(json.dumps(case_key, separators=(",", ":")).encode())[:20]
        row = rows[0]
        cases[identifier] = {
            "id": identifier, "project": row["project"], "sourceDocument": row["sourceDocument"],
            "apiVersion": row["apiVersion"], "path": row["path"], "check": row["family"],
            "swaggerAsyncSelector": row["swaggerAsyncSelector"], "message": row["message"],
            "validity": "predicate-and-published-contract-confirmed", "rawOrdinals": [r["ordinal"] for r in rows],
        }
        for item in rows:
            ordinal_case[item["ordinal"]] = identifier
    matched = []
    for row in capture["owned"]:
        source_id = row["nativeMatches"][0]
        assert row["nativeMatches"] == row["nativeCandidates"] == [source_id]
        source = native[source_id]
        assert source["classification"] == "matched-owned-synchronous-body-check"
        assert source["sourcePredicateSatisfied"] and not source["nativeLroRecognizedBeforeExposureWalk"]
        selected = row["selectedOperation"]
        assert selected["verb"] == "post" and empty200(selected["responses"])
        assert source["project"] == row["project"] and source["selectedApiVersion"] == row["apiVersion"]
        assert row["path"][0] == "paths" and row["path"][-1] == "post" and selected["path"] == row["path"][1]
        assert source["diagnostic"]["sourceFile"] == selected["operation"]["sourceFile"]
        assert source["operation"]["pos"] == selected["operation"]["pos"]
        matched.append({"swagger": ordinal_case[row["swaggerOrdinal"]], "typeSpec": source_id})
    assert len(matched) == len({row["swagger"] for row in matched}) == len({row["typeSpec"] for row in matched}) == 139
    for row in native.values():
        assert row["verb"] == "post" and row["namespaceArmProvider"] and row["locationContext"] == "project"
        assert row["sourcePredicateSatisfied"] and not row["nativeLroRecognizedBeforeExposureWalk"] and empty200(row["responses"])
    assert len({(n["project"], diagnostic_key(n["diagnostic"])) for n in native.values()}) == 145
    classes = collections.Counter(row["classification"] for row in native.values())
    assert classes == {"matched-owned-synchronous-body-check": 139, "source-version-only": 5, "upstream-async-marker-short-circuit": 1}
    for row in native.values():
        if row["classification"] == "source-version-only":
            assert not row["selectedMatches"]
        elif row["classification"] == "upstream-async-marker-short-circuit":
            assert row["selectedMatches"]
            candidates = [
                wire for wire in wires.values()
                if wire["project"] == row["project"] and wire["apiVersion"] == row["selectedApiVersion"]
                and wire["path"] == ["paths", row["path"], "post"]
            ]
            assert len(candidates) == 1
            node = candidates[0]["operation"]
            assert predicates(node)[0]["async-marker"]
            assert truthy(node["responses"].get("200")) and not truthy(node["responses"]["200"].get("schema"))
    matched_swagger = {row["swagger"] for row in matched}
    matched_native = {row["typeSpec"] for row in matched}
    assert sum(capture["nativeProjectCounts"].values()) == 145 and len(capture["nativeProjectCounts"]) == 490
    assert len(capture["inventory"]) == len({row["sourcePath"] for row in capture["inventory"]}) == 4338
    metrics = {
        "swaggerRaw": len(observations), "swaggerValidCheckGroups": len(cases),
        "typeSpecRaw": len(native), "typeSpecValidSourceGroups": len(native),
        "sharedOverlapGroups": len(matched), "swaggerOnlyGroups": len(cases) - len(matched_swagger),
        "typeSpecOnlyGroups": len(native) - len(matched_native),
        "typeSpecSelectedVersionGroups": sum(bool(row["selectedMatches"]) for row in native.values()),
        "typeSpecVersionPopulationOnly": classes["source-version-only"],
        "typeSpecAdditionalBodyCheck": classes["upstream-async-marker-short-circuit"],
        "typeSpecImpactedProjects": sum(value > 0 for value in capture["nativeProjectCounts"].values()),
        "assessedProjects": len(capture["nativeProjectCounts"]), "snapshotTypeSpecFiles": len(capture["inventory"]),
        "percentageFraction": [len(matched_swagger), len(cases)],
        "percentage": round(len(matched_swagger) / len(cases) * 100, 2),
    }
    assert metrics == {
        "swaggerRaw": 1187, "swaggerValidCheckGroups": 766, "typeSpecRaw": 145, "typeSpecValidSourceGroups": 145,
        "sharedOverlapGroups": 139, "swaggerOnlyGroups": 627, "typeSpecOnlyGroups": 6,
        "typeSpecSelectedVersionGroups": 140, "typeSpecVersionPopulationOnly": 5, "typeSpecAdditionalBodyCheck": 1,
        "typeSpecImpactedProjects": 42, "assessedProjects": 490, "snapshotTypeSpecFiles": 4338,
        "percentageFraction": [139, 766], "percentage": 18.15,
    }, metrics
    branch_counts = {
        name: {"raw": row["raw"], "groupedChecks": len(row["keys"])}
        for name, row in families.items()
    }
    vectors = []
    for project, count in sorted(capture["nativeProjectCounts"].items()):
        sw = [row for row in observations if row["project"] == project]
        vectors.append({
            "project": project, "swaggerRaw": len(sw), "swaggerGroupedChecks": len({key(row) for row in sw}),
            "typeSpecSourceRaw": count, "typeSpecSourceGroups": count,
            "rawDifference": len(sw) - count,
        })
    assert sum(max(row["rawDifference"], 0) for row in vectors) == 1044
    assert sum(max(-row["rawDifference"], 0) for row in vectors) == 2
    return {
        "summary.json": {**metrics, "branches": branch_counts, "sourceAndValidityPolicy": capture["identity"]},
        "case-ledger.json.gz": {"swagger": list(cases.values()), "typeSpec": list(native.values()), "edges": matched},
        "one-sided.json": {
            "Swagger False positives": [], "TypeSpec False Positives": [],
            "Functional issues - Swagger": [], "Functional issues - TypeSpec": [],
            "TypeSpec Improvements": [key for key, row in native.items() if row["classification"] == "upstream-async-marker-short-circuit"],
            "Needs investigation": sorted(set(cases) - matched_swagger),
            "Outside comparison scope": [key for key, row in native.items() if row["classification"] == "source-version-only"],
            "scope": "Broader-rule coverage attribution remains unassessed; five version-population keys remain valid source findings.",
        },
        "project-counts.json": vectors,
        "input-files.json.gz": capture["inventory"],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--capture", type=pathlib.Path, default=pathlib.Path(__file__).with_name("captured-inputs.json.gz"))
    parser.add_argument("--prepare", action="store_true")
    parser.add_argument("--baseline", type=pathlib.Path)
    parser.add_argument("--dataset", type=pathlib.Path)
    parser.add_argument("--saved-assessment", type=pathlib.Path)
    parser.add_argument("--native-archive", type=pathlib.Path)
    parser.add_argument("--historical-recovery", type=pathlib.Path)
    parser.add_argument("--output", type=pathlib.Path, required=True)
    parser.add_argument("--verify-published", action="store_true")
    args = parser.parse_args()
    task = pathlib.Path(__file__).parent.parent
    if args.prepare:
        assert not args.capture.exists()
        capture = prepare(args, task)
        args.capture.write_bytes(pack(capture))
    else:
        receipt = read(args.capture.with_name("input-receipt.json"))
        assert digest(args.capture.read_bytes()) == receipt["captureSha256"]
        assert digest(pathlib.Path(__file__).read_bytes()) == receipt["helperSha256"]
        capture = read(args.capture)
    outputs = assess(capture)
    args.output.mkdir(parents=True, exist_ok=False)
    for name, value in outputs.items():
        data = pack(value) if name.endswith(".gz") else (json.dumps(value, indent=2, ensure_ascii=False) + "\n").encode()
        (args.output / name).write_bytes(data)
        if args.verify_published:
            assert read(args.capture.with_name(name)) == value, name
    print(json.dumps(outputs["summary.json"], indent=2))


if __name__ == "__main__":
    main()
