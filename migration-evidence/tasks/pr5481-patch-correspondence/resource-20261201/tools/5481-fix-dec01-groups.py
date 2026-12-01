"""Reproduce the complete per-project/target accounting without claiming matches."""
import collections
import json
import pathlib
import sys

task = pathlib.Path(sys.argv[1]).resolve()
out = pathlib.Path(sys.argv[2]).resolve()
load = lambda file: json.loads(file.read_text(encoding="utf-8"))
data = load(task / "resource-20261201/analysis.json")
swagger = load(task / "refresh-20261117-names/staging-comparison/swagger-observations.json")
prior = load(task / "assessment-20261105/results.json")
sw = collections.defaultdict(list)
for row in swagger["results"]:
    sw[row["project"]].append(row)
classifications = {row["project"]: row["swaggerAssessments"] for row in prior["projects"]}
assert len(swagger["results"]) == data["summary"]["swagger"] == 1314
assert sum(len(rows) for rows in sw.values()) == 1314
assert all(len(sw[row["project"]]) == row["swagger"] for row in data["projects"])
assert all(len(rows) == len(classifications[project]) for project, rows in sw.items())
nw = collections.defaultdict(list)
for row in data["warnings"]:
    nw[row["project"]].append(row)
suppressed = collections.defaultdict(list)
for row in data["capturedSuppressed"]:
    if row["included"]:
        suppressed[row["project"]].append(row)
projects = sorted((p for p in data["projects"] if p["difference"]),
                  key=lambda p: (-p["absoluteDifference"], p["project"]))
escape = lambda text: str(text).replace("|", "\\|").replace("\n", " ")
lines = [
    "# Complete project and target differences", "",
    "Counts are individual occurrences in the main report's check scope. No",
    "cross-engine defect identity is inferred. Every original Swagger warning",
    "and configured TypeSpec warning remains in the JSON ledgers. The reported",
    "TypeSpec count also includes one actual registered suppressed callback in",
    "the two-project inspected subset, not exhaustive suppression coverage. Mixed-rule",
    "exclusions are separated below. Matching-count projects remain in",
    "[analysis.json](analysis.json), including any different underlying targets.", "",
    "Swagger causes below are the immutable schema-only assessment, not",
    "new-source verdicts. TypeSpec categories are actual resource predicate",
    "decisions; neither implies the actual custom PUT or API contract is invalid.", "",
    "| Project | Swagger | TypeSpec reported | Configured | Excluded | Swagger - TypeSpec | Absolute |",
    "| --- | ---: | ---: | ---: | ---: | ---: | ---: |",
]
for p in projects:
    lines.append(f"| `{p['project']}` | {p['swagger']} | {p['reported']} | {p['configured']} | {p['excluded']} | {p['difference']:+} | {p['absoluteDifference']} |")
lines += ["", "## Exact groups", ""]
covered_sw = 0
covered_native = 0
for p in projects:
    project = p["project"]
    lines += [f"### {project}", "",
              f"Swagger **{p['swagger']}**, TypeSpec reported **{p['reported']}**",
              f"(configured {p['configured']}, excluded {p['excluded']}, captured suppressed {p['capturedSuppressed']}); difference **{p['difference']:+}**.", "",
              "The table retains different checks at the same path or source position.", "",
              "| Engine / occurrence | Exact target | Observed cause / check |",
              "| --- | --- | --- |"]
    for index, row in enumerate(sw[project]):
        item = classifications[project][index]
        assert item["diagnosticIndex"] == index
        location = json.dumps(row["path"], separators=(",", ":"), ensure_ascii=True)
        name = row["message"].split(" property in patch body")[0]
        cause = item["gapCategory"]
        lines.append(f"| Swagger#{index} | `{escape(row['swaggerFile'])}` `{escape(location)}`; `{escape(name)}` | `{cause}`; retained-after-schema-assessment={str(item['retainedAfterMetadataAssessment']).lower()} |")
        covered_sw += 1
    for row in nw[project]:
        if not row["included"]:
            continue
        d = row["diagnostic"]
        location = f"{d['sourceFile']}:{d.get('line')}:{d.get('column')}"
        details = "; ".join(row.get("memberReasons", [])) or row["family"]
        contexts = row["contexts"]
        if contexts:
            details += "; " + "; ".join(sorted(set(".".join(c["jsonPath"]) for c in contexts)))
        lines.append(f"| TypeSpec#{row['index']} | `{escape(location)}`; {escape(d['message'])} | {escape(details)}; full resource/operation/type contexts in `analysis.json` |")
        covered_native += 1
    for row in suppressed[project]:
        d = row["diagnostic"]
        location = f"{d['sourceFile']}:{d.get('line')}:{d.get('column')}"
        lines.append(f"| TypeSpec suppressed callback #{row['callbackIndex']} | `{escape(location)}`; {escape(d['message'])} | {row['family']}; actual registered capture `registered-capture/{row['source']}` |")
        covered_native += 1
    lines += ["", "**Analysis / proposed action:** apply the linked",
              "[check-family assessment](assessment.md), not raw-count equivalence.",
              "Metadata equality is not ported; missing value/actual-PUT/version",
              "behavior stays explicit. Resource-input findings require model-owner",
              "review or policy exceptions where the custom API is intentionally",
              "asymmetric. The JSON ledger retains exact source counterpart and",
              "visibility evidence, including findings without a Swagger counterpart.", ""]
lines += ["## Excluded mixed-rule findings", "",
          "These 25 registered warnings remain configured but are outside the",
          "selected Swagger correspondence check. They are not zeroed or discarded.", "",
          "| Project / occurrence | Target | Check / exclusion |",
          "| --- | --- | --- |"]
for row in data["warnings"]:
    if row["included"]:
        continue
    d = row["diagnostic"]
    location = f"{d['sourceFile']}:{d.get('line')}:{d.get('column')}"
    lines.append(f"| `{row['project']}` #{row['index']} | `{escape(location)}` | {row['family']}: {escape(row['exclusion'])} |")
assert sum(p["swagger"] for p in projects) == covered_sw
assert sum(p["reported"] for p in projects) == covered_native
lines += ["", "## Reconciliation checks", "",
          f"Differing projects account for {covered_sw} Swagger and {covered_native}",
          "in-scope TypeSpec findings. Equal-count projects are preserved separately;",
          "their equality is not a match claim. Both direction totals, absolute",
          "and relative differences are independently reproducible from all 487",
          "`projects` records in `analysis.json`.", ""]
out.write_text("\n".join(lines), encoding="utf-8", newline="\n")
print(json.dumps({"projectsDiffering": len(projects), "swaggerInDifferingProjects": covered_sw,
                  "typeSpecInDifferingProjects": covered_native, "bytes": out.stat().st_size}))
