import argparse
from collections import Counter, defaultdict
import hashlib
import json
import re
from pathlib import Path


def load(file):
    return json.loads(file.read_text(encoding="utf-8"))


def warning_key(project, diagnostic):
    return (
        project, diagnostic.get("rule", diagnostic.get("code")), diagnostic["message"],
        diagnostic.get("sourceFile"), diagnostic.get("line"), diagnostic.get("column"),
    )


def endpoint_key(finding):
    return (
        finding["project"], finding["operation"], finding["httpPath"], finding["verb"],
        finding["queryName"], finding.get("sourceFile"), finding.get("line"),
        finding.get("column"), finding["templateSourceExclusion"],
    )


def context_key(finding):
    return (finding["project"], finding["httpPath"], finding["verb"], finding["queryName"])


def route_shape(uri):
    return re.sub(r"\{[^/{}]+\}", "{}", uri)


def aligned_context_key(finding, pairs):
    key = context_key(finding)
    matches = [pair for pair in pairs if tuple(pair["nativeKey"]) == key]
    if not matches:
        return key
    assert len(matches) == 1
    pair = matches[0]
    target = pair["nativeTarget"]
    assert finding["operation"] == pair["nativeOperation"]
    assert (
        finding.get("sourceFile"), finding.get("line"), finding.get("column")
    ) == (target["sourceFile"], target["line"], target["column"])
    swagger_key = tuple(pair["swaggerKey"])
    assert key[0] == swagger_key[0] and key[2:] == swagger_key[2:]
    assert route_shape(key[1]) == route_shape(swagger_key[1])
    assert key[1] != swagger_key[1]
    for rename in pair["slotRenames"]:
        assert any(
            p["httpName"] == rename["nativeLabel"]
            and p["authoredPropertyName"] == rename["swaggerLabel"]
            for p in finding["pathParameters"]
        )
    return swagger_key


def read_native(run):
    manifest = load(run / "manifest.json")
    assert manifest["status"] == "complete"
    assert manifest["config"]["captureSuppressed"] is True
    directory = run / "native-results" if (run / "native-results").is_dir() else run
    results = []
    observations = []
    for file in sorted(directory.iterdir()):
        if not re.fullmatch(r"native-\d+\.json", file.name):
            continue
        receipt = load(file)
        assert receipt["status"] == "success", file
        raw = receipt["rawDiagnostics"]
        suppressed = receipt["suppressedDiagnostics"]
        reconciliation = receipt["suppressionReconciliation"]
        assert reconciliation["unmatchedConfiguredCount"] == 0
        assert reconciliation["configuredCount"] == len(raw)
        assert reconciliation["preSuppressionCount"] == len(raw) + len(suppressed)
        assert reconciliation["capturedSuppressedCount"] == len(suppressed)
        results.append(receipt)
        for field in ("rawDiagnostics", "suppressedDiagnostics"):
            observations.extend({
                **diagnostic, "project": receipt["project"],
                "capturedSuppressed": field == "suppressedDiagnostics",
            } for diagnostic in receipt[field])
    assert len(results) == len({r["project"] for r in results}) == 490
    return results, observations


def read_details(directory, observations):
    assert load(directory / "summary.json")["status"] == "passed"
    findings = []
    for file in sorted(directory.glob("native-*.details.json")):
        receipt = load(file)
        assert receipt["status"] == "success"
        findings.extend({**f, "project": receipt["project"]} for f in receipt["findings"])
    assert Counter(warning_key(d["project"], d) for d in observations) == Counter(
        warning_key(f["project"], f) for f in findings
    ), "Complete source/operation correspondence must reproduce every observed warning"
    return findings


def self_test():
    first = {
        "project": "one", "operation": "P.First.submit", "httpPath": "/first",
        "verb": "post", "queryName": "mode", "sourceFile": "shared.tsp",
        "line": 1, "column": 1, "templateSourceExclusion": False,
    }
    second = {**first, "operation": "P.Second.submit", "httpPath": "/second"}
    assert len({endpoint_key(first), endpoint_key(second)}) == 2
    assert len({context_key(first), context_key(second)}) == 2
    another_parameter = {**first, "queryName": "format"}
    assert len({context_key(first), context_key(another_parameter)}) == 2
    another_project = {**first, "project": "two"}
    assert context_key(first) != context_key(another_project)
    template = {**first, "templateSourceExclusion": True}
    assert endpoint_key(first) != endpoint_key(template)
    assert sum(Counter([endpoint_key(first), endpoint_key(first)]).values()) == 2
    assert context_key(first) != context_key({**first, "httpPath": "/First"})
    assert context_key(first) != context_key({**first, "queryName": "Mode"})
    renamed = {
        **first, "httpPath": "/widgets/{name}/submit",
        "pathParameters": [{"httpName": "name", "authoredPropertyName": "widgetName"}],
    }
    pair = {
        "nativeKey": list(context_key(renamed)),
        "swaggerKey": ["one", "/widgets/{widgetName}/submit", "post", "mode"],
        "nativeOperation": renamed["operation"],
        "nativeTarget": {"sourceFile": "shared.tsp", "line": 1, "column": 1},
        "slotRenames": [{"nativeLabel": "name", "swaggerLabel": "widgetName"}],
    }
    assert aligned_context_key(renamed, [pair]) == tuple(pair["swaggerKey"])
    assert aligned_context_key(second, [pair]) == context_key(second)
    invalid = {**pair, "swaggerKey": ["one", "/other/{widgetName}/submit", "post", "mode"]}
    try:
        aligned_context_key(renamed, [invalid])
    except AssertionError:
        pass
    else:
        raise AssertionError("Static route change was aligned")
    invalid = {**pair, "swaggerKey": ["one", "/widgets/{widgetName}/submit", "post", "Mode"]}
    try:
        aligned_context_key(renamed, [invalid])
    except AssertionError:
        pass
    else:
        raise AssertionError("Query case change was aligned")
    return {"status": "passed", "controls": [
        "independent endpoints sharing authored target retained",
        "per-parameter and per-project units retained",
        "template-source classification kept separate",
        "raw identical-occurrence multiplicity retained",
        "route/query case preserved; no fuzzy normalization",
        "explicit source-target-bound path-label pair only; static/query changes rejected",
    ]}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    for name in ("before-run", "fixed-run", "before-details", "fixed-details", "swagger-proof", "output"):
        parser.add_argument("--" + name, type=Path)
    parser.add_argument("--path-identifier-alignment", type=Path)
    args = parser.parse_args()
    if args.self_test:
        print(json.dumps(self_test()))
        return
    assert all(getattr(args, name.replace("-", "_")) for name in (
        "before-run", "fixed-run", "before-details", "fixed-details", "swagger-proof", "output",
    ))
    assert not args.output.exists(), "Use a fresh accounting output"
    before_results, before = read_native(args.before_run)
    fixed_results, fixed = read_native(args.fixed_run)
    assert {r["project"] for r in before_results} == {r["project"] for r in fixed_results}
    before_details = read_details(args.before_details, before)
    fixed_details = read_details(args.fixed_details, fixed)
    before_counter = Counter(endpoint_key(f) for f in before_details)
    fixed_counter = Counter(endpoint_key(f) for f in fixed_details)
    removed = before_counter - fixed_counter
    added = fixed_counter - before_counter
    lookup = {endpoint_key(f): f for f in before_details}
    removed_findings = [{**lookup[key], "occurrencesRemoved": count} for key, count in sorted(removed.items())]
    eligible_removed = [f for f in removed_findings if not f["templateSourceExclusion"]]
    unpaired = []
    for finding in removed_findings:
        paired = [
            f for f in fixed_details
            if f["project"] == finding["project"]
            and f["queryName"] == finding["queryName"]
            and (f.get("sourceFile"), f.get("line"), f.get("column")) == (
                finding.get("sourceFile"), finding.get("line"), finding.get("column")
            )
            and any(
                source["operation"] == finding["operation"]
                and source["source"] == finding["operationSource"]
                for source in f["sourceChain"]
            )
        ]
        finding["retainedConcreteAliases"] = [{
            "operation": f["operation"], "httpPath": f["httpPath"],
            "source": f["operationSource"],
        } for f in paired]
        if not paired:
            unpaired.append(finding)
    proof = load(args.swagger_proof)
    assert proof["status"] == "complete"
    alignment = load(args.path_identifier_alignment) if args.path_identifier_alignment else None
    if alignment:
        assert alignment["status"] == "verified-source-backed-identifier-alignment"
        assert alignment["specsCommit"] == load(args.fixed_run / "manifest.json")["specs"]["commit"]
    pairs = alignment["pairs"] if alignment else []
    swagger = [item["originalObservation"] for item in proof["occurrences"]]
    groups = defaultdict(lambda: {"swagger": [], "native": []})
    for occurrence in proof["occurrences"]:
        groups[tuple(occurrence["key"])]["swagger"].append(occurrence)
    for finding in fixed_details:
        assert finding["verb"] == "post"
        groups[aligned_context_key(finding, pairs)]["native"].append(finding)
    context_rows = [{
        "key": list(key), "swaggerRaw": len(value["swagger"]),
        "fixedNative": len(value["native"]),
        "swaggerMinusNative": len(value["swagger"]) - len(value["native"]),
        "swaggerProofOrdinals": [o["ordinal"] for o in value["swagger"]],
        "nativeFindings": value["native"],
    } for key, value in sorted(groups.items())]
    one_sided = [row for row in context_rows if not row["swaggerRaw"] or not row["fixedNative"]]
    s_counts = Counter(o["project"] for o in swagger)
    b_counts = Counter(d["project"] for d in before)
    n_counts = Counter(d["project"] for d in fixed)
    project_rows = []
    for project in sorted(r["project"] for r in fixed_results):
        s, b, n = s_counts[project], b_counts[project], n_counts[project]
        project_rows.append({
            "project": project, "swaggerRaw": s, "beforeNative": b, "fixedNative": n,
            "nativeMinusSwagger": n - s, "absoluteDifference": abs(n - s),
            "relativeDifference": abs(n - s) / max(n, s) if max(n, s) else 0,
            "beforeMinusFixed": b - n,
        })
    excluded_after = [f for f in fixed_details if f["templateSourceExclusion"]]
    result = {
        "schemaVersion": 1,
        "status": "requires-investigation" if added or eligible_removed or unpaired or one_sided or excluded_after else (
            "source-backed-contexts-matched-with-raw-multiplicity" if pairs
            else "strict-contexts-matched-with-raw-multiplicity"
        ),
        "limits": "Unprojected source versus latest emitted API version. Contexts retain raw occurrences and are not an automatic equivalent-defect count or acceptance verdict. No query/literal-path case normalization; only separately verified exact source-target-bound placeholder-label pairs are applied when supplied.",
        "fullSuccessfulPopulation": 490,
        "swaggerRaw": len(swagger), "beforeNative": len(before), "fixedNative": len(fixed),
        "beforeConfigured": sum(len(r["rawDiagnostics"]) for r in before_results),
        "beforeSuppressed": sum(len(r["suppressedDiagnostics"]) for r in before_results),
        "fixedConfigured": sum(len(r["rawDiagnostics"]) for r in fixed_results),
        "fixedSuppressed": sum(len(r["suppressedDiagnostics"]) for r in fixed_results),
        "swaggerProjects": len(s_counts), "nativeProjects": len(n_counts),
        "overlapProjects": len(set(s_counts) & set(n_counts)),
        "swaggerOnlyProjects": sorted(set(s_counts) - set(n_counts)),
        "nativeOnlyProjects": sorted(set(n_counts) - set(s_counts)),
        "equalCountProjects": sum(p["nativeMinusSwagger"] == 0 for p in project_rows),
        "swaggerHigherExcess": sum(max(-p["nativeMinusSwagger"], 0) for p in project_rows),
        "nativeHigherExcess": sum(max(p["nativeMinusSwagger"], 0) for p in project_rows),
        "totalAbsoluteDifference": sum(p["absoluteDifference"] for p in project_rows),
        "unexpectedAddedEndpoints": [{"key": list(k), "count": v} for k, v in added.items()],
        "unexpectedEligibleRemovals": eligible_removed,
        "unpairedRemovedTemplateSources": unpaired,
        "excludedTemplateSourcesAfterFix": excluded_after,
        "removedTemplateSourceFindings": removed_findings,
        "contextCount": len(context_rows), "oneSidedContexts": one_sided,
        "contextIdentity": "exact URI except explicitly source-verified path-label pairs" if pairs else "exact URI",
        "pathIdentifierAlignmentPairs": len(pairs),
        "projects": project_rows, "contexts": context_rows,
        "inputHashes": {
            "swaggerProof": hashlib.sha256(args.swagger_proof.read_bytes()).hexdigest(),
            "beforeManifest": hashlib.sha256((args.before_run / "manifest.json").read_bytes()).hexdigest(),
            "fixedManifest": hashlib.sha256((args.fixed_run / "manifest.json").read_bytes()).hexdigest(),
            "helper": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({k: v for k, v in result.items() if k not in (
        "projects", "contexts", "removedTemplateSourceFindings", "oneSidedContexts",
        "unexpectedEligibleRemovals", "unpairedRemovedTemplateSources",
        "excludedTemplateSourcesAfterFix", "unexpectedAddedEndpoints",
    )}))


if __name__ == "__main__":
    main()
