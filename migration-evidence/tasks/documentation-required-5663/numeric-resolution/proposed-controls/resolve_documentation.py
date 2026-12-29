import collections
import hashlib
import json
import posixpath
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FILES = ROOT.parents[2]
FROZEN = FILES / "numeric-coverage-resolution" / "inputs" / "documentation-required-5663" / "migration-evidence" / "tasks" / "documentation-required-5663"
CAPTURE = FILES / "unassessed-resolution" / "historical-216" / "full-3"
BASELINE = Path(r"C:\dev\worktrees\evidence-template-traversal-6438\.lintdiff-local\shared-inputs\swagger-arm-20261117-6eeeaa99\dataset")
RULE = "DescriptionMustNotBeNodeName"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def normalize(value):
    return value.strip().replace(".", "").lower()


def source_group(row):
    d = row["event"]["diagnostic"]
    return (row["project"], row["event"]["messageId"], d["sourceFile"], d["line"], d["column"])


class Correspondence:
    def __init__(self, graph, source_rows, baseline=BASELINE, original_paths=()):
        self.graph = graph
        self.project = graph["project"]
        self.baseline = baseline
        semantic = graph["semanticGraph"]
        self.nodes = {n["id"]: n for n in semantic["nodes"]}
        self.payload_nodes = {n["id"]: n for n in semantic["payloadGraph"]["nodes"]}
        self.payload_edges = {n["id"]: n for n in semantic["payloadGraph"]["edges"]}
        self.docs = {}
        self.identities = {}
        self.rows = collections.defaultdict(list)
        for index, row in source_rows:
            self.rows[self.identity(row["target"])].append((index, row))
        self.relations = []
        self.seen = set()
        self.errors = []
        self.roots = []
        self.original_paths = set(original_paths)
        self.owner_bindings = []
        self.discriminator_cache = {}

    def identity(self, type_id, stack=()):
        if type_id is None:
            return None
        if type_id in self.identities:
            return self.identities[type_id]
        n = self.nodes[type_id]
        if type_id in stack:
            return ("cycle", n["kind"], n.get("source", {}).get("astNodeId"))
        stack = stack + (type_id,)
        source = n.get("source", {})
        ast = source.get("astNodeId")
        kind = n["kind"]
        if kind in ("String", "Number", "Boolean"):
            result = (kind, n.get("value"))
        elif ast is None:
            result = ("semantic-object", type_id)
        else:
            owner = n.get({"ModelProperty": "modelId", "UnionVariant": "unionId", "EnumMember": "enumId"}.get(kind, "absent"))
            args = tuple(self.argument(a, stack) for a in (n.get("template") or {}).get("args", []))
            result = (kind, ast, self.identity(owner, stack), args)
        self.identities[type_id] = result
        return result

    def argument(self, value, stack):
        if isinstance(value, dict):
            if "typeId" in value:
                return self.identity(value["typeId"], stack)
            return tuple((k, self.argument(v, stack)) for k, v in sorted(value.items()))
        if isinstance(value, list):
            return tuple(self.argument(v, stack) for v in value)
        return value

    def document(self, filename):
        filename = posixpath.normpath(filename)
        if filename not in self.docs:
            path = self.baseline.joinpath(*filename.split("/"))
            if not path.is_file():
                raise ValueError(f"Missing retained reference document: {filename}")
            raw = path.read_bytes()
            self.docs[filename] = (json.loads(raw), hashlib.sha256(raw).hexdigest())
        return self.docs[filename][0]

    def value(self, loc):
        doc, path = loc
        v = self.document(doc)
        for part in path:
            v = v[part]
        return v

    def resolve(self, loc, chain=()):
        value = self.value(loc)
        if not isinstance(value, dict) or "$ref" not in value:
            return loc, chain
        if loc in chain:
            raise ValueError(f"Recursive reference without payload advance: {loc}")
        filename, _, fragment = value["$ref"].partition("#")
        doc = posixpath.normpath(posixpath.join(posixpath.dirname(loc[0]), filename)) if filename else loc[0]
        parts = tuple(x.replace("~1", "/").replace("~0", "~") for x in fragment.lstrip("/").split("/")) if fragment else ()
        return self.resolve((doc, parts), chain + (loc,))

    def find_property(self, loc, name, seen=()):
        resolved, _ = self.resolve(loc)
        if resolved in seen:
            return []
        value = self.value(resolved)
        if not isinstance(value, dict):
            return []
        results = []
        if name in value.get("properties", {}):
            results.append((resolved[0], resolved[1] + ("properties", name)))
        for i, _ in enumerate(value.get("allOf", [])):
            results.extend(self.find_property((resolved[0], resolved[1] + ("allOf", i)), name, seen + (resolved,)))
        return list(dict.fromkeys(results))

    def register(self, type_id, loc, witness, surface):
        n = self.nodes[type_id]
        identities = {self.identity(type_id)}
        # Projected/spread properties keep their actual ancestry; unrelated lexical
        # template instances are not joined merely because a position is shared.
        ancestor = n.get("sourcePropertyId")
        seen = set()
        while ancestor is not None and ancestor not in seen:
            seen.add(ancestor)
            identities.add(self.identity(ancestor))
            ancestor = self.nodes[ancestor].get("sourcePropertyId")
        actual = self.value(loc)
        if not isinstance(actual, dict):
            return
        description = actual.get("description")
        if loc[1] in self.original_paths:
            candidates = [(i, r) for identity in identities for i, r in self.rows.get(identity, [])]
            self.owner_bindings.append({
                "selectedTarget": type_id, "kind": n["kind"], "name": n.get("name"),
                "typeName": n.get("typeName"), "source": n.get("source"),
                "sourcePropertyId": n.get("sourcePropertyId"), "ownerIdentity": repr(self.identity(type_id)),
                "document": loc[0], "jsonPath": list(loc[1] + ("description",)),
                "description": description, "surface": surface, "witness": witness,
                "sourceEventCandidates": [{"sourceCaseIndex": i, "sourceGroup": list(source_group(r)),
                                           "doc": r["doc"], "name": r["name"]} for i, r in candidates],
            })
        for identity in identities:
            for index, row in self.rows.get(identity, []):
                if description != row["doc"]:
                    continue
                self.relations.append({
                    "sourceCaseIndex": index, "sourceGroup": list(source_group(row)),
                    "sourceTarget": row["target"], "selectedTarget": type_id,
                    "semanticOwnerIdentity": repr(identity), "surface": surface,
                    "document": loc[0], "jsonPath": list(loc[1] + ("description",)),
                    "description": description, "witness": witness,
                })

    def enum_values(self, type_id, loc, witness):
        n = self.nodes[type_id]
        ids = n.get("variantIds", n.get("memberIds", []))
        schema = self.value(loc)
        if not isinstance(schema, dict):
            return
        values = schema.get("x-ms-enum", {}).get("values", [])
        for child_id in ids:
            child = self.nodes[child_id]
            if child["kind"] == "UnionVariant":
                literal = self.nodes[child["typeId"]].get("value")
            else:
                literal = child.get("value")
                if literal is None:
                    literal = child.get("name")
            if literal is None:
                continue
            positions = [i for i, v in enumerate(values) if v.get("value") == literal]
            if len(positions) == 1:
                self.register(child_id, (loc[0], loc[1] + ("x-ms-enum", "values", positions[0])), witness, "literal-value-with-rooted-union-owner")

    def advertised_subtype(self, base_loc, value):
        key = (base_loc, value)
        if key in self.discriminator_cache:
            return self.discriminator_cache[key]
        candidates = []
        for doc, (contents, _) in list(self.docs.items()):
            for name, schema in contents.get("definitions", {}).items():
                if schema.get("x-ms-discriminator-value") != value:
                    continue
                for i, branch in enumerate(schema.get("allOf", [])):
                    if isinstance(branch, dict) and "$ref" in branch:
                        try:
                            parent, _ = self.resolve((doc, ("definitions", name, "allOf", i)))
                        except (ValueError, KeyError):
                            continue
                        if parent == base_loc:
                            candidates.append((doc, ("definitions", name)))
                            break
        self.discriminator_cache[key] = list(dict.fromkeys(candidates))
        return self.discriminator_cache[key]

    def walk(self, payload_node_id, loc, witness):
        if payload_node_id is None:
            return
        loc, refs = self.resolve(loc)
        key = (payload_node_id, loc)
        if key in self.seen:
            return
        self.seen.add(key)
        pn = self.payload_nodes[payload_node_id]
        n = self.nodes[pn["typeId"]]
        witness = {**witness, "visibility": pn["visibility"], "referenceChain": [
            {"document": d, "jsonPath": list(p)} for d, p in refs
        ]}
        self.register(n["id"], loc, witness, "operation-rooted-payload-owner")
        if n["kind"] == "Model" and n.get("baseModelId") is not None:
            # A single referenced allOf branch is a concrete base relation, not
            # a definition-name guess. Multiple candidate bases stay unresolved.
            schema = self.value(loc)
            bases = [(loc[0], loc[1] + ("allOf", i)) for i, branch in enumerate(schema.get("allOf", []))
                     if isinstance(branch, dict) and "$ref" in branch]
            if len(bases) == 1:
                base_loc, _ = self.resolve(bases[0])
                self.register(n["baseModelId"], base_loc, witness, "actual-base-model-single-allof-reference")
        if n["kind"] in ("Union", "Enum"):
            self.enum_values(n["id"], loc, witness)
        for eid in pn["edgeIds"]:
            edge = self.payload_edges[eid]
            if edge["kind"] == "property":
                found = self.find_property(loc, edge["jsonName"])
                # Ambiguous composition cannot certify a unique receiving field.
                if len(found) != 1:
                    continue
                field = found[0]
                self.register(edge["propertyId"], field, witness, "rooted-receiving-property-json-name")
                if edge["traversable"]:
                    self.walk(edge["to"], field, witness)
            elif edge["kind"] == "array-item" and "items" in self.value(loc):
                self.walk(edge["to"], (loc[0], loc[1] + ("items",)), witness)
            elif edge["kind"] == "indexer-value" and isinstance(self.value(loc).get("additionalProperties"), dict):
                self.walk(edge["to"], (loc[0], loc[1] + ("additionalProperties",)), witness)
            elif edge["kind"] == "union-variant":
                # Literal union documentation is attributed by its actual value
                # above. Arbitrary union/model lowering is not guessed.
                continue
            elif edge["kind"] == "advertised-discriminator-subtype":
                candidates = self.advertised_subtype(loc, edge["discriminatorValue"])
                # A subtype is admitted only by the actual public semantic edge,
                # exact wire discriminator and retained base-reference identity.
                if len(candidates) == 1:
                    self.walk(edge["to"], candidates[0], {**witness,
                        "advertisedDiscriminator": edge["discriminatorValue"],
                        "retainedBaseDocument": loc[0], "retainedBasePath": list(loc[1])})

    def run(self):
        project_dir = self.baseline / "projects" / Path(*self.project.split("/")) / "swagger"
        operations = collections.defaultdict(list)
        for filename in project_dir.rglob("*.json"):
            doc = filename.relative_to(self.baseline).as_posix()
            contents = self.document(doc)
            if contents.get("info", {}).get("version") != self.graph["apiVersion"]:
                continue
            for path, item in contents.get("paths", {}).items():
                for method in ("get", "put", "patch", "post", "delete", "head", "options"):
                    if method in item:
                        operations[(path, method)].append((doc, ("paths", path, method)))
        semantic = self.graph["semanticGraph"]
        payloads = collections.defaultdict(list)
        source_payloads = collections.defaultdict(list)
        for p in semantic["payloads"]:
            if p["scope"] == "selected":
                payloads[p["operationId"]].append(p)
            elif p["scope"] == "source":
                source_payloads[p["operationId"]].append(p)
        for selected in self.graph["selected"]:
            http = selected["http"]
            for operation_loc in operations.get((http["path"], http["verb"]), []):
                witness = {"project": self.project, "apiVersion": self.graph["apiVersion"],
                           "operationType": selected["typeId"], "sourceOperationType": selected.get("sourceType"),
                           "path": http["path"], "method": http["verb"]}
                self.roots.append({**witness, "document": operation_loc[0]})
                self.register(selected["typeId"], operation_loc, witness, "selected-operation")
                if selected.get("sourceType") is not None:
                    self.register(selected["sourceType"], operation_loc, witness, "actual-mutator-source-operation")
                op = self.value(operation_loc)
                parameters = [(operation_loc[0], operation_loc[1] + ("parameters", i)) for i, _ in enumerate(op.get("parameters", []))]
                path_item = self.value((operation_loc[0], operation_loc[1][:-1]))
                parameters += [(operation_loc[0], operation_loc[1][:-1] + ("parameters", i)) for i, _ in enumerate(path_item.get("parameters", []))]
                for parameter in http.get("parameters", []):
                    candidates = []
                    for ploc in parameters:
                        resolved, _ = self.resolve(ploc)
                        v = self.value(resolved)
                        if v.get("in") == parameter["kind"] and v.get("name") == parameter["name"]:
                            candidates.append(resolved)
                    if len(set(candidates)) == 1:
                        property_id = parameter["property"]["propertyId"]
                        self.register(property_id, candidates[0], witness, "selected-http-parameter-owner-in-and-name")
                        property_type = self.nodes[property_id]["typeId"]
                        if self.nodes[property_type]["kind"] in ("Union", "Enum"):
                            self.enum_values(property_type, candidates[0], witness)
                for payload in payloads[selected["typeId"]]:
                    if payload["role"] == "response":
                        status = payload["statusCodes"]
                        if not isinstance(status, (str, int)):
                            continue
                        status = "default" if status == "*" else str(status)
                        if "schema" not in op.get("responses", {}).get(status, {}):
                            continue
                        loc = (operation_loc[0], operation_loc[1] + ("responses", status, "schema"))
                    elif payload["role"] == "request":
                        bodies = [ploc for ploc in parameters if self.value(self.resolve(ploc)[0]).get("in") == "body"]
                        if len(bodies) != 1:
                            continue
                        body, _ = self.resolve(bodies[0])
                        if "schema" not in self.value(body):
                            continue
                        loc = (body[0], body[1] + ("schema",))
                    else:
                        continue
                    try:
                        self.walk(payload["nodeId"], loc, {**witness, "role": payload["role"], "statusCodes": payload["statusCodes"]})
                        original_roots = [p for p in source_payloads.get(selected.get("sourceType"), [])
                                          if p["role"] == payload["role"] and p["statusCodes"] == payload["statusCodes"]
                                          and p.get("variant") == payload.get("variant")]
                        if len(original_roots) == 1:
                            self.walk(original_roots[0]["nodeId"], loc, {**witness,
                                "role": payload["role"], "statusCodes": payload["statusCodes"],
                                "sourceGraphScope": "actual-mutator-bound-original-operation-root",
                                "selectedPayloadRoot": payload["rootId"],
                                "originalPayloadRoot": original_roots[0]["rootId"]})
                    except (ValueError, KeyError, TypeError) as error:
                        self.errors.append({"root": witness, "error": str(error)})
        unique = {}
        for relation in self.relations:
            key = (relation["sourceCaseIndex"], relation["document"], tuple(relation["jsonPath"]))
            unique.setdefault(key, relation)
        self.relations = list(unique.values())
        return self


def main():
    ledger = read(FROZEN / "current-case-ledger.json")
    originals = read(BASELINE / "results" / "by-rule" / f"{RULE}.json")["results"]
    original_groups = collections.defaultdict(list)
    for finding in originals:
        original_groups[(finding["project"], tuple(finding["path"]))].append(finding)
    by_project = collections.defaultdict(list)
    for index, row in enumerate(ledger["sourceCases"]):
        if row["event"]["messageId"] in ("empty", "uninformative") or row["parameterCheck"]:
            by_project[row["project"]].append((index, row))
    output = {"schemaVersion": 1, "frozenReport": "2fc8c339b45c0e0a7d1061736ac1d72e1db93f2d", "projects": [], "relations": [], "matchedOriginalGroups": []}
    previous_path = ROOT / "first-pass.json"
    previous = read(previous_path) if previous_path.is_file() else None
    output["ownerBindings"] = []
    for project in ledger["sourceProjects"]:
        name = project["project"]
        if name not in by_project and not any(k[0] == name for k in original_groups):
            continue
        prior = next((p for p in previous["projects"] if p["project"] == name), None) if previous else None
        if prior and prior["matchedOriginalGroups"] == prior["originalGroups"]:
            output["projects"].append(prior)
            output["relations"].extend(r for r in previous["relations"] if r["sourceGroup"][0] == name)
            output["matchedOriginalGroups"].extend(k for k in previous["matchedOriginalGroups"] if k[0] == name)
            continue
        graph_path = CAPTURE / "metadata" / f"{project['index']}.json"
        graph = read(graph_path)
        mapper = Correspondence(graph, by_project[name], original_paths=[
            k[1][:-1] for k in original_groups if k[0] == name
        ]).run()
        matched = []
        for relation in mapper.relations:
            if relation["sourceGroup"][1] != "uninformative":
                continue
            key = (name, tuple(relation["jsonPath"]))
            if key not in original_groups:
                continue
            reported = [f for f in original_groups[key] if f.get("sourceAttribution") == "reported" and
                        (relation["document"] == f["swaggerFile"] or relation["document"] in f.get("sourceDocuments", []))]
            # Exact emitted identity and both actual same-check predicates are
            # required. A source-name match alone is not a correspondence edge.
            valid = []
            for finding in reported:
                m = re.search(r"Node name:'(.*?)' Description:'(.*)'", finding["message"], re.S)
                if m and m[2] == relation["description"] and (
                    normalize(m[2]) == "description" or normalize(m[1]) == normalize(m[2])
                ):
                    valid.append(finding)
            if valid:
                matched.append(key)
                relation["originalGroup"] = [name, list(key[1])]
                relation["originalReportedDocument"] = valid[0]["swaggerFile"]
                relation["originalNodeName"] = re.search(r"Node name:'(.*?)'", valid[0]["message"]).group(1)
        matched = set(matched)
        output["matchedOriginalGroups"].extend([[p, list(path)] for p, path in sorted(matched, key=repr)])
        output["relations"].extend(mapper.relations)
        output["ownerBindings"].extend(mapper.owner_bindings)
        output["projects"].append({"project": name, "index": project["index"], "apiVersion": graph["apiVersion"],
                                   "selectedRootContexts": len(mapper.roots), "relations": len(mapper.relations),
                                   "originalGroups": sum(k[0] == name for k in original_groups), "matchedOriginalGroups": len(matched),
                                   "errors": mapper.errors, "documents": [{"path": f, "sha256": sha} for f, (_, sha) in mapper.docs.items()],
                                   "metadataSha256": hashlib.sha256(graph_path.read_bytes()).hexdigest()})
        print(json.dumps({"project": name, "matched": len(matched), "relations": len(mapper.relations), "errors": len(mapper.errors)}), flush=True)
    output["summary"] = {"originalDenominator": len(original_groups), "matchedOriginalGroups": len(output["matchedOriginalGroups"]),
                         "relations": len(output["relations"]), "projects": len(output["projects"]),
                         "errors": sum(len(p["errors"]) for p in output["projects"])}
    (ROOT / "correspondence.json").write_text(json.dumps(output, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(output["summary"]))


if __name__ == "__main__":
    main()
