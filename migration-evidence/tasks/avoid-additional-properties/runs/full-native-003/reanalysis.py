#!/usr/bin/env python3
"""Reconcile saved arm-no-record observations without compiler or session paths."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from collections import Counter
from pathlib import Path


RULE = "@azure-tools/typespec-azure-resource-manager/arm-no-record"
MEMBER = "AvoidAdditionalProperties"


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def verify_integrity(root: Path, manifest: Path):
    entries = load(manifest)["files"]
    for entry in entries:
        logical = entry["path"]
        require("\\" not in logical, f"Nonportable integrity path: {logical}")
        file = (root / logical).resolve()
        require(file.is_relative_to(root), f"Integrity path escapes root: {logical}")
        digest = hashlib.sha256(file.read_bytes()).hexdigest()
        require(digest == entry["publishedSha256"], f"SHA-256 mismatch: {logical}")
    return len(entries)


def analyze(run: Path):
    manifest = load(run / "manifest.json")
    require(manifest["status"] == "complete", "Run is not complete")
    coverage = load(run / "coverage.json")
    rows = coverage["projects"]
    projects = {row["project"]: row for row in rows}
    require(len(projects) == len(rows), "Duplicate coverage project")
    require(len(projects) == coverage["selectedProjectCount"], "Population mismatch")
    require(coverage["assessableProjectCount"] == len(projects), "Unassessed projects")
    require(not coverage["unassessedProjects"], "Unassessed project inventory is not empty")
    require([member["rule"] for member in coverage["members"]] == [MEMBER], "Unexpected members")

    observations = coverage["members"][0]["observations"]
    swagger_counts = Counter()
    occurrence_keys = set()
    file_independent_keys = set()
    for finding in observations:
        require(finding["rule"] == MEMBER, "Unexpected Swagger rule")
        require(finding["project"] in projects, "Swagger observation outside population")
        swagger_counts[finding["project"]] += 1
        path = json.dumps(finding["path"], separators=(",", ":"), ensure_ascii=False)
        occurrence_keys.add((MEMBER, finding["project"], finding["swaggerFile"], path))
        file_independent_keys.add((MEMBER, finding["project"], path))

    shard_root = run / "native-results"
    if not shard_root.is_dir():
        shard_root = run
    files = sorted(path for path in shard_root.glob("native-*.json")
                   if re.fullmatch(r"native-\d+\.json", path.name))
    workers = {}
    source_keys = set()
    raw_counts = Counter()
    suppressed_counts = Counter()
    locationless = 0
    for file in files:
        worker = load(file)
        require(worker["status"] == "success", f"Failed worker: {file.name}")
        project = worker["project"]
        require(project in projects and project not in workers, f"Invalid worker project: {project}")
        workers[project] = worker
        reconciliation = worker["suppressionReconciliation"]
        require(reconciliation["unmatchedConfiguredCount"] == 0, f"Unmatched configured: {project}")
        raw = worker["rawDiagnostics"]
        suppressed = worker["suppressedDiagnostics"]
        require(reconciliation["configuredCount"] == len(raw), f"Configured mismatch: {project}")
        require(reconciliation["capturedSuppressedCount"] == len(suppressed), f"Suppressed mismatch: {project}")
        require(reconciliation["preSuppressionCount"] == len(raw) + len(suppressed),
                f"Pre-suppression mismatch: {project}")
        raw_counts[project] = len(raw)
        suppressed_counts[project] = len(suppressed)
        for finding in raw + suppressed:
            require(finding["rule"] == RULE, f"Unexpected TypeSpec rule: {project}")
            location = (finding.get("sourceFile"), finding.get("line"), finding.get("column"))
            if all(value is not None for value in location):
                source_keys.add((RULE, project, *location))
            else:
                locationless += 1

    require(set(workers) == set(projects), "Worker/coverage project inventories differ")
    differences = []
    for project, row in projects.items():
        swagger = swagger_counts[project]
        raw = raw_counts[project]
        suppressed = suppressed_counts[project]
        total = raw + suppressed
        require(swagger == row["validatorRawCount"], f"Swagger project mismatch: {project}")
        require(raw == row["nativeRawCount"], f"Configured project mismatch: {project}")
        require(suppressed == row["nativeSuppressedCount"], f"Suppressed project mismatch: {project}")
        require(total == row["nativeTotalWithSuppressedCount"], f"Inclusive project mismatch: {project}")
        gap = swagger - total
        require(gap == row["inclusiveRawDifference"], f"Signed project mismatch: {project}")
        differences.append({
            "project": project,
            "swagger": swagger,
            "typeSpecConfigured": raw,
            "typeSpecSuppressed": suppressed,
            "typeSpecUnfilteredTotal": total,
            "swaggerMinusTypeSpec": gap,
            "typeSpecMinusSwagger": -gap,
            "absoluteDifference": abs(gap),
            "relativeAbsoluteDifference": abs(gap) / max(swagger, total) if max(swagger, total) else 0,
        })

    swagger_projects = {project for project in projects if swagger_counts[project]}
    type_spec_projects = {project for project in projects if raw_counts[project] + suppressed_counts[project]}
    checks = {
        "validatorProjects": swagger_projects,
        "nativeInclusiveProjects": type_spec_projects,
        "inclusiveOverlapProjects": swagger_projects & type_spec_projects,
        "inclusiveValidatorOnlyProjects": swagger_projects - type_spec_projects,
        "inclusiveNativeOnlyProjects": type_spec_projects - swagger_projects,
    }
    for field, expected in checks.items():
        require(set(coverage[field]) == expected, f"Project-set mismatch: {field}")
    summary = {
        "assessedProjects": len(projects),
        "failedProjects": 0,
        "swaggerRaw": len(observations),
        "swaggerOccurrenceLocations": len(occurrence_keys),
        "swaggerFileIndependentLocations": len(file_independent_keys),
        "typeSpecConfigured": sum(raw_counts.values()),
        "typeSpecSuppressed": sum(suppressed_counts.values()),
        "typeSpecUnfilteredTotal": sum(raw_counts.values()) + sum(suppressed_counts.values()),
        "typeSpecInclusiveSourceLocations": len(source_keys),
        "typeSpecLocationless": locationless,
        "swaggerProjects": len(swagger_projects),
        "typeSpecInclusiveProjects": len(type_spec_projects),
        "inclusiveOverlapProjects": len(swagger_projects & type_spec_projects),
        "swaggerOnlyProjects": sorted(swagger_projects - type_spec_projects),
        "typeSpecOnlyProjects": sorted(type_spec_projects - swagger_projects),
        "equalRawProjects": sum(row["swaggerMinusTypeSpec"] == 0 for row in differences),
        "swaggerHigherProjects": sum(row["swaggerMinusTypeSpec"] > 0 for row in differences),
        "typeSpecHigherProjects": sum(row["swaggerMinusTypeSpec"] < 0 for row in differences),
        "swaggerExcess": sum(max(row["swaggerMinusTypeSpec"], 0) for row in differences),
        "typeSpecExcess": sum(max(-row["swaggerMinusTypeSpec"], 0) for row in differences),
        "totalAbsoluteDifference": sum(row["absoluteDifference"] for row in differences),
        "scopedTypeSpecOriginalPolicyTotal": None,
        "scopeStatus": "unassessed; arithmetic and location summaries are not diagnostic correspondence",
        "replayKind": "saved-observation arithmetic only; neither linter was rerun",
    }
    for field, expected in (
        ("validatorRawCount", summary["swaggerRaw"]),
        ("validatorFileIndependentCount", summary["swaggerFileIndependentLocations"]),
        ("nativeRawCount", summary["typeSpecConfigured"]),
        ("nativeSuppressedCount", summary["typeSpecSuppressed"]),
        ("nativeTotalWithSuppressedCount", summary["typeSpecUnfilteredTotal"]),
    ):
        require(coverage[field] == expected, f"Coverage total mismatch: {field}")
    require(summary["swaggerRaw"] - summary["typeSpecUnfilteredTotal"] ==
            summary["swaggerExcess"] - summary["typeSpecExcess"], "Directional gap mismatch")
    return {"summary": summary, "projects": sorted(differences, key=lambda row: row["project"])}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-root", required=True, type=Path)
    parser.add_argument("--integrity-root", type=Path)
    parser.add_argument("--integrity", type=Path)
    parser.add_argument("--expected-summary", type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    require(args.integrity is None or args.integrity_root is not None,
            "--integrity requires --integrity-root")
    result = analyze(args.run_root.resolve())
    if args.integrity:
        result["integrityFilesVerified"] = verify_integrity(
            args.integrity_root.resolve(), args.integrity.resolve())
    if args.expected_summary:
        require(result["summary"] == load(args.expected_summary), "Expected summary mismatch")
    with args.output.open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(result, stream, indent=2, ensure_ascii=False)
        stream.write("\n")
    print(json.dumps(result["summary"], indent=2))


if __name__ == "__main__":
    main()
