import collections
import hashlib
import json

from resolve_documentation import CAPTURE, FROZEN, ROOT, Correspondence, read, source_group


class BlankCorrespondence(Correspondence):
    def __init__(self, graph, rows):
        super().__init__(graph, rows)
        self.blank_models = collections.defaultdict(list)
        self.blank_witnesses = []
        for index, row in rows:
            n = self.nodes[row["target"]]
            if n["kind"] == "ModelProperty" and not row["parameterCheck"]:
                self.blank_models[self.identity(n["modelId"])].append((index, row, n))

    def walk(self, payload_node_id, loc, witness):
        if payload_node_id is not None:
            pn = self.payload_nodes[payload_node_id]
            target = self.nodes[pn["typeId"]]
            for index, row, n in self.blank_models.get(self.identity(target["id"]), []):
                resolved, chain = self.resolve(loc)
                fields = self.find_property(resolved, n["jsonName"])
                target_edges = []
                for eid in pn["edgeIds"]:
                    e = self.payload_edges[eid]
                    if e["kind"] == "property" and self.identity(e["propertyId"]) == self.identity(n["id"]):
                        target_edges.append(e)
                self.blank_witnesses.append({
                    "sourceCaseIndex": index, "sourceGroup": list(source_group(row)),
                    "sourceTarget": n["id"], "selectedModel": target["id"],
                    "resourceSourceModel": n["modelId"], "sourcePropertyIsHttpMetadata": n["http"]["metadata"],
                    "sourcePropertyIncludedEdges": target_edges,
                    "schema": {"document": resolved[0], "jsonPath": list(resolved[1])},
                    "actualNameFields": [{"document": d, "jsonPath": list(p),
                                          "value": self.value((d, p))} for d, p in fields],
                    "operation": witness, "visibility": pn["visibility"],
                    "referenceChain": [{"document": d, "jsonPath": list(p)} for d, p in chain],
                })
        return super().walk(payload_node_id, loc, witness)


def main():
    ledger = read(FROZEN / "current-case-ledger.json")
    graph = read(CAPTURE / "metadata" / "357.json")
    rows = [(i, r) for i, r in enumerate(ledger["sourceCases"])
            if r["project"] == graph["project"] and r["event"]["messageId"] == "empty"]
    mapper = BlankCorrespondence(graph, rows).run()
    groups = collections.defaultdict(list)
    for i, row in rows:
        groups[source_group(row)].append((i, row))
    output = {"project": graph["project"], "apiVersion": graph["apiVersion"], "groups": [],
              "witnesses": mapper.blank_witnesses, "errors": mapper.errors}
    for key, members in groups.items():
        witnesses = [w for w in mapper.blank_witnesses if tuple(w["sourceGroup"]) == key]
        actual_owners = [s for _, r in members for s in r["selectedOwners"]]
        absent_parameters = []
        for owner in actual_owners:
            selected = next(s for s in graph["selected"] if s["typeId"] == owner["type"])
            source_parameters = [r for _, r in members if selected.get("sourceType") in r["parameterOwners"]]
            for r in source_parameters:
                n = mapper.nodes[r["target"]]
                same = [p for p in selected["http"]["parameters"]
                        if mapper.identity(p["property"]["propertyId"]) == mapper.identity(n["id"])]
                absent_parameters.append({
                    "sourceTarget": r["target"], "selectedOperation": selected["typeId"],
                    "sourceOperation": selected.get("sourceType"), "path": selected["http"]["path"],
                    "method": selected["http"]["verb"], "sourceParameterName": r["name"],
                    "sameSemanticParameterRetained": same,
                })
        output["groups"].append({
            "sourceGroup": list(key), "raw": len(members), "parameterRaw": sum(r["parameterCheck"] for _, r in members),
            "sourceCaseIndexes": [i for i, _ in members], "selectedPayloadWitnesses": len(witnesses),
            "payloadFieldsWithBlankDescription": sum(w["value"].get("description") == "" for x in witnesses for w in x["actualNameFields"]),
            "sourcePropertyPayloadEdges": sum(len(w["sourcePropertyIncludedEdges"]) for w in witnesses),
            "selectedParameterContexts": absent_parameters,
        })
    output["documents"] = [{"path": f, "sha256": sha} for f, (_, sha) in mapper.docs.items()]
    output["metadataSha256"] = hashlib.sha256((CAPTURE / "metadata" / "357.json").read_bytes()).hexdigest()
    (ROOT / "network-blank-resolution.json").write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"groups": output["groups"], "witnesses": len(mapper.blank_witnesses), "errors": len(mapper.errors)}, indent=2))


if __name__ == "__main__":
    main()
