import collections
import json
import re

from resolve_documentation import BASELINE, CAPTURE, FROZEN, ROOT, Correspondence, read
from resolve_nominal_enums import has_name_or_version_modifier, selected_service_namespaces, selected_types


def main():
    output = read(ROOT / "correspondence.json")
    ledger = read(FROZEN / "current-case-ledger.json")
    matched = {(p, tuple(path)) for p, path in output["matchedOriginalGroups"]}
    added = []
    proofs = []
    for index, name, prop_name in [(288, "ObjectStatusDefinition", "complianceState"), (398, "DatabaseCreateProperties", "accessKeysAuthentication")]:
        graph = read(CAPTURE / "metadata" / f"{index}.json")
        rows = [(i, r) for i, r in enumerate(ledger["sourceCases"])
                if r["project"] == graph["project"] and r["event"]["messageId"] == "uninformative"]
        mapper = Correspondence(graph, rows)
        roots = selected_service_namespaces(graph, mapper.nodes)
        active = selected_types(graph, mapper.nodes)
        models = [n for n in mapper.nodes.values() if n["kind"] == "Model" and n.get("name") == name
                  and n["id"] in active and n.get("namespaceId") in roots and not n.get("template")
                  and not n.get("sourceModels") and not has_name_or_version_modifier(n)]
        assert len(models) == 1
        model = models[0]
        fields = [mapper.nodes[i] for i in model["propertyIds"] if mapper.nodes[i]["jsonName"] == prop_name]
        assert len(fields) == 1
        field = fields[0]
        assert field["modelId"] == model["id"]
        union = mapper.nodes[field["typeId"]]
        for finding in read(BASELINE / "results" / "by-rule" / "DescriptionMustNotBeNodeName.json")["results"]:
            key = (finding["project"], tuple(finding["path"]))
            if key in matched or key[0] != graph["project"] or finding.get("sourceAttribution") != "reported":
                continue
            if tuple(finding["path"][:4]) != ("definitions", name, "properties", prop_name):
                continue
            loc = (finding["swaggerFile"], ("definitions", name, "properties", prop_name))
            actual = mapper.value(loc)
            values = {v["value"] for v in actual["x-ms-enum"]["values"]}
            literal_values = {mapper.nodes[mapper.nodes[i]["typeId"]].get("value") for i in union["variantIds"]
                              if mapper.nodes[mapper.nodes[i]["typeId"]]["kind"] == "String"}
            assert values == literal_values
            witness = {"project": graph["project"], "apiVersion": graph["apiVersion"], "method": "schema",
                       "path": "Actual selected model/property-to-inline-enum relation", "visibility": 1,
                       "selectedModelType": model["id"], "selectedPropertyType": field["id"],
                       "selectedEnumType": union["id"], "sourceModelAst": model["source"]["astNodeId"],
                       "sourcePropertyAst": field["source"]["astNodeId"],
                       "baseModelType": model.get("baseModelId"), "fieldIsDirectOwnedProperty": True,
                       "modelNamePolicy": "Actual selected active, non-template, unmodified model directly under service namespace; CSharp-only names excluded by pinned AutoRest getter."}
            mapper.enum_values(union["id"], loc, witness)
            proofs.append(witness | {"document": loc[0], "schemaPath": list(loc[1]), "actualField": actual})
        for relation in mapper.relations:
            key = (graph["project"], tuple(relation["jsonPath"]))
            if key in matched:
                continue
            relation["originalGroup"] = [key[0], list(key[1])]
            relation["originalReportedDocument"] = relation["document"]
            node = mapper.value((relation["document"], tuple(relation["jsonPath"][:-1])))
            relation["originalNodeName"] = node["name"]
            relation["surface"] = "actual-selected-model-property-inline-enum"
            added.append(relation)
            matched.add(key)
        project = next(p for p in output["projects"] if p["index"] == index)
        project["matchedOriginalGroups"] = sum(p == project["project"] for p, _ in matched)
    output["relations"].extend(added)
    output["matchedOriginalGroups"] = [[p, list(path)] for p, path in sorted(matched, key=repr)]
    output["summary"]["matchedOriginalGroups"] = len(matched)
    output["summary"]["relations"] = len(output["relations"])
    (ROOT / "correspondence.json").write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
    (ROOT / "inline-enum-proof.json").write_text(json.dumps({"proofs": proofs, "relations": added}, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"addedOriginalGroups": len({tuple(r["jsonPath"]) for r in added}), "total": len(matched)}))


if __name__ == "__main__":
    main()
