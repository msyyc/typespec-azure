"""Reproduce the published scoped counts from baseline, run JSON and probe primitives."""

import argparse
import collections
import json
from pathlib import Path


def load(file):
    return json.loads(file.read_text(encoding="utf-8-sig"))


def truthy(value):
    return isinstance(value, (dict, list)) or bool(value)


def empty200(responses):
    return any(row["statusCodes"] == 200 and any(not item["hasBody"] or item["bodyIsVoid"] for item in row["variants"]) for row in responses)


def diagnostic_key(row):
    return tuple(row.get(key) for key in ("rule", "message", "sourceFile", "line", "column"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--native-run", required=True, type=Path)
    parser.add_argument("--gap-root", required=True, type=Path)
    parser.add_argument("--baseline-run", required=True, type=Path)
    parser.add_argument("--saved-assessment", required=True, type=Path)
    parser.add_argument("--expected", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    if args.output.exists():
        raise ValueError("Reanalysis output must be new; never overwrite published inputs")
    args.output.mkdir(parents=True)
    saved = load(args.saved_assessment)
    observations = saved["observations"]
    owned = [row for row in observations if row["family"] == "missing-200-schema" and row["swaggerAsyncSelector"] is False]
    source_rows = []
    n_counts = {}
    full_by_index = {}
    for index in range(490):
        result = load(args.native_run / f"native-{index}.json")
        if result["status"] != "success" or result["suppressedDiagnostics"] or result["suppressionReconciliation"]["unmatchedConfiguredCount"]:
            raise ValueError("Incomplete/changed native execution evidence")
        n_counts[result["project"]] = len(result["rawDiagnostics"])
        full_by_index[index] = result
    by_wire = collections.defaultdict(list)
    probe_summary = load(args.gap_root / "probe-attempt-1" / "probe-summary.json")
    for project in probe_summary["programs"]:
        index = project["index"]
        probe = load(args.gap_root / "probe-attempt-1" / f"project-{index}.json")
        actual = collections.Counter(diagnostic_key(row["diagnostic"]) for row in probe["operations"])
        full = collections.Counter(diagnostic_key(row) for row in full_by_index[index]["rawDiagnostics"])
        if actual != full or not probe["originalSourceEntityAndHttpMetadataUnchanged"]:
            raise ValueError("Probe/full multiset or original-entity invariant mismatch")
        for operation in probe["operations"]:
            if operation["nativeLroRecognizedBeforeExposureWalk"] or not empty200(operation["responses"]):
                raise ValueError("Source warning predicate changed")
            row = {"id": f"N-{index}-{operation['ordinal']}", "project": probe["project"], "api": probe["selectedApiVersion"], "metadata": operation, "matches": []}
            source_rows.append(row)
            for selected in operation["selectedMatches"]:
                if selected["verb"] == "post" and empty200(selected["responses"]):
                    by_wire[(probe["project"], selected["path"])].append(row)
    docs = {}

    def operation(row):
        name = row["sourceDocument"]
        if name not in docs:
            file = (args.baseline_run / "dataset").joinpath(*name.split("/")).resolve(strict=True)
            if not file.is_relative_to((args.baseline_run / "dataset").resolve(strict=True)):
                raise ValueError("Baseline document escapes dataset")
            docs[name] = load(file)
        current = docs[name]
        for component in row["path"]:
            current = current[component]
        return current

    matched = []
    for row in owned:
        node = operation(row)
        responses = node["responses"]
        if truthy(responses.get("202")) or node.get("x-ms-long-running-operation") is True or truthy(node.get("x-ms-long-running-operation-options")):
            raise ValueError("Owned synchronous selector changed")
        if "200" not in responses or truthy(responses["200"].get("schema")):
            raise ValueError("Saved200schema predicate changed")
        candidates = [item for item in by_wire[(row["project"], row["path"][1])] if item["api"] == row["apiVersion"]]
        if len(candidates) != 1:
            raise ValueError("Owned operation correspondence is not unique")
        candidates[0]["matches"].append(row["ordinal"])
        matched.append({"swaggerOrdinal": row["ordinal"], "nativeId": candidates[0]["id"], "project": row["project"], "apiVersion": row["apiVersion"], "path": row["path"]})
    classifications = collections.Counter()
    extras = []
    for row in source_rows:
        meta = row["metadata"]
        if row["matches"]:
            classifications["matched-owned"] += 1
            continue
        if not meta["selectedMatches"]:
            states = [state for facts in (meta["operationVersioning"], meta["interfaceVersioning"]) if facts for state in facts["availability"] or [] if state["value"] == row["api"]]
            if not any(state["state"] in ("Removed", "Unavailable") for state in states):
                raise ValueError("Unexplained source-only entity")
            cause = "version-only"
        else:
            candidates = [item for item in observations if item["project"] == row["project"] and item["apiVersion"] == row["api"] and item["path"][1] == meta["path"] and item["family"] == "async-marker"]
            if len(candidates) != 1:
                raise ValueError("Unexplained active source-only warning")
            node = operation(candidates[0])
            if not truthy(node["responses"].get("202")) or node.get("x-ms-long-running-operation") is True or truthy(node["responses"].get("200", {}).get("schema")):
                raise ValueError("Marker early-return witness changed")
            cause = "marker-early-return"
        classifications[cause] += 1
        extras.append({"nativeId": row["id"], "project": row["project"], "cause": cause})
    s_counts = collections.Counter(row["project"] for row in owned)
    all_s = collections.Counter(row["project"] for row in observations)
    vectors = []
    for project, n in sorted(n_counts.items()):
        s = s_counts[project]
        broad = all_s[project]
        vectors.append({"project": project, "swaggerRaw": broad, "ownedSwaggerSyncRaw": s, "typeSpecRawPlusSuppressed": n, "ownedNativeMinusSwagger": n - s, "ownedAbsoluteDifference": abs(n - s), "ownedRelativeDifference": abs(n - s) / max(n, s) if max(n, s) else 0, "broadSwaggerMinusNative": broad - n})
    metrics = {
        "projects": len(n_counts), "swaggerRaw": len(observations),
        "typeSpecConfigured": sum(n_counts.values()), "suppressed": 0,
        "ownedSwagger": len(owned), "matchedOwned": len(matched),
        "distinctMatchedTypeSpec": len({row["nativeId"] for row in matched}),
        "versionOnly": classifications["version-only"], "markerEarlyReturn": classifications["marker-early-return"],
        "broadSwaggerOnlyProjects": len(set(all_s) - {project for project, count in n_counts.items() if count}),
        "sourceOperationCheckContexts": len({(row["project"], row["sourceDocument"], row["apiVersion"], tuple(row["path"]), row["message"]) for row in observations}),
        "sourceOperationSites": len({(row["project"], row["sourceDocument"], row["apiVersion"], tuple(row["path"])) for row in observations}),
        "ownedSwaggerHigherExcess": sum(max(row["ownedSwaggerSyncRaw"] - row["typeSpecRawPlusSuppressed"], 0) for row in vectors),
        "ownedTypeSpecHigherExcess": sum(max(row["typeSpecRawPlusSuppressed"] - row["ownedSwaggerSyncRaw"], 0) for row in vectors),
        "ownedEqualCountProjects": sum(row["ownedSwaggerSyncRaw"] == row["typeSpecRawPlusSuppressed"] for row in vectors),
    }
    expected = load(args.expected)
    if metrics != expected:
        raise ValueError(f"Published assessment mismatch: {metrics!r}")
    for name, value in (("metrics.json", metrics), ("owned-correspondence.json", matched), ("extras.json", extras), ("per-project-vectors.json", vectors)):
        (args.output / name).write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"status": "published-assessment-reproduced", **metrics}, indent=2))


if __name__ == "__main__":
    main()
