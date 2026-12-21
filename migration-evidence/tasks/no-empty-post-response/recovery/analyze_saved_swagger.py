import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path


def load(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def js_truthy(value):
    return isinstance(value, (dict, list)) or bool(value)


def family(message):
    prefixes = {
        "POST operation response codes must be non-empty.": "empty-responses",
        "An async POST operation must set": "async-marker",
        "Long-running POST operations must initially return": "async-status-set",
        "Synchronous POST operations must have": "sync-status-set",
        "200 return code does not have a schema specified.": "missing-200-schema",
        "202 response for a LRO POST operation": "202-schema",
        "204 response for a Sync/LRO POST operation": "204-schema",
    }
    matches = [name for prefix, name in prefixes.items() if message.startswith(prefix)]
    if len(matches) != 1:
        raise ValueError(f"Unknown saved diagnostic family: {message}")
    return matches[0]


def main():
    parser = argparse.ArgumentParser(description="Reanalyze saved PostResponseCodes observations without executing a validator.")
    parser.add_argument("--baseline-run", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    dataset = (args.baseline_run / "dataset").resolve(strict=True)
    index = load(dataset / "validator-results.json")
    entry = index["rules"]["PostResponseCodes"]

    def path_for(name):
        path = dataset.joinpath(*name.replace("\\", "/").split("/")).resolve(strict=True)
        if not path.is_relative_to(dataset):
            raise ValueError("Dataset path escapes the verified baseline.")
        return path

    findings = load(path_for(entry["resultsFile"]))["results"]
    assert len(findings) == entry["count"]
    projects = {
        item["sourcePath"].replace("\\", "/"): item
        for item in load(dataset / "_meta.json")["projects"]
    }
    by_project = defaultdict(list)
    for ordinal, finding in enumerate(findings):
        by_project[finding["project"]].append((ordinal, finding))
    analyzed = []
    for project, observations in by_project.items():
        names = list(dict.fromkeys(projects[project]["swaggerFiles"] + projects[project]["swaggerAssets"]))
        documents = {}
        operation_index = defaultdict(list)
        for name in names:
            if not name.endswith(".json"):
                continue
            document = load(path_for(name))
            if not isinstance(document, dict):
                continue
            documents[name.replace("\\", "/")] = document
            for container in ("paths", "x-ms-paths"):
                for route, item in document.get(container, {}).items():
                    if isinstance(item, dict) and isinstance(item.get("post"), dict):
                        operation_index[(container, route, "post")].append(
                            (name.replace("\\", "/"), document, item["post"])
                        )
        for ordinal, finding in observations:
            reported_path = tuple(finding["path"])
            candidates = operation_index.get(reported_path, [])
            reported = [name.replace("\\", "/") for name in finding.get("sourceDocuments", [])]
            if reported:
                candidates = [item for item in candidates if item[0] in reported]
            row = {
                "ordinal": ordinal,
                "project": project,
                "family": family(finding["message"]),
                "message": finding["message"],
                "path": finding["path"],
                "validatorInputFile": finding.get("validatorInputFile"),
                "savedSourceDocuments": reported,
                "savedSourceAttribution": finding.get("sourceAttribution"),
                "sourceCandidates": [item[0] for item in candidates],
            }
            if len(candidates) != 1:
                row["assessment"] = "unassessed"
                row["reason"] = "Exact operation path does not identify one retained source document."
            else:
                source, document, operation = candidates[0]
                responses = operation.get("responses") or {}
                async_selector = (
                    js_truthy(responses.get("202"))
                    or operation.get("x-ms-long-running-operation") is True
                    or js_truthy(operation.get("x-ms-long-running-operation-options"))
                )
                row.update(
                    assessment="saved-operation-located",
                    sourceDocument=source,
                    apiVersion=document.get("info", {}).get("version"),
                    operationId=operation.get("operationId"),
                    responseCodes=list(responses),
                    swaggerAsyncSelector=async_selector,
                    attributionMethod="reported-source-and-exact-path" if reported else "unique-exact-path-in-retained-project-reference-closure",
                )
            analyzed.append(row)
    analyzed.sort(key=lambda row: row["ordinal"])
    assert len(analyzed) == len(findings)

    def summarize(rows):
        assessed = [row for row in rows if row["assessment"] == "saved-operation-located"]
        keys = {
            (row["project"], row["sourceDocument"], row["apiVersion"], tuple(row["path"]), row["message"])
            for row in assessed
        }
        return {
            "raw": len(rows),
            "projects": len({row["project"] for row in rows}),
            "locatedRaw": len(assessed),
            "sourceOperationCheckContexts": len(keys),
            "unassessedRaw": len(rows) - len(assessed),
        }

    checks = {
        name: summarize([row for row in analyzed if row["family"] == name])
        for name in dict.fromkeys(row["family"] for row in analyzed)
    }
    missing = [row for row in analyzed if row["family"] == "missing-200-schema"]
    result = {
        "schemaVersion": 1,
        "assessment": "saved-Swagger-only-reanalysis; not fresh native execution or semantic equivalence",
        "sourceCommit": index["specsCommit"],
        "rule": "PostResponseCodes",
        "contextIdentity": "project + uniquely located source Swagger document + info.version + exact JSON operation path + full check message; repeated validator inputs collapsed, distinct checks retained",
        "summary": summarize(analyzed),
        "checks": checks,
        "missing200BySavedSwaggerSelector": {
            "sync": summarize([row for row in missing if row.get("swaggerAsyncSelector") is False]),
            "async": summarize([row for row in missing if row.get("swaggerAsyncSelector") is True]),
            "unassessed": summarize([row for row in missing if "swaggerAsyncSelector" not in row]),
        },
        "attributionMethods": dict(Counter(row.get("attributionMethod", "unassessed") for row in analyzed)),
        "observations": analyzed,
        "limits": [
            "Counts are saved diagnostic occurrences and exact saved operation/check contexts, not native defects.",
            "The saved Swagger async selector is not assumed equivalent to native getLroMetadata.",
            "No new Swagger generation, validator execution, TypeSpec compilation or source mutation occurred.",
        ],
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({key: result[key] for key in ("summary", "checks", "missing200BySavedSwaggerSelector", "attributionMethods")}, indent=2))


if __name__ == "__main__":
    main()
