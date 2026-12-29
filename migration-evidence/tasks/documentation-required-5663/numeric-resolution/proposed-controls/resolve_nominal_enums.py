import collections
import hashlib
import json
import re
import subprocess

from resolve_documentation import BASELINE, CAPTURE, FROZEN, ROOT, Correspondence, normalize, read

PRODUCER = "42a033215c7512522f4117a71b02dc60b8aff060"
REPOSITORY = r"C:\dev\worktrees\unassessed-candidate-20261229"


def selected_service_namespaces(graph, nodes):
    services = {s["namespace"] for s in graph["selectedServices"]}
    roots = set()
    for selected in graph["selected"]:
        namespace = nodes[selected["typeId"]].get("namespaceId")
        seen = set()
        while namespace is not None and namespace not in seen:
            seen.add(namespace)
            node = nodes[namespace]
            if node.get("typeName") in services:
                roots.add(namespace)
            namespace = node.get("parentNamespaceId", node.get("namespaceId"))
    return roots


def source_service_namespace_pairs(graph, nodes):
    services = {s["namespace"] for s in graph["selectedServices"]}

    def service_root(type_id):
        namespace = nodes[type_id].get("namespaceId") if type_id is not None else None
        seen = set()
        while namespace is not None and namespace not in seen:
            seen.add(namespace)
            node = nodes[namespace]
            if node.get("typeName") in services:
                return namespace
            namespace = node.get("parentNamespaceId", node.get("namespaceId"))
        return None

    pairs = {}
    for selected in graph["selected"]:
        original = service_root(selected.get("sourceType"))
        projected = service_root(selected["typeId"])
        if original is not None and projected is not None:
            pairs[original] = projected
    return pairs


def selected_types(graph, nodes):
    active = set()
    for selected in graph["selected"]:
        for parameter in selected["http"].get("parameters", []):
            active.add(nodes[parameter["property"]["propertyId"]]["typeId"])
    payload_graph = graph["semanticGraph"]["payloadGraph"]
    pnodes = {n["id"]: n for n in payload_graph["nodes"]}
    edges = {e["id"]: e for e in payload_graph["edges"]}
    queue = [p["nodeId"] for p in graph["semanticGraph"]["payloads"] if p["scope"] == "selected" and p["nodeId"] is not None]
    seen = set()
    while queue:
        node_id = queue.pop()
        if node_id in seen:
            continue
        seen.add(node_id)
        n = pnodes[node_id]
        active.add(n["typeId"])
        for edge_id in n["edgeIds"]:
            edge = edges[edge_id]
            active.add(edge["toTypeId"])
            if edge.get("to") is not None and edge.get("traversable"):
                queue.append(edge["to"])
    return active

def has_name_or_version_modifier(node):
    names = {"@friendlyName", "@encodedName", "@added", "@removed", "@renamedFrom", "@typeChangedFrom"}
    for decorator in node.get("decorators", []):
        if decorator["name"] in names:
            return True
        if decorator["name"] == "@clientName":
            args = decorator.get("args", [])
            scope = args[1].get("jsValue") if len(args) > 1 else None
            if isinstance(scope, str):
                scopes = {part.strip() for part in scope.split(",")}
                languages = {"csharp", "java", "python", "javascript", "typescript", "go", "ruby"}
                if scopes and scopes <= languages:
                    continue
            return True
    return False


def introduced_at_selected_version(node, nodes, api_version, roots):
    if node.get("namespaceId") not in roots:
        return node, []
    accepted = []
    decorators = []
    for decorator in node.get("decorators", []):
        if decorator["name"] == "@added":
            args = decorator.get("args", [])
            value = args[0].get("jsValue") if args else None
            type_id = value.get("typeId") if isinstance(value, dict) else None
            version = nodes.get(type_id, {}).get("value")
            if version == api_version:
                accepted.append({"versionType": type_id, "value": version})
                continue
        decorators.append(decorator)
    return {**node, "decorators": decorators}, accepted

def literal_members(node, nodes):
    output = []
    for member_id in node.get("variantIds", node.get("memberIds", [])):
        member = nodes[member_id]
        if any(d["name"] in {"@added", "@removed", "@renamedFrom", "@typeChangedFrom"} for d in member.get("decorators", [])):
            return None
        if member["kind"] == "UnionVariant":
            value_type = nodes[member["typeId"]]
            if value_type["kind"] == "Scalar" and value_type.get("name") == "string":
                continue
            if value_type["kind"] != "String":
                return None
            value = value_type["value"]
        else:
            value = member.get("value")
            if value is None:
                value = member["name"]
            if not isinstance(value, str):
                return None
        name = member.get("name")
        name = name if isinstance(name, str) else value
        output.append((member_id, name, value))
    return output


def prove_nominal(node, schema_name, schema, nodes, namespace_roots):
    if node["kind"] not in ("Union", "Enum") or node.get("namespaceId") not in namespace_roots:
        return None
    if node.get("template") or node.get("externalRef") or has_name_or_version_modifier(node):
        return None
    if node.get("name") != schema_name or node.get("source", {}).get("astNodeId") is None:
        return None
    namespace_name = nodes[node["namespaceId"]].get("typeName", "")
    expected_type_name = f"{namespace_name}.{node['name']}" if namespace_name else node["name"]
    if node.get("typeName") != expected_type_name:
        return None
    if schema.get("type") != "string":
        return None
    members = literal_members(node, nodes)
    if not members:
        return None
    values = {value for _, _, value in members}
    if len(values) != len(members) or values != set(schema.get("enum", [])):
        return None
    emitted = schema.get("x-ms-enum", {}).get("values", [])
    if {value.get("value") for value in emitted} != values:
        return None
    for _, name, value in members:
        matches = [item for item in emitted if item.get("value") == value]
        if len(matches) != 1:
            return None
    ast = node["source"]["astNodeId"]
    for other in nodes.values():
        if other["kind"] not in ("Model", "Scalar", "Enum", "Union"):
            continue
        if other.get("source", {}).get("astNodeId") == ast and other["kind"] == node["kind"]:
            continue
        possible = {other.get("name")}
        for decorator in other.get("decorators", []):
            if decorator["name"] in ("@clientName", "@friendlyName") and decorator.get("args") and \
                    has_name_or_version_modifier({"decorators": [decorator]}):
                first = decorator["args"][0].get("jsValue")
                if isinstance(first, str):
                    possible.add(first)
        if schema_name in possible:
            return None
    return {"kind": "finite code-derived nominal enum identity", "selectedNamespaceType": node["namespaceId"],
            "selectedType": node["id"], "declarationAst": ast, "schemaName": schema_name,
            "literalMembers": [{"selectedMember": i, "name": name, "value": value} for i, name, value in members],
            "naming": "Named primitive enum/union directly under actual selected service namespace, with no applicable AutoRest name modifier. The pinned name getter removes that namespace; both name strategies give this same name. Explicit CSharp/Java/etc-only overrides are ignored by the pinned AutoRest scope getter. All other nominal/name-override collision candidates were rejected.",
            "memberIdentity": "Complete, unique selected literal values inside the code-derived nominal owner; labels are separately checked by the actual source/original predicates, not used as ownership guesses.",
            "visibility": 1, "visibilityBasis": "Pinned original primitive-schema/canonical READ and namespace traversal; these literal types have no property visibility transformation.",
            "producer": PRODUCER}


def admission_roots(node, roots, pairs, active):
    if node.get("namespaceId") in roots:
        return roots
    if node["id"] in active and node.get("namespaceId") in pairs:
        return roots | {node["namespaceId"]}
    return None


def main():
    source = subprocess.run(["git", "--no-pager", "-C", REPOSITORY, "show",
                             f"{PRODUCER}:packages/typespec-autorest/src/openapi.ts"],
                            check=True, capture_output=True).stdout
    text = source.decode("utf-8")
    assert "proxy.writeDefinition(name!, processed, processed.schema)" in text
    assert "getOpenAPITypeName(program, processed.type, typeNameOptions)" in text
    assert "function processUnreferencedSchemas()" in text
    assert "visibility: Visibility.Read" in text
    output = read(ROOT / "correspondence.json")
    ledger = read(FROZEN / "current-case-ledger.json")
    by_project = collections.defaultdict(list)
    for index, row in enumerate(ledger["sourceCases"]):
        if row["event"]["messageId"] in ("uninformative", "empty") or row["parameterCheck"]:
            by_project[row["project"]].append((index, row))
    original = collections.defaultdict(list)
    for finding in read(BASELINE / "results" / "by-rule" / "DescriptionMustNotBeNodeName.json")["results"]:
        original[(finding["project"], tuple(finding["path"]))].append(finding)
    matched = {(p, tuple(path)) for p, path in output["matchedOriginalGroups"]}
    proofs = []
    added = []
    for project in output["projects"]:
        remaining = [key for key in original if key[0] == project["project"] and key not in matched]
        if not remaining:
            continue
        graph = read(CAPTURE / "metadata" / f"{project['index']}.json")
        mapper = Correspondence(graph, by_project[project["project"]])
        roots = selected_service_namespaces(graph, mapper.nodes)
        pairs = source_service_namespace_pairs(graph, mapper.nodes)
        active = selected_types(graph, mapper.nodes)
        checked = set()
        for key in remaining:
            path = key[1]
            if len(path) < 3 or path[0] != "definitions" or "x-ms-enum" not in path:
                continue
            for finding in original[key]:
                if finding.get("sourceAttribution") != "reported":
                    continue
                loc = (finding["swaggerFile"], ("definitions", path[1]))
                if loc in checked:
                    continue
                checked.add(loc)
                if mapper.document(loc[0]).get("info", {}).get("version") != graph["apiVersion"]:
                    continue
                schema = mapper.value(loc)
                candidates = [node for node in mapper.nodes.values()
                              if node["kind"] in ("Enum", "Union") and node.get("name") == path[1]
                              and admission_roots(node, roots, pairs, active) is not None]
                accepted = []
                for node in candidates:
                    checked_node, introduced = introduced_at_selected_version(
                        node, mapper.nodes, graph["apiVersion"], roots)
                    proof = prove_nominal(checked_node, path[1], schema, mapper.nodes,
                                          admission_roots(node, roots, pairs, active))
                    if proof:
                        proof["introducedAtSelectedVersion"] = introduced
                        accepted.append((node, proof))
                if len(accepted) != 1:
                    continue
                node, proof = accepted[0]
                proof["selectedTypeIsDirectlyActive"] = node["id"] in active
                proof["sourceToSelectedNamespace"] = pairs.get(node["namespaceId"], node["namespaceId"])
                proofs.append({"project": project["project"], "apiVersion": graph["apiVersion"],
                               "document": loc[0], "schemaPath": list(loc[1]), **proof})
                witness = {"project": project["project"], "apiVersion": graph["apiVersion"],
                           "operationType": None, "sourceOperationType": None,
                           "path": "retained named primitive definition in selected service namespace",
                           "method": "schema", "visibility": 1, "nominalProducerProof": proof}
                mapper.register(node["id"], loc, witness, "finite-nominal-primitive-definition")
                mapper.enum_values(node["id"], loc, witness)
        for relation in mapper.relations:
            if relation["sourceGroup"][1] != "uninformative":
                continue
            key = (project["project"], tuple(relation["jsonPath"]))
            if key not in original:
                continue
            findings = [f for f in original[key] if f.get("sourceAttribution") == "reported"
                        and f["swaggerFile"] == relation["document"]]
            for finding in findings:
                message = re.search(r"Node name:'(.*?)' Description:'(.*)'", finding["message"], re.S)
                if message and message[2] == relation["description"] and (
                    normalize(message[2]) == "description" or normalize(message[1]) == normalize(message[2])
                ):
                    relation["originalGroup"] = [key[0], list(key[1])]
                    relation["originalReportedDocument"] = finding["swaggerFile"]
                    relation["originalNodeName"] = message[1]
                    matched.add(key)
                    added.append(relation)
                    break
        project["matchedOriginalGroups"] = sum(p == project["project"] for p, _ in matched)
        project["relations"] += len(mapper.relations)
        known_documents = {d["path"] for d in project["documents"]}
        project["documents"].extend({"path": filename, "sha256": sha} for filename, (_, sha) in mapper.docs.items()
                                   if filename not in known_documents)
    output["relations"].extend(added)
    output["matchedOriginalGroups"] = [[p, list(path)] for p, path in sorted(matched, key=repr)]
    output["nominalProofs"] = proofs
    output["originalProducerCodeReceipt"] = {
        "repository": "Azure/typespec-azure", "commit": PRODUCER, "path": "packages/typespec-autorest/src/openapi.ts",
        "sha256": hashlib.sha256(source).hexdigest(),
        "method": "Finite naming/literal-type/selected-namespace proof, not a new original-producer execution or global bijection."}
    output["summary"]["matchedOriginalGroups"] = len(matched)
    output["summary"]["relations"] = len(output["relations"])
    (ROOT / "nominal-proof-recovery.json").write_text(json.dumps({"proofs": proofs, "newRelations": added,
        "sourceReceipt": output["originalProducerCodeReceipt"]}, indent=2) + "\n", encoding="utf-8")
    (ROOT / "correspondence.json").write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"proofs": len(proofs), "addedOriginalGroups": len({(r['sourceGroup'][0], tuple(r['jsonPath'])) for r in added}),
                      "newTotal": len(matched)}))


if __name__ == "__main__":
    main()
