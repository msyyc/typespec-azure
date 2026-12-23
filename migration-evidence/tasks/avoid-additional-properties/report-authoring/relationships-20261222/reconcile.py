"""Replay the source-to-wire supplement without compiling or changing the baseline."""

import argparse
import collections
import gzip
import hashlib
import json
import pathlib
import posixpath
import re

ONE_SIDED_CATEGORIES = (
    "Swagger False positives", "TypeSpec False Positives",
    "Functional issues - Swagger", "Functional issues - TypeSpec",
    "TypeSpec Improvements", "Needs investigation", "Outside comparison scope",
)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read(path):
    data = path.read_bytes()
    return json.loads(gzip.decompress(data) if path.suffix == ".gz" else data)


def packed(value):
    return gzip.compress(json.dumps(value, separators=(",", ":"), ensure_ascii=False).encode(), mtime=0)


def dictionary(schema):
    value = schema.get("additionalProperties")
    return isinstance(value, dict) or value is True


def point(project, source):
    return project, posixpath.normpath(source["sourceFile"]), source["line"], source["column"]


def eligible(case, source):
    if point(case["project"], case) != point(case["project"], source):
        return False
    expected_file = posixpath.normpath(case["project"] + "/" + case["sourceFile"])
    if source["file"] != expected_file:
        return False
    if case["message"].startswith("Models should"):
        return source["kind"] == "Model"
    return source["kind"] in {"ModelProperty", "UnionVariant", "Operation"} or (
        source["kind"] == "Model" and source["edge"] == "resource-properties-owner"
    )


def shared_overlap_groups(swagger, native, edges):
    adjacency = collections.defaultdict(set)
    for wire, source in edges:
        assert swagger[wire]["project"] == native[source]["project"]
        assert swagger[wire]["validity"] == "valid"
        assert swagger[wire]["check"] == "dictionary-schema"
        assert native[source]["status"] == "confirmed-valid-shared-policy"
        adjacency[wire].add(source)
        adjacency[source].add(wire)
    visited = set()
    groups = []
    for start in sorted(adjacency):
        if start in visited:
            continue
        pending = [start]
        members = set()
        while pending:
            node = pending.pop()
            if node in members:
                continue
            members.add(node)
            pending.extend(adjacency[node] - members)
        visited.update(members)
        wire = sorted(members & swagger.keys())
        sources = sorted(members & native.keys())
        actual_edges = sorted((w, n) for w in wire for n in adjacency[w])
        project = swagger[wire[0]]["project"]
        groups.append({
            "id": "overlap-" + digest(json.dumps([project, wire, sources], separators=(",", ":")).encode())[:20],
            "project": project,
            "predicate": "dictionary-schema",
            "swagger": wire,
            "typeSpec": sources,
            "edges": [{"swagger": w, "typeSpec": n} for w, n in actual_edges],
        })

    parents = {node: node for node in adjacency}

    def root(node):
        while parents[node] != node:
            node = parents[node]
        return node

    for wire, source in edges:
        parents[root(source)] = root(wire)
    independent = collections.defaultdict(set)
    for node in adjacency:
        independent[root(node)].add(node)
    assert {frozenset(nodes) for nodes in independent.values()} == {
        frozenset(group["swagger"] + group["typeSpec"]) for group in groups
    }
    assert sum(len(group["edges"]) for group in groups) == len(edges)
    return groups


def check_report_categories(text, categories):
    section = text.split("## Why diagnostic counts differ", 1)[1].split("\n## ", 1)[0]
    rows = {}
    for line in section.splitlines():
        if line.strip().startswith("|"):
            cells = [cell.strip() for cell in re.split(r"(?<!\\)\|", line.strip().strip("|"))]
            if len(cells) == 4:
                rows[cells[0]] = cells
    for category in categories:
        counts = category["comparisonCounts"]
        if counts is None:
            continue
        row = rows[category["comparisonRow"]]
        for side, index in (("swagger", 1), ("typeSpec", 2)):
            expected = counts[side]
            actual = None if row[index] == "-" else int(row[index].replace(",", ""))
            assert actual == expected, (category["comparisonRow"], side, actual, expected)
    assert "literal-name checks not independently enforced" in rows["Functional issues"][3].lower()
    assert "unreferenced shared dependency definitions" in rows["Swagger False positives"][3].lower()
    section = text.split("## One-sided cases", 1)[1].split("\n## ", 1)[0]
    parents = {}
    children = collections.defaultdict(list)
    current_parent = None
    for line in section.splitlines():
        if not line.strip().startswith("|"):
            continue
        cells = [cell.strip() for cell in re.split(r"(?<!\\)\|", line.strip().strip("|"))]
        if len(cells) != 3:
            continue
        label = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", cells[0]).strip("*`")
        if label in ONE_SIDED_CATEGORIES:
            current_parent = label
            values = [
                int(re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", cell).strip("*`").replace(",", ""))
                for cell in cells[1:]
            ]
            parents[label] = values
        elif cells[0].startswith("&nbsp;&nbsp;"):
            children[current_parent].append(cells)
    for parent in ONE_SIDED_CATEGORIES:
        expected = [
            sum(len(category[side]) for category in categories if category["oneSidedCategory"] == parent)
            for side in ("swaggerKeys", "typeSpecKeys")
        ]
        assert parents[parent] == expected, (parent, parents[parent], expected)
    for category in categories:
        matched = [
            row for row in children[category["oneSidedCategory"]]
            if category["oneSidedCause"].lower() in row[0].lower()
        ]
        assert len(matched) == 1, (category["oneSidedCause"], category["oneSidedCategory"])
        actual = [
            int(re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", cell).strip("*`").replace(",", ""))
            for cell in matched[0][1:]
        ]
        expected = [len(category["swaggerKeys"]), len(category["typeSpecKeys"])]
        assert actual == expected, (category["oneSidedCause"], actual, expected)


def assess(old, previous, captures, decisions, projects):
    native = {case["id"]: dict(case) for case in old["typeSpec"]}
    swagger = {case["id"]: dict(case) for case in old["swagger"]}
    native_points = collections.defaultdict(list)
    for case in native.values():
        native_points[point(case["project"], case)].append(case)
    wire = {
        (case["project"], tuple(case["path"])): case
        for case in swagger.values() if case["check"] == "dictionary-schema"
    }
    original_edges = {(e["swagger"], e["typeSpec"]) for e in old["confirmedEdges"]}
    edges = set(original_edges)
    witnesses = []
    views = collections.defaultdict(list)
    for capture in captures["emitter"]:
        project = capture["project"]
        assert capture["documents"] and all(d["byteEqual"] for d in capture["documents"])
        for doc in capture["documents"]:
            assert doc["generatedSha256"] == doc["retainedSha256"]
        for binding in capture["bindings"]:
            for source in binding["sources"]:
                for case in native_points[point(project, source)]:
                    if not eligible(case, source):
                        continue
                    view = {
                        "path": binding["path"], "typeKind": binding["typeKind"],
                        "typeName": binding["typeName"], "schema": binding["schema"],
                        "dictionaryPaths": binding["dictionaryPaths"], "source": source,
                    }
                    if view not in views[case["id"]]:
                        views[case["id"]].append(view)
                    match = wire.get((project, tuple(binding["path"])))
                    if not match or not dictionary(binding["schema"]):
                        continue
                    edge = match["id"], case["id"]
                    edges.add(edge)
                    witness = {"swagger": edge[0], "typeSpec": edge[1], **view}
                    if witness not in witnesses:
                        witnesses.append(witness)

    pending = {key for key, case in native.items() if case["status"] == "pending-shared-policy"}
    assert pending == set(decisions["typeSpec"])
    for key, status in decisions["typeSpec"].items():
        native[key]["previousStatus"] = native[key]["status"]
        native[key]["status"] = status
    for key, status in decisions["swagger"].items():
        swagger[key]["previousValidity"] = swagger[key]["validity"]
        swagger[key]["validity"] = status
    for proof in captures["referenceClosure"]:
        assert not proof["unresolvedReferences"]
        if proof["project"].split("/")[-1] in {"Compute", "ComputeDisk", "ComputeGallery"}:
            assert not proof["sharedUserAssignedIdentitiesReferenced"]

    matched_swagger = {w for w, _ in edges}
    matched_native = {n for _, n in edges}
    overlap = shared_overlap_groups(swagger, native, edges)
    assert len(overlap) == 1059
    assert sum(len(group["swagger"]) for group in overlap) == len(matched_swagger)
    assert sum(len(group["typeSpec"]) for group in overlap) == len(matched_native)
    assert collections.Counter((len(g["swagger"]), len(g["typeSpec"])) for g in overlap) == {
        (1, 1): 1017, (2, 1): 35, (3, 1): 4, (6, 1): 1, (2, 2): 1, (1, 2): 1,
    }
    literal_names = {key for key, case in swagger.items() if case["check"] == "literal-property-name"}
    assert len(literal_names) == 9 and not literal_names & matched_swagger
    literal_counterparts = {source for wire, source in edges if wire in literal_names}
    exempt_dependencies = {
        key for key, case in swagger.items()
        if case["validity"] == "exempt-unreferenced-common-definition"
    }
    pending_policy = {
        key for key, case in swagger.items()
        if case["validity"] == "pending-predefined-reference-exception"
    }
    control = witnesses[0]
    control_case = native[control["typeSpec"]]
    assert eligible(control_case, control["source"])
    assert not eligible(control_case, {**control["source"], "line": control["source"]["line"] + 1})
    assert not eligible(control_case, {**control["source"], "file": "other/project/models.tsp"})
    assert not eligible(control_case, {**control["source"], "kind": "Scalar"})
    source_only = {
        key for key, case in native.items()
        if case["status"] == "confirmed-valid-shared-policy" and key not in matched_native
    }
    assert len(source_only) == 9
    for key in source_only:
        assert views[key]
        assert any(v["typeKind"] == "Union" and v["dictionaryPaths"] for v in views[key])
        assert all(not dictionary(v["schema"]) for v in views[key])

    graph_exclusions = pending - matched_native - source_only - {"typespec-7dcec5cd8674a12a23ea"}
    assert len(graph_exclusions) == 7
    graphs = {g["project"]: g for g in captures["selectedGraph"]}
    for key in graph_exclusions:
        case = native[key]
        graph = graphs[case["project"]]
        assert graph["documents"] and all(d["byteEqual"] for d in graph["documents"])
        assert graph["selectedGraphs"]
        for selected in graph["selectedGraphs"]:
            assert not selected["diagnostics"]
            assert not selected["followsSourceModelsOrHistoricalTypes"]
            assert "externally referenced" in selected["derivedTraversal"]
            assert not any(
                point(case["project"], item["source"]) == point(case["project"], case)
                for item in selected["reachable"]
            )
    tags = views["typespec-7dcec5cd8674a12a23ea"]
    assert tags and all(v["path"][-1] == "tags" and dictionary(v["schema"]) for v in tags)

    scope = []
    for question in previous["pendingOccurrences"]:
        project = question["project"]
        key = question["caseId"]
        excluded = (
            native[key]["status"] == "outside-shared-policy"
            or project.endswith("/aks")
            or (project.endswith("/Discovery.Management") and question["owner"] == "ToolUpdateProperties")
        )
        scope.append({
            "observationId": question["observationId"], "caseId": key,
            "project": project, "capturedOwner": question["owner"],
            "originalScope": "unassessed",
            "supplementalScope": "excluded" if excluded else "included",
            "reason": (
                "selected API absent, SDK-only owner, or immediate tags exemption"
                if excluded else "actual emitted lineage or selected union branch erased by emitter"
            ),
        })
    assert collections.Counter(row["supplementalScope"] for row in scope) == {"included": 14, "excluded": 12}
    counts = {
        "swaggerValid": sum(c["validity"] == "valid" for c in swagger.values()),
        "swaggerExemptDependencyKeys": sum(c["validity"] == "exempt-unreferenced-common-definition" for c in swagger.values()),
        "swaggerPolicyPending": sum(c["validity"] == "pending-predefined-reference-exception" for c in swagger.values()),
        "typeSpecValid": sum(c["status"] == "confirmed-valid-shared-policy" for c in native.values()),
        "typeSpecOutsidePolicy": sum(c["status"] == "outside-shared-policy" for c in native.values()),
        "typeSpecValidityPending": sum(c["status"] == "pending-shared-policy" for c in native.values()),
        "pairedSwagger": len(matched_swagger), "pairedTypeSpec": len(matched_native),
        "sharedOverlapGroups": len(overlap),
        "confirmedFunctionalSwaggerKeys": len(literal_names),
        "confirmedFunctionalTypeSpecCounterparts": len(literal_counterparts),
        "policyPendingKeysExcludedFromConfirmedFunctionalIssues": len(pending_policy),
        "newPairedSwagger": len(matched_swagger - {w for w, _ in original_edges}),
        "newPairedTypeSpec": len(matched_native - {n for _, n in original_edges}),
        "edges": len(edges), "newEdges": len(edges - original_edges),
        "typeSpecSourceOnlyUnionKeys": len(source_only),
        "swaggerUnpairedObserved": len(swagger) - len(matched_swagger),
        "typeSpecUnpairedObserved": len(native) - len(matched_native),
        "supplementalIncludedOccurrences": 1113 + 14,
        "supplementalExcludedOccurrences": 825 + 12,
    }
    assert counts == {
        "swaggerValid": 1117, "swaggerExemptDependencyKeys": 3, "swaggerPolicyPending": 1,
        "typeSpecValid": 1070, "typeSpecOutsidePolicy": 795, "typeSpecValidityPending": 0,
        "pairedSwagger": 1108, "pairedTypeSpec": 1061,
        "sharedOverlapGroups": 1059,
        "confirmedFunctionalSwaggerKeys": 9,
        "confirmedFunctionalTypeSpecCounterparts": 0,
        "policyPendingKeysExcludedFromConfirmedFunctionalIssues": 1,
        "newPairedSwagger": 83, "newPairedTypeSpec": 60,
        "edges": 1110, "newEdges": 84, "typeSpecSourceOnlyUnionKeys": 9,
        "swaggerUnpairedObserved": 13, "typeSpecUnpairedObserved": 804,
        "supplementalIncludedOccurrences": 1127, "supplementalExcludedOccurrences": 837,
    }, counts
    for row in projects:
        local = [q for q in scope if q["project"] == row["project"]]
        assert row["typeSpecPending"] == len(local)
        row["typeSpecIncluded"] += sum(q["supplementalScope"] == "included" for q in local)
        row["typeSpecExcluded"] += sum(q["supplementalScope"] == "excluded" for q in local)
        row["typeSpecPending"] = 0
        difference = row["swaggerRaw"] - row["typeSpecIncluded"]
        row["differenceBounds"] = [difference, difference]
    assert sum(row["swaggerRaw"] for row in projects) == 1535
    assert sum(row["typeSpecIncluded"] for row in projects) == 1127
    assert sum(row["typeSpecExcluded"] for row in projects) == 837
    outside_policy = {
        key for key, case in native.items() if case["status"] == "outside-shared-policy"
    }
    categories = [
        {
            "oneSidedCause": "Literal-name checks not independently enforced",
            "oneSidedCategory": "Functional issues - TypeSpec",
            "responsibility": "TypeSpec mapping lacks an independent name predicate",
            "comparisonRow": "Functional issues",
            "swaggerKeys": sorted(literal_names), "typeSpecKeys": sorted(literal_counterparts),
            "comparisonCounts": {"swagger": len(literal_names), "typeSpec": len(literal_counterparts)},
            "meaning": "Affected cases for a missing independent TypeSpec name predicate, not counts of engine-owned code bugs.",
        },
        {
            "oneSidedCause": "Unreferenced shared dependency definitions",
            "oneSidedCategory": "Swagger False positives",
            "responsibility": "Swagger linter dependency-only false positives",
            "comparisonRow": "Swagger False positives",
            "swaggerKeys": sorted(exempt_dependencies), "typeSpecKeys": [],
            "comparisonCounts": {"swagger": len(exempt_dependencies), "typeSpec": None},
            "meaning": "The other linter is inapplicable to this engine-specific category; its one-sided counterpart count is zero.",
        },
        {
            "oneSidedCause": "Reachable external pricing schema: exception decision required",
            "oneSidedCategory": "Needs investigation",
            "responsibility": "ARM/API exception and ownership decision; no engine defect assigned",
            "comparisonRow": None,
            "swaggerKeys": sorted(pending_policy), "typeSpecKeys": [],
            "comparisonCounts": None,
            "meaning": "Policy-pending in One-sided cases and Notes; excluded from confirmed Functional issues.",
        },
        {
            "oneSidedCause": "Concrete source union branches erased by Swagger emission",
            "oneSidedCategory": "TypeSpec Improvements",
            "responsibility": "Additional TypeSpec source enforcement, not an engine defect",
            "comparisonRow": "TypeSpec Improvements",
            "swaggerKeys": [], "typeSpecKeys": sorted(source_only),
            "comparisonCounts": {"swagger": None, "typeSpec": len(source_only)},
            "meaning": "Confirmed source-only enforcement.",
        },
        {
            "oneSidedCause": "Captured keys outside the selected comparison policy",
            "oneSidedCategory": "Outside comparison scope",
            "responsibility": "Comparison population; not automatically false positives",
            "comparisonRow": "Grouped cases (all observations) and raw accounting",
            "swaggerKeys": [], "typeSpecKeys": sorted(outside_policy),
            "comparisonCounts": None,
            "meaning": "Scope exclusions, not automatically false-positive groups.",
        },
    ]
    assert {key for category in categories for key in category["swaggerKeys"]} == set(swagger) - matched_swagger
    assert {key for category in categories for key in category["typeSpecKeys"]} == set(native) - matched_native
    assert sum(len(category["swaggerKeys"]) for category in categories) == 13
    assert sum(len(category["typeSpecKeys"]) for category in categories) == 804
    return {
        "summary.json": {**counts, "validKeyCoverageFractions": [[1108, 1118], [1108, 1117]],
                         "outwardRoundedPercentageBounds": [99.10, 99.20],
                         "remainingPolicyQuestion": decisions["remainingPolicyQuestion"]},
        "case-ledger.json.gz": {"swagger": list(swagger.values()), "typeSpec": list(native.values()),
                               "confirmedEdges": [{"swagger": w, "typeSpec": n} for w, n in sorted(edges)]},
        "overlap-groups.json.gz": overlap,
        "comparison-categories.json": categories,
        "new-edge-witnesses.json.gz": [
            witness for witness in witnesses
            if (witness["swagger"], witness["typeSpec"]) not in original_edges
        ],
        "resolved-scope-questions.json": scope,
        "source-only-unions.json": [{"case": native[key], "views": views[key]} for key in sorted(source_only)],
        "project-counts.json": projects,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--proof", type=pathlib.Path, default=pathlib.Path(__file__).parent)
    parser.add_argument("--output", type=pathlib.Path, required=True)
    parser.add_argument("--verify-published", action="store_true")
    args = parser.parse_args()
    base = args.proof
    receipt = read(base / "input-receipt.json")
    for name, expected in receipt["files"].items():
        assert digest((base / name).read_bytes()) == expected, name
    old_dir = base.parent / "assessment-20261222"
    for name, expected in receipt["previousAssessment"].items():
        assert digest((old_dir / name).read_bytes()) == expected, name
    captures = read(base / "captures.json.gz")
    inventory = {row["sourcePath"]: row["sha256"] for row in read(old_dir / "input-files.json.gz")["files"]}
    assert len(captures["sourceFiles"]) == captures["profile"]["sourceFilesVerified"] == 341
    snapshot_sources = {name: value for name, value in captures["sourceFiles"].items() if name in inventory}
    assert len(snapshot_sources) == 327
    assert all(inventory[name] == value for name, value in snapshot_sources.items())
    result = assess(read(old_dir / "case-ledger.json.gz"), read(old_dir / "summary.json"),
                    captures, read(base / "decisions.json"),
                    read(old_dir / "project-counts.json"))
    if args.verify_published:
        check_report_categories((base.parent.parent / "migration.md").read_text(encoding="utf-8"),
                                result["comparison-categories.json"])
    args.output.mkdir(parents=True, exist_ok=False)
    for name, value in result.items():
        data = packed(value) if name.endswith(".gz") else (json.dumps(value, indent=2, ensure_ascii=False) + "\n").encode()
        (args.output / name).write_bytes(data)
        if args.verify_published:
            assert read(base / name) == value, name
    print(json.dumps(result["summary.json"], indent=2))


if __name__ == "__main__":
    main()
