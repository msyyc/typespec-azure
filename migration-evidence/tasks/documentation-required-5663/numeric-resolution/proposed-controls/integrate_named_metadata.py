import collections
import json
import re

from resolve_documentation import BASELINE, CAPTURE, FROZEN, ROOT, read, source_group


def leaves(type_record):
    result = []
    for member in type_record["members"]:
        if member["value"] is not None:
            result.append(member)
        elif member.get("nestedType") and not member["nestedType"].get("recursive"):
            result.extend(leaves(member["nestedType"]))
    return result


def main(folder=None, support_name="named-metadata-correspondence.json"):
    folder = folder or ROOT / "named-metadata"
    output = read(ROOT / "correspondence.json")
    current = read(FROZEN / "current-case-ledger.json")
    execution = read(folder / "execution.json")
    matched = {(p, tuple(path)) for p, path in output["matchedOriginalGroups"]}
    originals = collections.defaultdict(list)
    for finding in read(BASELINE / "results" / "by-rule" / "DescriptionMustNotBeNodeName.json")["results"]:
        key = (finding["project"], tuple(finding["path"]))
        if key not in matched and finding.get("sourceAttribution") == "reported":
            originals[key].append(finding)
    added = []
    residual = []
    summaries = []
    docs = {}
    for receipt in execution["results"]:
        if receipt["status"] != "success":
            residual.extend({"project": key[0], "path": list(key[1]), "status": "source-prerequisite-failed",
                             "receipt": receipt} for key in originals if key[0] == receipt["project"])
            continue
        assert receipt["canonicalComparedBeforeMetadata"] and receipt["sourceAndPackagesUnchanged"]
        metadata = read(folder / "metadata" / f"{receipt['index']}.json")
        graph = read(CAPTURE / "metadata" / f"{receipt['index']}.json")
        nodes = {n["id"]: n for n in graph["semanticGraph"]["nodes"]}
        cases = []
        for index, row in enumerate(current["sourceCases"]):
            if row["project"] != receipt["project"] or row["event"]["messageId"] != "uninformative":
                continue
            node = nodes[row["target"]]
            parent = nodes.get(node.get("unionId", node.get("enumId")))
            cases.append((index, row, node, parent))
        recovered = []
        for key, findings in originals.items():
            if key[0] != receipt["project"]:
                continue
            finding = findings[0]
            if "x-ms-enum" not in key[1]:
                continue
            filename = finding["swaggerFile"]
            if filename not in docs:
                docs[filename] = read(BASELINE.joinpath(*filename.split("/")))
            schema = docs[filename]["definitions"][key[1][1]]
            actual = schema
            for part in key[1][2:-1]:
                actual = actual[part]
            possibilities = []
            for service in metadata["selectedServices"]:
                for candidate in service["types"]:
                    if candidate["defaultSchemaName"] != key[1][1] or candidate["sourceBinding"] != "actual-mutator-source":
                        continue
                    source_type = candidate.get("sourceType")
                    if not source_type:
                        continue
                    selected_members = leaves(candidate)
                    if {m["value"] for m in selected_members} != set(schema.get("enum", [])):
                        continue
                    members = [m for m in selected_members if m["value"] == actual.get("value")
                               and m["doc"] == actual.get("description")]
                    if len(members) != 1:
                        continue
                    member = members[0]
                    source_members = [m for m in leaves(source_type) if m["value"] == member["value"]
                                      and m["source"] == member["source"] and m["doc"] == member["doc"]]
                    if len(source_members) != 1:
                        continue
                    for index, row, node, parent in cases:
                        if not parent or parent["typeName"] != member["declaredOwner"]:
                            continue
                        if tuple(node["source"]["location"].get(k) for k in ("sourceFile", "line", "column")) != \
                                tuple(member["source"].get(k) for k in ("sourceFile", "line", "column")):
                            continue
                        if row["doc"] == member["doc"]:
                            possibilities.append((index, row, candidate, member))
            if not possibilities:
                residual.append({"project": key[0], "path": list(key[1]), "status": "exact-selected-relation-not-established",
                                 "actualNode": actual, "index": receipt["index"]})
                continue
            for index, row, candidate, member in possibilities:
                relation = {"sourceCaseIndex": index, "sourceGroup": list(source_group(row)),
                    "sourceTarget": row["target"], "selectedTarget": None, "selectedMemberIdentity": member,
                    "semanticOwnerIdentity": candidate["sourceType"]["typeName"],
                    "surface": "authorized-actual-selected-namespace-member",
                    "document": filename, "jsonPath": list(key[1]), "description": row["doc"],
                    "witness": {"project": key[0], "apiVersion": metadata["apiVersion"], "method": "schema",
                                "path": "Actual selected namespace declaration; retained primitive definition", "visibility": 1,
                                "namespaceMember": candidate["typeName"], "sourceBinding": candidate["sourceBinding"],
                                "sourceMember": member, "metadataSha256": receipt["metadataSha256"]},
                    "originalGroup": [key[0], list(key[1])], "originalReportedDocument": filename,
                    "originalNodeName": re.search(r"Node name:'(.*?)'", finding["message"]).group(1)}
                added.append(relation)
            matched.add(key)
            recovered.append(key)
        project = next(p for p in output["projects"] if p["index"] == receipt["index"])
        project["matchedOriginalGroups"] = sum(p == receipt["project"] for p, _ in matched)
        summaries.append({"index": receipt["index"], "project": receipt["project"], "newOriginalGroups": len(recovered)})
    output["relations"].extend(added)
    output["matchedOriginalGroups"] = [[p, list(path)] for p, path in sorted(matched, key=repr)]
    output["summary"]["matchedOriginalGroups"] = len(matched)
    output["summary"]["relations"] = len(output["relations"])
    output["isolatedMetadataExecution" if folder.name == "isolated-metadata" else "namedMetadataExecution"] = execution
    (ROOT / "correspondence.json").write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
    (ROOT / support_name).write_text(json.dumps({
        "projectSummaries": summaries, "relations": added, "residual": residual, "execution": execution,
    }, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"matched": len(matched), "addedOriginalGroups": len({(r["sourceGroup"][0], tuple(r["jsonPath"])) for r in added}),
                      "projectSummaries": summaries, "residualGroups": len(residual)}, indent=2))


if __name__ == "__main__":
    main()
