import argparse
import collections
import gzip
import json
import pathlib

parser = argparse.ArgumentParser(description="Replay the reviewed three-rule assessment; fail closed on missing payloads.")
parser.add_argument("--run", type=pathlib.Path, required=True)
parser.add_argument("--metadata", type=pathlib.Path)
parser.add_argument("--old-inputs", type=pathlib.Path, required=True)
parser.add_argument("--old-ledger", type=pathlib.Path, required=True)
parser.add_argument("--baseline", type=pathlib.Path, required=True)
parser.add_argument("--output", type=pathlib.Path, required=True)
parser.add_argument("--decisions", type=pathlib.Path)
parser.add_argument("--expect-summary", type=pathlib.Path)
parser.add_argument("--allow-incomplete", action="store_true")
args = parser.parse_args()
with gzip.open(args.old_inputs, "rt", encoding="utf-8") as f:
    captured = json.load(f)
with gzip.open(args.old_ledger, "rt", encoding="utf-8") as f:
    old = json.load(f)
prepared = json.loads((args.run / "prepared.json").read_bytes())
execution = json.loads((args.run / "execution.json").read_bytes())
if not args.allow_incomplete:
    assert execution["status"] == "complete" and execution["successful"] == 490
    assert len(prepared["population"]) == 490
metadata_root = args.metadata or args.run / "metadata"
meta = json.loads((args.baseline / "dataset" / "_meta.json").read_bytes())
projects = {p["sourcePath"]: p for p in meta["projects"]}
cases = old["swagger"]
decisions = json.loads(args.decisions.read_bytes()) if args.decisions else {"nativeOverrides": []}
wires = {
    (x["project"], x["sourceDocument"], x["apiVersion"], tuple(x["path"])): x["operation"]
    for x in captured["wires"]
}


def canonical(check):
    return "missing-200-schema" if check.startswith("missing-200-schema") else check


def body_state(responses, code):
    rows = [r for r in responses if r["statusCodes"] == code]
    variants = [v for r in rows for v in r["variants"]]
    return {
        "exists": bool(rows),
        "missing": bool(variants) and any(not v["hasBody"] or v["bodyIsVoid"] for v in variants),
        "nonempty": any(v["hasBody"] and not v["bodyIsVoid"] for v in variants),
    }


def valid_body(check, responses):
    if check == "missing-200-schema":
        return body_state(responses, 200)["missing"]
    if check in ("202-schema", "204-schema"):
        return body_state(responses, int(check[:3]))["nonempty"]
    return True


def truthy(value):
    return value is not None and value is not False and value != "" and value != 0


def wire_predicates(op):
    responses = op.get("responses") or {}
    codes = set(responses)
    selected = truthy(responses.get("202")) or op.get("x-ms-long-running-operation") is True or truthy(op.get("x-ms-long-running-operation-options"))
    early = selected and op.get("x-ms-long-running-operation") is not True
    return {
        "async-marker": early,
        "async-status-set": selected and not early and codes not in ({"202", "200", "default"}, {"202", "204", "default"}),
        "sync-status-set": not selected and codes not in ({"200", "default"}, {"204", "default"}),
        "missing-200-schema": not early and truthy(responses.get("200")) and not truthy(responses["200"].get("schema")),
        "202-schema": not early and truthy(responses.get("202", {}).get("schema")),
        "204-schema": not early and truthy(responses.get("204", {}).get("schema")),
    }


def native_codes(op):
    return {"default" if r["statusCodes"] == "*" else str(r["statusCodes"]) for r in op["responses"]}


states = {}
groups = {}
excluded = []
raw_totals = collections.Counter()
for entry in prepared["population"]:
    index, project = entry["index"], entry["project"]
    rf, mf = args.run / "results" / f"{index}.json", metadata_root / f"{index}.json"
    if not rf.exists() or not mf.exists():
        if not args.allow_incomplete:
            raise ValueError(f"Missing completed-run payload for {project}: {rf}, {mf}")
        continue
    result, metadata = json.loads(rf.read_bytes()), json.loads(mf.read_bytes())
    if result["status"] != "success" or metadata["status"] != "success":
        if not args.allow_incomplete:
            raise ValueError(f"Unsuccessful completed-run payload: {project}")
        continue
    assert metadata["reconciliation"]["exactMultiset"]
    assert result["suppressionReconciliation"]["unmatchedConfiguredCount"] == 0
    operations = {o["id"]: o for o in metadata["operations"]}
    selected = {o["id"]: o for o in metadata["selected"]}
    states[project] = {"index": index, "result": result, "metadata": metadata, "operations": operations, "selected": selected}
    project_events = [e for e in metadata["events"] if e["targetContext"] == "project"]
    assert len(project_events) == len(result["rawDiagnostics"]) + len(result["suppressedDiagnostics"])
    raw_totals["configured"] += len(result["rawDiagnostics"])
    raw_totals["suppressed"] += len(result["suppressedDiagnostics"])
    for event in project_events:
        op = operations[event["operation"]]
        check = canonical(event["check"])
        if op["verb"] != "post" or check.startswith("unrelated-"):
            excluded.append({"project": project, "event": event, "operation": op["id"], "reason": "Not an original POST response check"})
            continue
        key = f"N-{index}-{op['id']}-{check}"
        group = groups.setdefault(key, {
            "id": key, "project": project, "operation": op,
            "check": check, "events": [], "rawCount": 0, "matches": [],
            "predicateSatisfied": valid_body(check, op["responses"]),
            "documentedContractDifference": (
                check == "async-status-set" and op["lroRecognized"]
                and native_codes(op) == {"202", "204", "default"}
            ),
            "selectedViolations": [],
        })
        group["events"].append(event)
        group["rawCount"] += 1
    for group in (g for g in groups.values() if g["project"] == project):
        for sid in group["operation"]["selectedMatches"]:
            snapshot = selected[sid]
            if valid_body(group["check"], snapshot["responses"]):
                group["selectedViolations"].append(sid)
if not args.allow_incomplete:
    assert len(states) == len(prepared["population"]) == 490

swagger_rows = []
edges = []
selected_index = {}
for project, state in states.items():
    for row in state["selected"].values():
        selected_index.setdefault((project, state["metadata"]["apiVersion"], row["path"]), []).append(row)

for case in cases:
    project = case["project"]
    if project not in states:
        continue
    state = states[project]
    check = canonical(case["check"])
    snapshots = selected_index.get((project, case["apiVersion"], case["path"][1]), [])
    wire = wires[(project, case["sourceDocument"], case["apiVersion"], tuple(case["path"]))]
    assert wire_predicates(wire)[check], case["id"]
    ambiguous = len(snapshots) > 1
    if ambiguous:
        explicit = [s for s in snapshots if s["explicitOperationId"] == wire.get("operationId")]
        if len(explicit) == 1:
            snapshots, ambiguous = explicit, False
    matching = []
    for group in (g for g in groups.values() if g["project"] == project and g["check"] == check and g["predicateSatisfied"]):
        if ambiguous:
            continue
        if check in ("async-status-set", "sync-status-set") and native_codes(group["operation"]) != set(wire["responses"]):
            continue
        for row in snapshots:
            if row["id"] in group["selectedViolations"] and group["operation"]["id"] in row["sourceOperations"]:
                matching.append(group["id"])
                break
    row = {**case, "canonicalCheck": check, "matches": matching, "wire": wire, "selected": [s["id"] for s in snapshots]}
    if matching:
        row["category"], row["cause"] = "Equivalent cases", "Captured same-check counterpart"
        for gid in matching:
            groups[gid]["matches"].append(case["id"])
            edges.append({"swagger": case["id"], "typeSpec": gid, "check": check})
    else:
        sources = [state["operations"][oid] for s in snapshots for oid in s["sourceOperations"]]
        ids = {op["id"] for op in sources}
        discarded = [e for e in state["metadata"]["events"] if e["operation"] in ids and canonical(e["check"]) == check and e["targetContext"] != "project"]
        row["sourceOperations"] = sorted(ids)
        row["discardedSameCheckEvents"] = discarded
        if ambiguous:
            category, cause = "Needs investigation", "Ambiguous selected operation correspondence"
        elif check == "async-marker":
            category, cause = "Needs investigation", "Legacy marker contract has no direct owner in the three rules"
        elif not snapshots:
            category, cause = "Needs investigation", "Selected operation correspondence"
        elif not sources:
            category, cause = "Needs investigation", "Selected operation has no captured source identity"
        elif discarded:
            category, cause = "Functional issues - TypeSpec", "Library-owned diagnostic target is filtered"
        elif check in ("async-status-set", "sync-status-set"):
            if (
                check == "async-status-set" and set(wire["responses"]) == {"202", "default"}
                and all(o["lroRecognized"] and o["lro"]["finalResult"] == "void" for o in sources)
                and all(native_codes(o) == {"202", "default"} for o in sources)
            ):
                category, cause = "Needs investigation", "Documented void-LRO policy differs from frozen Swagger"
            elif any(o["lroRecognized"] != case["swaggerAsyncSelector"] for o in sources):
                category, cause = "Needs investigation", "Swagger and source LRO selectors differ"
            elif not any(o["visitedByArmPostRoot"] for o in sources):
                category, cause = "Functional issues - TypeSpec", "POST omitted by registered-resource traversal"
            elif (
                check == "async-status-set" and set(wire["responses"]) == {"202", "default"}
                and any(o["lroRecognized"] and o["lro"]["finalResult"] not in (None, "void") for o in sources)
            ):
                category, cause = "Functional issues - TypeSpec", "Payload-result LRO missing required 200 is accepted"
            elif check == "async-status-set" and any(native_codes(o) in ({"202", "default"}, {"202", "200", "default"}) for o in sources):
                category, cause = "Needs investigation", "Different asynchronous allowed-status contract"
            else:
                category, cause = "Needs investigation", "Status check needs source/selected-policy attribution"
        elif check in ("202-schema", "204-schema") and all(o["isTemplateInstance"] or o["interfaceTemplateDeclaration"] for o in sources):
            category, cause = "Functional issues - TypeSpec", "Exposed template operation skipped by body-rule guard"
        elif check == "missing-200-schema" and any(o["lroRecognized"] and not o["visitedByArmPostRoot"] for o in sources):
            category, cause = "Functional issues - TypeSpec", "LRO body check omitted by registered-resource traversal"
        elif check == "missing-200-schema" and any(any(v["bodyIsVoid"] for r in o["responses"] if r["statusCodes"] == 200 for v in r["variants"]) for o in sources):
            category, cause = "Functional issues - TypeSpec", "Void 200 payload is not checked as an empty body"
        elif not any(valid_body(check, o["responses"]) for o in sources):
            category, cause = "Needs investigation", "Source/selected/producer response predicate differs"
        else:
            category, cause = "Needs investigation", "Owner guard or unretained check needs attribution"
        row["category"], row["cause"] = category, cause
    swagger_rows.append(row)

reviewed_ids = set()
swagger_by_id = {row["id"]: row for row in swagger_rows}
for decision in decisions.get("swaggerOverrides", []):
    assert decision["check"] == "async-marker", "This review override is scoped to the legacy marker check."
    assert decision["category"] == "Swagger False positives"
    assert decision["sourceLroRecognized"] is False
    assert isinstance(decision["evidence"], dict) and decision["evidence"].get("authority")
    assert isinstance(decision["ids"], list) and decision["ids"]
    for identifier in decision["ids"]:
        assert identifier not in reviewed_ids, "Duplicate reviewer classification."
        reviewed_ids.add(identifier)
        row = swagger_by_id[identifier]
        assert row["canonicalCheck"] == decision["check"] and not row["matches"]
        source_ids = row["sourceOperations"]
        assert source_ids and all(
            states[row["project"]]["operations"][source_id]["lroRecognized"] is False
            for source_id in source_ids
        ), "The frozen source witness does not satisfy this decision's scope."
        row["originalValidity"] = row["validity"]
        row["validity"] = "reviewer-classified-false-positive"
        row["category"] = decision["category"]
        row["cause"] = decision["cause"]
        row["classificationEvidence"] = decision["evidence"]

document_cache = {}


def emitted_operations(group):
    project = group["project"]
    state = states[project]
    rows = []
    paths = {state["selected"][s]["path"] for s in group["selectedViolations"]}
    for relative in projects[project]["swaggerFiles"]:
        if relative not in document_cache:
            document_cache[relative] = json.loads((args.baseline / "dataset" / pathlib.Path(relative)).read_bytes())
        doc = document_cache[relative]
        for path in paths:
            operation = doc.get("paths", {}).get(path, {}).get("post")
            if operation is not None:
                rows.append({"document": relative, "apiVersion": doc.get("info", {}).get("version"), "path": path, "operation": operation})
    return rows


for group in groups.values():
    if group["matches"]:
        group["category"], group["cause"] = "Equivalent cases", "Captured same-check counterpart"
    elif not group["predicateSatisfied"]:
        group["category"], group["cause"] = "TypeSpec False Positives", "HTTP payload is void, not response content"
    elif not group["selectedViolations"]:
        group["category"], group["cause"] = "Outside comparison scope", "Source finding not represented as a selected-version violation"
    else:
        wire_rows = emitted_operations(group)
        group["emittedOperations"] = wire_rows
        if not wire_rows:
            category, cause = "Needs investigation", "TypeSpec-only selected operation needs owning Swagger document"
        elif len(wire_rows) > 1:
            category, cause = "Needs investigation", "TypeSpec-only owning Swagger document is ambiguous"
        elif any(wire_predicates(w["operation"])["async-marker"] for w in wire_rows):
            counterfactual = [
                wire_predicates({**w["operation"], "x-ms-long-running-operation": True})
                for w in wire_rows
            ]
            required = group["check"]
            if required == "sync-status-set":
                required = "async-status-set"
            if any(p.get(required, False) for p in counterfactual):
                category, cause = "TypeSpec Improvements", "Independent response check after Swagger marker early return"
            else:
                category, cause = "Needs investigation", "Additional source constraint after Swagger marker early return"
        elif group["check"] in ("async-status-set", "sync-status-set"):
            category, cause = "Needs investigation", "Documented async-status policy differs from frozen Swagger"
        elif any(wire_predicates(w["operation"])[group["check"]] for w in wire_rows):
            category, cause = "Needs investigation", "Expected Swagger check not present in saved observation ledger"
        else:
            category, cause = "Needs investigation", "Source/selected/producer body representation differs"
        group["category"], group["cause"] = category, cause
    if not group["predicateSatisfied"]:
        group["validity"] = "false_positive"
    elif group["documentedContractDifference"]:
        group["validity"] = "pending_contract"
    else:
        group["validity"] = "confirmed"
    for decision in decisions["nativeOverrides"]:
        if (
            group["project"] == decision["project"]
            and group["operation"]["name"] == decision["operation"]
            and group["check"] == decision["check"]
        ):
            assert not group["matches"]
            group["category"], group["cause"] = decision["category"], decision["cause"]
            group["decisionEvidence"] = decision["evidence"]

parents = {}


def find(x):
    parents.setdefault(x, x)
    if parents[x] != x:
        parents[x] = find(parents[x])
    return parents[x]


for edge in edges:
    a, b = find(edge["swagger"]), find(edge["typeSpec"])
    parents[b] = a
components = collections.defaultdict(lambda: {"swagger": [], "typeSpec": []})
for x in parents:
    components[find(x)]["typeSpec" if x.startswith("N-") else "swagger"].append(x)
swagger_by_id = {x["id"]: x for x in swagger_rows}
for component in components.values():
    component["swaggerRaw"] = sum(len(swagger_by_id[x]["rawOrdinals"]) for x in component["swagger"])
    component["typeSpecRaw"] = sum(groups[x]["rawCount"] for x in component["typeSpec"])
    component["signedRawDifference"] = component["swaggerRaw"] - component["typeSpecRaw"]
unmatched_s = [x for x in swagger_rows if not x["matches"]]
unmatched_n = [x for x in groups.values() if not x["matches"]]
scoped_raw = sum(g["rawCount"] for g in groups.values())
swagger_raw = sum(len(s["rawOrdinals"]) for s in swagger_rows)
paired_raw_difference = sum(c["signedRawDifference"] for c in components.values())
assert swagger_raw - scoped_raw == paired_raw_difference + sum(len(x["rawOrdinals"]) for x in unmatched_s) - sum(x["rawCount"] for x in unmatched_n)
assert sum(raw_totals.values()) == scoped_raw + len(excluded)
summary = {
    "executionScope": execution["status"],
    "projectsAssessed": len(states),
    "swaggerRaw": swagger_raw, "swaggerGroups": len(swagger_rows),
    "swaggerConfirmedValidGroups": sum(
        row["validity"] != "reviewer-classified-false-positive" for row in swagger_rows
    ),
    "swaggerFalsePositiveGroups": len(reviewed_ids),
    "swaggerValidRaw": sum(
        len(row["rawOrdinals"]) for row in swagger_rows
        if row["validity"] != "reviewer-classified-false-positive"
    ),
    "nativeUnfilteredConfigured": raw_totals["configured"],
    "nativeUnfilteredSuppressed": raw_totals["suppressed"],
    "nativeExcludedUnrelated": len(excluded),
    "nativeScopedRaw": scoped_raw, "nativeScopedGroups": len(groups),
    "nativePredicateSatisfiedGroups": sum(g["predicateSatisfied"] for g in groups.values()),
    "nativeConfirmedValidGroups": sum(g["validity"] == "confirmed" for g in groups.values()),
    "nativeValidityPendingGroups": sum(g["validity"] == "pending_contract" for g in groups.values()),
    "nativeFalsePositiveGroups": sum(g["validity"] == "false_positive" for g in groups.values()),
    "sharedRelationGroups": len(components),
    "matchedSwaggerKeys": sum(bool(x["matches"]) for x in swagger_rows),
    "matchedNativeGroups": sum(bool(x["matches"]) for x in groups.values()),
    "swaggerOnly": len(unmatched_s), "nativeOnly": len(unmatched_n),
    "swaggerCauses": dict(collections.Counter(x["cause"] for x in unmatched_s)),
    "nativeCauses": dict(collections.Counter(x["cause"] for x in unmatched_n)),
    "swaggerCategories": dict(collections.Counter(x["category"] for x in unmatched_s)),
    "nativeCategories": dict(collections.Counter(x["category"] for x in unmatched_n)),
    "rawDifference": swagger_raw - scoped_raw,
    "rawReconciliation": {
        "matchedComponentDifference": paired_raw_difference,
        "unmatchedSwaggerRaw": sum(len(x["rawOrdinals"]) for x in unmatched_s),
        "unmatchedSwaggerFalsePositiveRaw": sum(
            len(row["rawOrdinals"]) for row in unmatched_s
            if row["validity"] == "reviewer-classified-false-positive"
        ),
        "unmatchedNativeRaw": sum(x["rawCount"] for x in unmatched_n),
    },
}
result = {
    "summary": summary, "swagger": swagger_rows, "typeSpec": list(groups.values()),
    "edges": edges, "components": list(components.values()), "excludedNative": excluded,
}
summary["swaggerValidKeyCounterpartPercentage"] = (
    round(summary["matchedSwaggerKeys"] / summary["swaggerConfirmedValidGroups"] * 100, 2)
    if summary["swaggerConfirmedValidGroups"] else None
)
project_rows = []
per_rule = collections.defaultdict(collections.Counter)
projection_errors = []
for project, state in states.items():
    source_rows = [s for s in swagger_rows if s["project"] == project]
    target_rows = [g for g in groups.values() if g["project"] == project]
    sraw = sum(len(s["rawOrdinals"]) for s in source_rows)
    nraw = sum(g["rawCount"] for g in target_rows)
    for kind, field in (("configured", "rawDiagnostics"), ("suppressed", "suppressedDiagnostics")):
        for diagnostic in state["result"][field]:
            per_rule[diagnostic["rule"]][kind] += 1
    for group in target_rows:
        for event in group["events"]:
            per_rule[event["diagnostic"]["rule"]]["scoped"] += 1
    for service in state["metadata"]["selectedServices"]:
        for diagnostic in service.get("diagnostics", []):
            if diagnostic["severity"] == "error":
                projection_errors.append({"project": project, "diagnostic": diagnostic})
    project_rows.append({
        "project": project, "swaggerRaw": sraw, "typeSpecScopedRaw": nraw,
        "swaggerGroups": len(source_rows), "typeSpecGroups": len(target_rows),
        "swaggerValidGroups": sum(
            row["validity"] != "reviewer-classified-false-positive" for row in source_rows
        ),
        "swaggerFalsePositiveGroups": sum(
            row["validity"] == "reviewer-classified-false-positive" for row in source_rows
        ),
        "configuredUnfiltered": len(state["result"]["rawDiagnostics"]),
        "suppressedUnfiltered": len(state["result"]["suppressedDiagnostics"]),
        "signedSwaggerMinusTypeSpec": sraw - nraw,
        "absoluteDifference": abs(sraw - nraw),
        "relativeDifference": abs(sraw - nraw) / max(sraw, nraw) if max(sraw, nraw) else 0,
    })
summary["impactedProjectsIncludingSuppressed"] = sum(r["typeSpecScopedRaw"] > 0 for r in project_rows)
summary["perRule"] = dict(per_rule)
summary["selectedProjectionErrors"] = projection_errors
summary["perProjectDifference"] = {
    "swaggerHigher": sum(max(r["signedSwaggerMinusTypeSpec"], 0) for r in project_rows),
    "typeSpecHigher": sum(max(-r["signedSwaggerMinusTypeSpec"], 0) for r in project_rows),
    "absolute": sum(r["absoluteDifference"] for r in project_rows),
    "equalProjects": sum(r["signedSwaggerMinusTypeSpec"] == 0 for r in project_rows),
}
assert sum(r["swaggerRaw"] for r in project_rows) == swagger_raw
assert sum(r["typeSpecScopedRaw"] for r in project_rows) == scoped_raw
result["projects"] = project_rows
if args.expect_summary:
    assert summary == json.loads(args.expect_summary.read_bytes()), "Replay summary differs from the published expected assessment."
args.output.write_bytes((json.dumps(result, indent=2) + "\n").encode())
print(json.dumps(summary, indent=2))
