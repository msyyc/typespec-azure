import json
from pathlib import Path


def response_key(case, target):
    assert case["messageId"] == "response", "Do not attribute other naming checks."
    assert target["project"] == case["project"] and target["eventId"] == case["eventId"]
    assert target["path"] == case["evidence"]["path"] and target["verb"] == case["evidence"]["verb"]
    assert target["status"] == 200
    assert len(case["evidence"]["bodies"]) == 1, "Ambiguous response body."
    assert case["evidence"]["bodies"][0]["statusCodes"] == 200
    assert any(
        selected["sourceTypeId"] == case["evidence"]["operationTypeId"]
        and selected["path"] == target["path"] and selected["verb"] == target["verb"]
        for selected in case["evidence"]["selectedOperations"]
    ), "Missing actual source-to-selected-operation relationship."
    assert target["actualSwaggerSchemas"]
    assert all(schema["version"] == case["apiVersion"] for schema in target["actualSwaggerSchemas"])
    assert all(schema["schema"].get("type") == "object" and
               "additionalProperties" in schema["schema"] for schema in target["actualSwaggerSchemas"])
    return (
        "AvoidAnonymousTypes", case["project"],
        ("paths", target["path"], target["verb"], "responses", "200", "schema"),
    )


def recount(data):
    originals = {}
    for finding in data["originalFindings"]:
        key = finding["rule"], finding["project"], tuple(finding["path"])
        originals.setdefault(key, []).append(finding)
    targets = {(p["project"], p["eventId"]): p for p in data["responseTargets"]}
    matches = []
    additional = []
    assert len({c["groupKey"] for c in data["nativeCases"]}) == len(data["nativeCases"])
    for case in data["nativeCases"]:
        assert case["validity"] == "valid"
        if case["messageId"] == "response":
            key = response_key(case, targets[case["project"], case["eventId"]])
            assert key in originals
            matches.append({
                "key": key, "case": case,
                "swaggerRaw": len(originals[key]), "typeSpecRaw": 1,
            })
        else:
            assert case["messageId"] == "default"
            assert not any(key[1] == case["project"] for key in originals)
            additional.append(case)
    matched_keys = {m["key"] for m in matches}
    assert len(matched_keys) == len(matches), "Multiple source events need separate identity adjudication."
    missing = [{"key": key, "raw": len(value)}
               for key, value in originals.items() if key not in matched_keys]
    return {
        "swaggerValidGroups": len(originals),
        "typeSpecValidGroups": len(data["nativeCases"]),
        "matchedResponseGroups": len(matches),
        "uncoveredOriginalGroups": len(missing),
        "additionalSourceGroups": len(additional),
        "percentage": 100 * len(matches) / len(originals),
        "swaggerRaw": len(data["originalFindings"]),
        "typeSpecRaw": len(data["nativeCases"]),
        "matchedSwaggerRaw": sum(m["swaggerRaw"] for m in matches),
        "matchedTypeSpecRaw": len(matches),
        "uncoveredSwaggerRaw": sum(m["raw"] for m in missing),
        "additionalTypeSpecRaw": len(additional),
        "matches": matches, "missing": missing, "additional": additional,
    }


if __name__ == "__main__":
    data = json.loads(Path(__file__).with_suffix(".json").read_text(encoding="utf-8"))
    result = recount(data)
    print(json.dumps({key: value for key, value in result.items()
                      if key not in {"matches", "missing", "additional"}}, indent=2))
