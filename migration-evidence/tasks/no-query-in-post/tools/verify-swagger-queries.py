import argparse
import hashlib
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit


class Locator:
    def __init__(self, root, virtual_documents=None):
        self.root = root.resolve()
        self.cache = {}
        self.virtual_documents = virtual_documents

    def document(self, path):
        resolved = path.resolve()
        if self.root not in resolved.parents:
            raise ValueError(f"Escaping retained dataset: {path}")
        if resolved not in self.cache:
            if self.virtual_documents is not None:
                self.cache[resolved] = self.virtual_documents[
                    resolved.relative_to(self.root).as_posix()
                ]
            else:
                self.cache[resolved] = json.loads(resolved.read_text(encoding="utf-8"))
        return self.cache[resolved]

    def resolve_parameter(self, parameter, source, seen=()):
        if not isinstance(parameter, dict) or "$ref" not in parameter:
            return parameter, source
        reference = parameter["$ref"]
        parts = urlsplit(reference)
        if parts.scheme or parts.netloc:
            raise ValueError(f"Nonlocal parameter reference: {reference}")
        target = (source.parent / unquote(parts.path)).resolve() if parts.path else source
        identity = (str(target), parts.fragment)
        if identity in seen:
            raise ValueError(f"Cyclic parameter reference: {reference}")
        value = self.document(target)
        fragment = unquote(parts.fragment)
        if fragment:
            if not fragment.startswith("/"):
                raise ValueError(f"Unsupported JSON pointer: {fragment}")
            for token in fragment[1:].split("/"):
                key = token.replace("~1", "/").replace("~0", "~")
                value = value[int(key)] if isinstance(value, list) else value[key]
        return self.resolve_parameter(value, target, (*seen, identity))

    def candidate(self, relative, diagnostic, query, evaluated_version):
        source = (self.root / relative).resolve()
        swagger = self.document(source)
        if swagger.get("info", {}).get("version") != evaluated_version:
            return None, []
        section, uri, verb, _ = diagnostic["path"]
        operation = swagger.get(section, {}).get(uri, {}).get(verb)
        if not isinstance(operation, dict):
            return None, []
        parameters = operation.get("parameters", [])
        if not isinstance(parameters, list):
            return None, ["Operation parameters are not an array"]
        matches = []
        unresolved = []
        for index, parameter in enumerate(parameters):
            try:
                value, origin = self.resolve_parameter(parameter, source)
                if (
                    isinstance(value, dict)
                    and value.get("in") == "query"
                    and value.get("name") == query
                ):
                    matches.append((index, value, origin, "$ref" in parameter))
            except (OSError, ValueError, KeyError, IndexError, TypeError) as error:
                unresolved.append(str(error))
        if not matches or query == "api-version":
            return None, unresolved
        return {
            "swaggerFile": relative,
            "apiVersion": swagger["info"]["version"],
            "operationId": operation.get("operationId"),
            "declarations": [
                {
                    "parameterIndex": index,
                    "origin": origin.relative_to(self.root).as_posix(),
                    "viaReference": referenced,
                    "in": parameter["in"],
                    "name": parameter["name"],
                    "type": parameter.get("type"),
                }
                for index, parameter, origin, referenced in matches
            ],
        }, unresolved

    def locate(self, diagnostic, project, query):
        evaluated_version = project.get("apiVersion")
        proof = {
            "originalSwaggerFile": diagnostic["swaggerFile"],
            "originalValidatorInputFile": diagnostic["validatorInputFile"],
            "originalSourceAttribution": diagnostic["sourceAttribution"],
            "originalSourceDocuments": diagnostic["sourceDocuments"],
            "diagnosticPath": diagnostic["path"],
            "evaluatedApiVersion": evaluated_version,
        }
        if not isinstance(evaluated_version, str):
            return {**proof, "status": "unassessed", "reason": "No evaluated API version"}
        inventory = set(project["swaggerFiles"])
        bound = set(diagnostic["sourceDocuments"]) & inventory
        if diagnostic["sourceAttribution"] == "reported" and diagnostic["swaggerFile"] in inventory:
            bound.add(diagnostic["swaggerFile"])

        def find(paths):
            candidates = []
            unresolved = []
            for relative in sorted(paths):
                candidate, errors = self.candidate(relative, diagnostic, query, evaluated_version)
                if candidate:
                    candidates.append(candidate)
                unresolved.extend({"swaggerFile": relative, "error": e} for e in errors)
            return candidates, unresolved

        candidates, unresolved = find(bound)
        method = "sourceDocuments-or-reported-document"
        if not candidates:
            candidates, errors = find(inventory)
            unresolved.extend(errors)
            method = "recovered-from-same-project-evaluated-version-inventory"
        proof.update({"bindingMethod": method, "candidates": candidates})
        if len(candidates) == 1:
            return {
                **proof,
                "status": "verified-query-violation",
                "documentAttribution": "unique-exact-binding",
                "recoveredDocument": candidates[0]["swaggerFile"],
            }
        if candidates:
            return {
                **proof,
                "status": "verified-query-violation-attribution-limited",
                "documentAttribution": "ambiguous",
                "attributionLimitation": "Several retained same-project/evaluated-version documents contain this exact URI, POST and query declaration. No unique physical diagnostic document is claimed.",
            }
        return {
            **proof,
            "status": "unassessed",
            "documentAttribution": "unresolved",
            "unresolvedReferenceDetails": unresolved,
        }


def self_test():
    uri = "/providers/P/widgets/{name}/submit"
    documents = {
        "input.json": {"info": {"version": "v1"}, "paths": {}},
        "actual.json": {
            "info": {"version": "v1"},
            "paths": {uri: {"post": {
                "operationId": "Widgets_Submit",
                "parameters": [
                    {"$ref": "parameters.json#/parameters/Mode"},
                    {"in": "query", "name": "API-Version"},
                    {"in": "query", "name": "api-version"},
                ],
            }}},
        },
        "parameters.json": {"parameters": {"Mode": {"in": "query", "name": "mode", "type": "string"}}},
        "old.json": {"info": {"version": "v0"}, "paths": {}},
        "cycle.json": {"$ref": "cycle.json"},
    }
    diagnostic = {
        "swaggerFile": "input.json", "validatorInputFile": "input.json",
        "sourceDocuments": [], "sourceAttribution": "input-fallback",
        "path": ["paths", uri, "post", "parameters"],
    }
    project = {"apiVersion": "v1", "swaggerFiles": ["input.json", "actual.json", "old.json"]}
    locator = Locator(Path.cwd() / "locator-memory-controls-6468", documents)
    unique = locator.locate(diagnostic, project, "mode")
    assert unique["recoveredDocument"] == "actual.json"
    assert unique["originalSwaggerFile"] == "input.json"
    assert unique["bindingMethod"].startswith("recovered-from-")
    declaration = unique["candidates"][0]["declarations"][0]
    assert declaration["viaReference"] and declaration["origin"] == "parameters.json"
    assert locator.locate(diagnostic, project, "API-Version")["status"] == "verified-query-violation"
    assert locator.locate(diagnostic, project, "api-version")["status"] == "unassessed"
    assert locator.locate(diagnostic, project, "missing")["status"] == "unassessed"
    documents["second.json"] = documents["actual.json"]
    ambiguous = locator.locate(diagnostic, {**project, "swaggerFiles": [*project["swaggerFiles"], "second.json"]}, "mode")
    assert ambiguous["documentAttribution"] == "ambiguous"
    assert len(ambiguous["candidates"]) == 2 and "recoveredDocument" not in ambiguous
    try:
        locator.document(locator.root.parent / "escape.json")
    except ValueError:
        pass
    else:
        raise AssertionError("Escaping reference accepted")
    try:
        locator.resolve_parameter({"$ref": "cycle.json"}, locator.root / "actual.json")
    except ValueError as error:
        assert "Cyclic" in str(error)
    else:
        raise AssertionError("Cyclic reference accepted")
    return {
        "status": "passed",
        "controls": ["fallback source recovery", "evaluated-version binding", "local parameter reference", "case-sensitive exemption", "ambiguous binding retained", "missing declaration unassessed", "containment", "cycle rejection"],
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dataset", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        print(json.dumps(self_test()))
        return
    if not args.dataset or not args.output:
        parser.error("--dataset and --output are required")
    assert not args.output.exists(), "Preserve previous proof"
    root = args.dataset.resolve()
    index = json.loads((root / "validator-results.json").read_text(encoding="utf-8"))
    shard = root / index["rules"]["ParametersInPost"]["resultsFile"]
    observations = json.loads(shard.read_text(encoding="utf-8"))["results"]
    meta = json.loads((root / "_meta.json").read_text(encoding="utf-8"))
    projects = {p["sourcePath"]: p for p in meta["projects"]}
    locator = Locator(root)
    proofs = []
    for ordinal, observation in enumerate(observations):
        match = re.fullmatch(
            r"(.*) is a query parameter\. Post operation must not contain any query parameter other than api-version\.",
            observation["message"],
        )
        assert match and observation["rule"] == "ParametersInPost"
        assert len(observation["path"]) == 4
        assert observation["path"][0] in ("paths", "x-ms-paths")
        assert observation["path"][2:] == ["post", "parameters"]
        key = [observation["project"], observation["path"][1], "post", match[1]]
        proof = locator.locate(observation, projects[key[0]], key[3])
        proofs.append({"ordinal": ordinal, "key": key, "originalObservation": observation, **proof})
    unassessed = [p["ordinal"] for p in proofs if p["status"] == "unassessed"]
    result = {
        "schemaVersion": 1,
        "status": "partial" if unassessed else "complete",
        "source": "Saved production findings and retained Swagger only; no generation, linter execution or native-coverage conclusion.",
        "rawDiagnostics": len(observations),
        "namedQueryContexts": len({tuple(p["key"]) for p in proofs}),
        "verifiedOccurrences": len(proofs) - len(unassessed),
        "uniqueDocumentBindings": sum(p.get("documentAttribution") == "unique-exact-binding" for p in proofs),
        "recoveredFallbackOccurrences": sum(p["bindingMethod"].startswith("recovered-from-") for p in proofs),
        "ambiguousDocumentOccurrences": [p["ordinal"] for p in proofs if p.get("documentAttribution") == "ambiguous"],
        "unassessedOccurrences": unassessed,
        "shardSha256": hashlib.sha256(shard.read_bytes()).hexdigest(),
        "helperSha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "occurrences": proofs,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, ensure_ascii=True) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({k: v for k, v in result.items() if k != "occurrences"}))


if __name__ == "__main__":
    main()
