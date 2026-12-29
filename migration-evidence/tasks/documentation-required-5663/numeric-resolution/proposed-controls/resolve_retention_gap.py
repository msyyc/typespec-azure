import hashlib
import json

from resolve_documentation import BASELINE, CAPTURE, ROOT, read


def main():
    graph = read(CAPTURE / "metadata" / "390.json")
    result = read(CAPTURE / "results" / "390.json")
    nodes = {n["id"]: n for n in graph["semanticGraph"]["nodes"]}
    key = ["definitions", "GroupQuotasEntity", "properties", "properties", "description"]
    original = next(f for f in read(BASELINE / "results" / "by-rule" / "DescriptionMustNotBeNodeName.json")["results"]
                    if f["project"] == graph["project"] and f["path"] == key and f.get("sourceAttribution") == "reported")
    source_event = next(e for e in graph["familyC"]["events"] if e["rule"].endswith("/documentation-required")
                        and e["targetType"] == 15 and e["messageId"] == "uninformative")
    assert source_event["targetContext"] == "library"
    assert source_event["format"] == {"name": "properties", "description": "Properties"}
    assert not any(d["rule"] == source_event["rule"] and d["sourceFile"] == source_event["diagnostic"]["sourceFile"]
                   and d["line"] == source_event["diagnostic"]["line"]
                   for d in result["diagnostics"] + result.get("suppressedDiagnostics", []))
    selected = next(s for s in graph["selected"] if s["typeId"] == 1299)
    assert selected["sourceType"] == 0
    source = nodes[15]
    projected = nodes[1311]
    assert source["modelId"] == 4 and projected["modelId"] == 1301
    assert source["source"]["astNodeId"] == projected["source"]["astNodeId"]
    same_name_other = nodes[62]
    assert same_name_other["typeName"] == "Microsoft.Quota.GroupQuotasEntityPatch.properties"
    assert same_name_other["modelId"] != source["modelId"]
    output = {
        "status": "VERIFIED same-check callback, but absent configured/captured-suppressed retained warning",
        "project": graph["project"], "apiVersion": graph["apiVersion"], "originalGroup": key,
        "original": original, "sourceEvent": source_event, "sourceTarget": source,
        "selectedTarget": projected, "selectedOperation": selected,
        "sourceModel": nodes[4], "selectedModel": nodes[1301],
        "sameNameCounterexample": {"target": 62, "typeName": same_name_other["typeName"],
                                  "model": same_name_other["modelId"], "notThisOriginalViolation": True},
        "cause": "Actual uninformative callback targets a library-origin generic property. The compiler project-location filter does not retain it, despite the project resource's Properties override. This is not suppression, absent predicate execution, or a match to GroupQuotasEntityPatch.properties.",
        "functionalOwner": "TypeSpec diagnostic retention/target attribution",
        "requiredAction": "Retain this original valid unmatched group. Review a project-owned receiving-model or authored augmentation target for the existing rule, with exact field identity and duplicate/noise controls; no production edit or scope retirement is authorized.",
        "sourceRange": graph["semanticGraph"]["sourceRanges"][source["source"]["sourceRangeId"]],
        "receipts": [{"path": f"metadata/390.json", "sha256": hashlib.sha256((CAPTURE / "metadata" / "390.json").read_bytes()).hexdigest()},
                     {"path": f"results/390.json", "sha256": hashlib.sha256((CAPTURE / "results" / "390.json").read_bytes()).hexdigest()}],
    }
    (ROOT / "retention-gap.json").write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"originalUnmatchedGroups": 1, "callback": source_event["targetType"], "retention": "library-filtered"}))


if __name__ == "__main__":
    main()
