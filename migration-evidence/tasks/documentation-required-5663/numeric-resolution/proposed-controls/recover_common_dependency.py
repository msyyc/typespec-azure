import collections
import json
import re

from resolve_documentation import BASELINE, CAPTURE, FROZEN, ROOT, read, source_group
from resolve_nominal_enums import has_name_or_version_modifier, prove_nominal


def flatten(node, nodes, visited=frozenset()):
    if node["id"] in visited or has_name_or_version_modifier(node):
        return None
    visited = visited | {node["id"]}
    result = []
    for mid in node.get("variantIds", node.get("memberIds", [])):
        member = nodes[mid]
        if has_name_or_version_modifier(member):
            return None
        value = member.get("value", member.get("name"))
        if member["kind"] == "UnionVariant":
            value_type = nodes[member["typeId"]]
            if value_type["kind"] == "Scalar" and value_type.get("name") == "string":
                continue
            if value_type["kind"] in ("Union", "Enum"):
                nested = flatten(value_type, nodes, visited)
                if nested is None:
                    return None
                result.extend(nested)
                continue
            if value_type["kind"] != "String":
                return None
            value = value_type["value"]
        if not isinstance(value, str):
            return None
        result.append((mid, member.get("name") if isinstance(member.get("name"), str) else value, value))
    return result


def nested_proof(node, schema_name, schema, nodes, namespace):
    members = flatten(node, nodes)
    if not members:
        return None
    # Reuse the existing nominal collision/declaration controls with an exact
    # finite flattened view; retain each real constituent identity separately.
    synthetic = {**node, "variantIds": []}
    proof_nodes = dict(nodes)
    for mid, name, value in members:
        sid = -mid - 1
        proof_nodes[sid] = {**nodes[mid], "id": sid, "kind": "EnumMember", "name": name, "value": value}
        synthetic["variantIds"].append(sid)
    proof = prove_nominal(synthetic, schema_name, schema, proof_nodes, {namespace})
    if proof:
        proof["literalMembers"] = [{"selectedMember": mid, "name": name, "value": value} for mid, name, value in members]
        proof["nestedConstituents"] = True
    return proof


def non_target_added_control(node, schema_name, schema, nodes, namespace, target_value):
    proof_nodes = dict(nodes)
    siblings = []
    for mid in node.get("variantIds", []):
        member = nodes[mid]
        additions = [d for d in member.get("decorators", []) if d["name"] == "@added"]
        if not additions:
            continue
        value = nodes[member["typeId"]].get("value")
        if value == target_value or value not in schema.get("enum", []):
            return None
        # Only an unrelated added literal is relaxed. The selected clone and
        # complete retained literal set must already contain it; target members,
        # name changes, removals and type changes remain under strict controls.
        proof_nodes[mid] = {**member, "decorators": [d for d in member["decorators"] if d["name"] != "@added"]}
        siblings.append({"selectedMember": mid, "value": value, "decorators": additions,
                         "credit": "Not a matched warning target"})
    if not siblings:
        return None
    proof = prove_nominal(node, schema_name, schema, proof_nodes, {namespace})
    if proof:
        proof["nonTargetAddedLiterals"] = siblings
    return proof


def main():
    graph = read(CAPTURE / "metadata" / "358.json")
    nodes = {n["id"]: n for n in graph["semanticGraph"]["nodes"]}
    capture = read(ROOT / "named-metadata" / "metadata" / "358.json")
    receipt = read(ROOT / "named-metadata" / "receipts" / "358.json")
    assert receipt["status"] == "success" and receipt["canonicalComparedBeforeMetadata"]
    assert capture["canonicalMultisetsVerifiedBeforeMetadata"] and capture["noEmission"]
    options = capture["selectedServices"][0]["emitterOptions"]
    assert options["type-name-strategy"] == "name-only"
    roots = []
    for selected in graph["selected"]:
        for response in selected["http"].get("responses", []):
            roots.append(response)
    # This namespace is anchored by an actual selected HTTP payload, not by
    # admitting all siblings of an active service-owned object.
    payload_nodes = {n["id"]: n for n in graph["semanticGraph"]["payloadGraph"]["nodes"]}
    selected_payload_ids = {payload_nodes[p["nodeId"]]["typeId"] for p in graph["semanticGraph"]["payloads"]
                            if p["scope"] == "selected" and p["nodeId"] is not None}
    anchors = [n for n in nodes.values() if n["id"] in selected_payload_ids
               and n.get("typeName") == "Common.NetworkInterface"]
    assert len(anchors) == 1
    namespace = anchors[0]["namespaceId"]
    assert nodes[namespace]["typeName"] == "Common" and namespace == 2745
    source_namespace = nodes[143]["namespaceId"]
    assert source_namespace == 2390
    assert nodes[namespace]["source"]["astNodeId"] == nodes[source_namespace]["source"]["astNodeId"]
    output = read(ROOT / "correspondence.json")
    matched = {(p, tuple(path)) for p, path in output["matchedOriginalGroups"]}
    current = read(FROZEN / "current-case-ledger.json")
    cases = [(i, r) for i, r in enumerate(current["sourceCases"])
             if r["project"] == capture["project"] and r["event"]["messageId"] == "uninformative"]
    originals = collections.defaultdict(list)
    for finding in read(BASELINE / "results" / "by-rule" / "DescriptionMustNotBeNodeName.json")["results"]:
        key = finding["project"], tuple(finding["path"])
        if key[0] == capture["project"] and key not in matched and finding.get("sourceAttribution") == "reported":
            originals[key].append(finding)
    relations, residuals = [], []
    docs = {}
    for key, findings in originals.items():
        finding = findings[0]
        filename = finding["swaggerFile"]
        if filename not in docs:
            docs[filename] = read(BASELINE.joinpath(*filename.split("/")))
        schema = docs[filename]["definitions"][key[1][1]]
        actual = schema
        for part in key[1][2:-1]:
            actual = actual[part]
        candidates = [n for n in nodes.values() if n.get("namespaceId") == namespace
                      and n.get("name") == key[1][1] and n["kind"] in ("Union", "Enum")]
        possibilities = []
        for node in candidates:
            proof = prove_nominal(node, key[1][1], schema, nodes, {namespace})
            if not proof:
                proof = nested_proof(node, key[1][1], schema, nodes, namespace)
            if not proof:
                proof = non_target_added_control(node, key[1][1], schema, nodes, namespace, actual.get("value"))
            if not proof:
                continue
            for member in proof["literalMembers"]:
                if member["value"] != actual.get("value"):
                    continue
                selected_member = nodes[member["selectedMember"]]
                for index, row in cases:
                    source = nodes[row["target"]]
                    if source["source"]["astNodeId"] != selected_member["source"]["astNodeId"]:
                        continue
                    source_owner = nodes[source.get("unionId", source.get("enumId"))]
                    selected_owner = nodes[selected_member.get("unionId", selected_member.get("enumId"))]
                    if source_owner["source"]["astNodeId"] != selected_owner["source"]["astNodeId"]:
                        continue
                    if source_owner["namespaceId"] != source_namespace:
                        continue
                    if row["doc"] != actual.get("description") or row["doc"] != member["name"]:
                        continue
                    possibilities.append((index, row, node, selected_member, proof))
        if len({i for i, *_ in possibilities}) != 1:
            residuals.append({"project": key[0], "path": list(key[1]), "possibilities": len(possibilities)})
            continue
        for index, row, node, selected_member, proof in possibilities:
            relations.append({"sourceCaseIndex": index, "sourceGroup": list(source_group(row)),
                "sourceTarget": row["target"], "selectedTarget": selected_member["id"],
                "semanticOwnerIdentity": nodes[row["target"]].get("enumId", nodes[row["target"]].get("unionId")),
                "surface": "actual-selected-version-dependency-primitive-declaration",
                "document": filename, "jsonPath": list(key[1]), "description": row["doc"],
                "nominalProof": proof, "originalGroup": [key[0], list(key[1])],
                "originalReportedDocument": filename,
                "originalNodeName": re.search(r"Node name:'(.*?)'", finding["message"]).group(1),
                "witness": {"project": key[0], "apiVersion": capture["apiVersion"], "method": "schema",
                    "path": "Actual Common dependency clone; finite retained primitive definition",
                    "visibility": 1, "metadataSha256": receipt["metadataSha256"],
                    "selectedPayloadAnchor": anchors[0]["id"], "selectedDependencyNamespace": namespace,
                    "sourceNamespace": source_namespace, "selectedType": node["id"],
                    "sourceDeclarationAst": selected_member["source"]["astNodeId"],
                    "nameStrategy": "name-only",
                    "reachabilityLimit": "Retained schema proves emission; no global source/emission bijection or absent-payload non-emission inference"}})
        matched.add(key)
    result = {"project": capture["project"], "addedOriginalGroups": len({tuple(r["jsonPath"]) for r in relations}),
              "relations": relations, "residuals": residuals,
              "namespaceAnchor": {"selectedPayload": anchors[0], "selectedNamespace": nodes[namespace],
                                  "sourceNamespace": nodes[source_namespace]},
              "receiptSha256": receipt["metadataSha256"]}
    (ROOT / "common-dependency-proof.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    # Integration is a separate explicit step after these witnesses pass controls.
    print(json.dumps({"addedOriginalGroups": result["addedOriginalGroups"], "residuals": residuals}, indent=2))


if __name__ == "__main__":
    main()
