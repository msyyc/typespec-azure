import argparse
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import re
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
                relative = resolved.relative_to(self.root).as_posix()
                self.cache[resolved] = self.virtual_documents[relative]
            else:
                self.cache[resolved] = json.loads(
                    resolved.read_text(encoding="utf-8")
                )
        return self.cache[resolved]

    def resolve_parameter(self, parameter, source, seen=()):
        if not isinstance(parameter, dict) or "$ref" not in parameter:
            return parameter, source
        reference = parameter["$ref"]
        parts = urlsplit(reference)
        if parts.scheme or parts.netloc:
            raise ValueError(f"Nonlocal parameter reference: {reference}")
        target = (
            (source.parent / unquote(parts.path)).resolve()
            if parts.path
            else source
        )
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
        matches = [
            (i, parameter, source, False)
            for i, parameter in enumerate(parameters)
            if isinstance(parameter, dict)
            and parameter.get("in") == "query"
            and parameter.get("name") == query
        ]
        unresolved = []
        if not matches:
            for i, parameter in enumerate(parameters):
                try:
                    value, origin = self.resolve_parameter(parameter, source)
                    if (
                        isinstance(value, dict)
                        and value.get("in") == "query"
                        and value.get("name") == query
                    ):
                        matches.append((i, value, origin, "$ref" in parameter))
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
                    "parameterIndex": i,
                    "origin": origin.relative_to(self.root).as_posix(),
                    "viaReference": referenced,
                    "in": parameter["in"],
                    "name": parameter["name"],
                    "type": parameter.get("type"),
                }
                for i, parameter, origin, referenced in matches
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
        if diagnostic["sourceAttribution"] == "reported":
            if diagnostic["swaggerFile"] in inventory:
                bound.add(diagnostic["swaggerFile"])

        def find(paths):
            candidates = []
            unresolved = []
            for relative in sorted(paths):
                candidate, errors = self.candidate(
                    relative, diagnostic, query, evaluated_version
                )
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
        proof["bindingMethod"] = method
        proof["candidates"] = candidates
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
                "attributionLimitation": (
                    "Several retained same-project/evaluated-version documents "
                    "contain this exact URI, GET and query declaration. No unique "
                    "physical diagnostic document is claimed."
                ),
            }
        return {
            **proof,
            "status": "unassessed",
            "documentAttribution": "unresolved",
            "unresolvedReferenceDetails": unresolved,
        }


def self_test():
    uri = "/providers/P/IpAllocations/{name}"

    def swagger(version):
        return {
            "info": {"version": version},
            "paths": {
                uri: {
                    "get": {
                        "operationId": "IpAllocations_Get",
                        "parameters": [{"in": "query", "name": "$expand"}],
                    }
                }
            },
        }

    documents = {
        "input.json": {"info": {"version": "v1"}, "paths": {}},
        "actual.json": swagger("v1"),
        "old.json": swagger("v0"),
    }
    diagnostic = {
        "swaggerFile": "input.json",
        "validatorInputFile": "input.json",
        "sourceDocuments": [],
        "sourceAttribution": "input-fallback",
        "path": ["paths", uri, "get", "parameters"],
    }
    project = {
        "apiVersion": "v1",
        "swaggerFiles": ["input.json", "actual.json", "old.json"],
    }
    locator = Locator(Path.cwd() / "locator-memory-controls", documents)
    unique = locator.locate(diagnostic, project, "$expand")
    assert unique["recoveredDocument"] == "actual.json"
    assert unique["originalSwaggerFile"] == "input.json"
    assert unique["originalSourceAttribution"] == "input-fallback"
    assert unique["bindingMethod"].startswith("recovered-from-")
    documents["second.json"] = swagger("v1")
    ambiguous = locator.locate(
        diagnostic,
        {**project, "swaggerFiles": [*project["swaggerFiles"], "second.json"]},
        "$expand",
    )
    assert ambiguous["documentAttribution"] == "ambiguous"
    assert len(ambiguous["candidates"]) == 2
    assert "recoveredDocument" not in ambiguous
    missing = locator.locate(diagnostic, project, "notDeclared")
    assert missing["status"] == "unassessed"
    try:
        locator.document(locator.root.parent / "escape.json")
    except ValueError:
        pass
    else:
        raise AssertionError("Escaping reference was accepted")
    documents["cycle.json"] = {"$ref": "cycle.json"}
    try:
        locator.resolve_parameter(
            {"$ref": "cycle.json"}, locator.root / "actual.json"
        )
    except ValueError as error:
        assert "Cyclic" in str(error)
    else:
        raise AssertionError("Reference cycle was accepted")
    return {
        "status": "passed",
        "controls": [
            "input fallback recovers unique exact declaration without relabeling original",
            "evaluated version excludes old declaration",
            "ambiguous candidates retain limitation and no selected physical file",
            "missing query remains unassessed",
            "dataset containment",
            "reference cycle rejection",
        ],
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
    root = args.dataset.resolve()
    index = json.loads((root / "validator-results.json").read_text(encoding="utf-8"))
    shard_path = root / index["rules"]["ParametersInPointGet"]["resultsFile"]
    observations = json.loads(shard_path.read_text(encoding="utf-8"))["results"]
    meta = json.loads((root / "_meta.json").read_text(encoding="utf-8"))
    projects = {p["sourcePath"]: p for p in meta["projects"]}
    groups = defaultdict(list)
    for observation in observations:
        match = re.fullmatch(
            r"Query parameter (.*) should be removed\. Point Get's MUST not have query parameters other than api version\.",
            observation["message"],
        )
        if not match:
            raise ValueError(observation["message"])
        groups[
            (observation["project"], observation["path"][1], "get", match[1])
        ].append(observation)
    locator = Locator(root)
    proofs = []
    for key, members in sorted(groups.items()):
        proof = locator.locate(members[0], projects[key[0]], key[3])
        proofs.append(
            {
                "key": list(key),
                "rawOccurrences": len(members),
                "originalObservations": members,
                "bindingScope": (
                    "Representative original observation only; all occurrence "
                    "source/input fields remain unchanged and no file identity "
                    "is inferred for other occurrences."
                ),
                **proof,
            }
        )
    unassessed = [p["key"] for p in proofs if p["status"] == "unassessed"]
    result = {
        "schemaVersion": 1,
        "status": "partial" if unassessed else "complete",
        "source": "Saved production findings/retained Swagger only; no generation or linter execution.",
        "rawDiagnostics": len(observations),
        "namedQueryContexts": len(proofs),
        "verifiedContexts": len(proofs) - len(unassessed),
        "uniqueDocumentBindings": sum(
            p.get("documentAttribution") == "unique-exact-binding" for p in proofs
        ),
        "ambiguousDocumentContexts": [
            p["key"] for p in proofs if p.get("documentAttribution") == "ambiguous"
        ],
        "unassessedContexts": unassessed,
        "shardSha256": hashlib.sha256(shard_path.read_bytes()).hexdigest(),
        "helperSha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "contexts": proofs,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(result, indent=2, ensure_ascii=True) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    print(json.dumps({key: value for key, value in result.items() if key != "contexts"}))


if __name__ == "__main__":
    main()
