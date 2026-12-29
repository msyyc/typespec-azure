import collections
import json
import re

from resolve_documentation import BASELINE, CAPTURE, FROZEN, ROOT, read, source_group


def main():
    metadata = read(ROOT / "preflight-215-metadata.json")
    receipt = read(ROOT / "preflight-summary.json")
    assert receipt["canonicalConfiguredExact"] and receipt["canonicalSuppressedExact"]
    output = read(ROOT / "correspondence.json")
    current = read(FROZEN / "current-case-ledger.json")
    graph = read(CAPTURE / "metadata" / "215.json")
    nodes = {n["id"]: n for n in graph["semanticGraph"]["nodes"]}
    matched = {(p, tuple(path)) for p, path in output["matchedOriginalGroups"]}
    original = collections.defaultdict(list)
    for f in read(BASELINE / "results" / "by-rule" / "DescriptionMustNotBeNodeName.json")["results"]:
        key = (f["project"], tuple(f["path"]))
        if key[0] == metadata["project"] and key not in matched and f.get("sourceAttribution") == "reported":
            original[key].append(f)
    source_rows = []
    for index, row in enumerate(current["sourceCases"]):
        if row["project"] != metadata["project"] or row["event"]["messageId"] != "uninformative":
            continue
        target = nodes[row["target"]]
        parent = nodes.get(target.get("unionId", target.get("enumId")))
        source_rows.append((index, row, target, parent))
    docs = {}
    added = []
    unresolved = []
    for key, findings in original.items():
        finding = findings[0]
        path = key[1]
        if "x-ms-enum" not in path:
            unresolved.append({"key": key, "reason": "Not an enum member"})
            continue
        filename = finding["swaggerFile"]
        if filename not in docs:
            docs[filename] = read(BASELINE.joinpath(*filename.split("/")))
        schema = docs[filename]["definitions"][path[1]]
        value_node = schema
        for part in path[2:-1]:
            value_node = value_node[part]
        possibilities = []
        for service in metadata["selectedServices"]:
            for enum in service["types"]:
                if enum["defaultSchemaName"] != path[1] or enum["sourceBinding"] != "actual-mutator-source":
                    continue
                source_type = enum["sourceType"]
                if source_type is None:
                    continue
                actual_values = {m["value"] for m in enum["members"] if m["value"] is not None}
                if actual_values != set(schema.get("enum", [])):
                    continue
                members = [m for m in enum["members"] if m["value"] == value_node.get("value")
                           and m["doc"] == value_node.get("description")]
                if len(members) != 1:
                    continue
                member = members[0]
                source_members = [m for m in source_type["members"] if m["value"] == member["value"]
                                  and m["source"] == member["source"] and m["doc"] == member["doc"]]
                if len(source_members) != 1:
                    continue
                for index, row, target, parent in source_rows:
                    location = target["source"]["location"]
                    if parent is None or parent["typeName"] != source_type["typeName"]:
                        continue
                    if tuple(location.get(k) for k in ("sourceFile", "line", "column")) != \
                            tuple(member["source"].get(k) for k in ("sourceFile", "line", "column")):
                        continue
                    if row["doc"] != member["doc"]:
                        continue
                    possibilities.append((index, row, target, enum, member))
        if not possibilities:
            unresolved.append({"project": key[0], "path": list(path), "actualNode": value_node,
                               "reason": "No unique actual selected member/source/diagnostic relationship"})
            continue
        for index, row, target, enum, member in possibilities:
            relation = {
                "sourceCaseIndex": index, "sourceGroup": list(source_group(row)), "sourceTarget": row["target"],
                "selectedTarget": None, "selectedMemberIdentity": member,
                "selectedTargetIdentityBasis": "Actual namespace preflight member/source binding; no old-capture selected Type ID is asserted",
                "semanticOwnerIdentity": enum["sourceType"]["typeName"],
                "surface": "actual-selected-namespace-member-preflight",
                "document": filename, "jsonPath": list(path), "description": row["doc"],
                "witness": {"project": key[0], "apiVersion": metadata["apiVersion"], "method": "schema",
                            "path": "Actual selected namespace declaration; standalone enum definition",
                            "visibility": 1, "namespaceMember": enum["typeName"], "sourceBinding": enum["sourceBinding"],
                            "sourceMember": member, "preflightMetadataSha256": receipt["metadataSha256"]},
                "originalGroup": [key[0], list(path)], "originalReportedDocument": filename,
                "originalNodeName": re.search(r"Node name:'(.*?)'", finding["message"]).group(1),
            }
            added.append(relation)
        matched.add(key)
    output["relations"].extend(added)
    output["matchedOriginalGroups"] = [[p, list(path)] for p, path in sorted(matched, key=repr)]
    output["summary"]["matchedOriginalGroups"] = len(matched)
    output["summary"]["relations"] = len(output["relations"])
    project = next(p for p in output["projects"] if p["index"] == 215)
    project["matchedOriginalGroups"] = sum(p == project["project"] for p, _ in matched)
    project["relations"] += len(added)
    output["authorizedPreflight"] = receipt
    (ROOT / "correspondence.json").write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
    (ROOT / "preflight-correspondence.json").write_text(json.dumps({
        "newOriginalGroups": len({tuple(r["jsonPath"]) for r in added}), "relations": added,
        "unresolved": unresolved, "receipt": receipt,
    }, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"addedOriginalGroups": len({tuple(r["jsonPath"]) for r in added}),
                      "newTotal": len(matched), "DataFactoryRemaining": len(unresolved)}))


if __name__ == "__main__":
    main()
