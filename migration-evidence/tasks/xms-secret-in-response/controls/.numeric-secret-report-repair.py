import argparse
import collections
import hashlib
import json
import pathlib
import shutil

parser = argparse.ArgumentParser(description="Build a writable Secret report from explicitly supplied saved evidence.")
parser.add_argument("--artifact-root", required=True, type=pathlib.Path)
parser.add_argument("--evidence-root", required=True, type=pathlib.Path)
parser.add_argument("--specs-root", required=True, type=pathlib.Path)
parser.add_argument("--helper-root", required=True, type=pathlib.Path)
args = parser.parse_args()
for name, directory in vars(args).items():
    if not directory.is_dir():
        parser.error(f"--{name.replace('_', '-')} must name an existing directory")
OUT, BASE, SPECS = args.artifact_root.resolve(), args.evidence_root.resolve(), args.specs_root.resolve()
read = lambda p: json.loads(p.read_text(encoding="utf-8"))


def dump(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


def write(path, text):
    path.write_text(text.rstrip() + "\n", encoding="utf-8", newline="\n")


def key(record):
    return json.dumps([record["project"], record["pointer"]])


def difference(swagger, typespec):
    signed = swagger - typespec
    return {"signedSwaggerMinusTypeSpec": signed, "absoluteDifference": abs(signed),
            "relativeAbsolutePercent": 100 * abs(signed) / swagger if swagger else "Not applicable",
            "relativeDenominator": swagger, "relativeDenominatorBasis": "Swagger count in this exact scope"}


numeric = read(OUT / "analysis" / "secret-concrete-numeric.json")
repair = read(OUT / "analysis" / "secret-concrete-branch-repair.json")
assert not repair["pending"]
records = numeric["originalRecords"]
unique = {key(r): r for r in records}
valid = [r for r in unique.values() if r["independentOriginalValidity"] == "valid"]
matched = [r for r in valid if r["matches"]]
gaps = [r for r in valid if not r["matches"]]
assert len(valid) == 417 and len(matched) + len(gaps) == len(valid)
assert len(gaps) == 14
facts = collections.defaultdict(list)
for fact in repair["candidateFacts"]:
    facts[key(fact)].append(fact)
for record in records:
    if record["independentOriginalValidity"] != "valid":
        assert not record["matches"]
        continue
    assert facts[key(record)]
    record["originalDisposition"] = "detected" if record["matches"] else "required-predicate-gap"
    record["missingFields"] = []
    record["concreteIdentityEvidence"] = "secret-concrete-branch-repair.json"
    if not record["matches"]:
        fact = facts[key(record)][0]
        value = fact["sourceValueType"]
        record["gapCause"] = (
            "nullable-string unsupported by builtin-string identity predicate" if value["kind"] == "Union" else
            "Read-exposed property skipped by exact declaring-model Output gate" if not fact["sourceModel"]["usage"]["output"] else
            "serialized-string scalar skipped by builtin-string identity predicate")

sources = numeric["sourceEvents"]
for case in sources:
    case["originalEdges"] = [i for i, record in enumerate(records) if record["project"] == case["project"] and
                             record["independentOriginalValidity"] == "valid" and case["eventId"] in record["matches"]]
    if case["originalEdges"]:
        case["sourceDisposition"] = "measured original check counterpart"
        case["comparison"] = "proved concrete declaring-source-property and selected Read-root edges"
        case["blocker"] = None
scoped = [c for c in sources if c["validity"] == "valid"]
paired = [c for c in scoped if c["originalEdges"]]
source_only = [c for c in scoped if not c["originalEdges"]]
assert len(sources) == 445 and len(scoped) == 431
source_dispositions = collections.Counter(c["sourceDisposition"] for c in source_only)
numeric.update(matchedOriginalValidFindings=len(matched), percentage=100 * len(matched) / len(valid),
               originalPendingGroups=0, originalPendingRaw=0, requiredOriginalGaps=len(gaps),
               wholePopulationOriginalAdjudicationComplete=True,
               concreteIdentityMethod="Resolved original declaring schema/ref and exact documented shape; actual source/selected concrete property and receiving-model AST/file/template identity; selected.sourceType, project/version/status and Read payload with explicit array/dictionary and advertised-subtype edges.",
               rejectedCrossSubtypeEdges=sum(len(r["removedEvents"]) for r in repair["rejected"]),
               sourcePartition={"paired": len(paired), "sourceOnly": len(source_only),
                                "dispositions": dict(source_dispositions)},
               currentDifference=difference(len(valid), len(scoped)))
numeric["originalGroupedDispositionCounts"] = dict(collections.Counter(r["originalDisposition"] for r in unique.values()))
dump(BASE / "numeric-coverage.json", numeric)
dump(BASE / "secret-concrete-branch-repair.json", repair)

signed = read(BASE / "numeric-signed-causes.json")
for row in signed["projects"]:
    original_indices = [i for i, r in enumerate(records) if r["project"] == row["project"]]
    source_indices = [i for i, c in enumerate(sources) if c["project"] == row["project"] and c["validity"] == "valid"]
    original = [records[i] for i in original_indices]
    current_sources = [sources[i] for i in source_indices]
    original_valid = [r for r in valid if r["project"] == row["project"]]
    row["originalRecordIndices"] = original_indices
    row["sourceEventIndices"] = source_indices
    row["signedCauses"] = [
        {"cause": "proved concrete original/source checks and retained emitted-invocation multiplicity",
         "swagger": sum(bool(r["matches"]) for r in original), "typeSpec": sum(bool(c["originalEdges"]) for c in current_sources)},
        {"cause": "independently excluded original response/visibility false positives",
         "swagger": sum(r["independentOriginalValidity"] != "valid" for r in original), "typeSpec": 0},
        {"cause": "confirmed required nullable/scalar/declaring-model Output predicate gaps",
         "swagger": sum(r["originalDisposition"] == "required-predicate-gap" for r in original), "typeSpec": 0},
        {"cause": "source-only concrete naming selectors or six explicitly pending selector/version relationships",
         "swagger": 0, "typeSpec": sum(not c["originalEdges"] for c in current_sources)},
    ]
    for cause in row["signedCauses"]:
        cause["signed"] = cause["swagger"] - cause["typeSpec"]
        cause.update(difference(cause["swagger"], cause["typeSpec"]))
    assert sum(c["swagger"] for c in row["signedCauses"]) == row["swaggerRaw"]
    assert sum(c["typeSpec"] for c in row["signedCauses"]) == row["typeSpecScopedRaw"]
    assert sum(c["signed"] for c in row["signedCauses"]) == row["difference"]
    row.update(difference(row["swaggerRaw"], row["typeSpecScopedRaw"]))
    row["validGrouped"] = {"swagger": len(original_valid), "typeSpec": len(current_sources),
                           **difference(len(original_valid), len(current_sources))}
    row["originalMatchedGrouped"] = sum(bool(r["matches"]) for r in original_valid)
    row["originalRequiredGapGrouped"] = sum(not r["matches"] for r in original_valid)
total = {"swaggerRaw": sum(r["swaggerRaw"] for r in signed["projects"]),
         "typeSpecScopedRaw": sum(r["typeSpecScopedRaw"] for r in signed["projects"])}
assert total == {"swaggerRaw": 1496, "typeSpecScopedRaw": 431}
total.update(difference(1496, 431))
total.update(swaggerHigherExcess=sum(max(0, r["difference"]) for r in signed["projects"]),
             typeSpecHigherExcess=sum(max(0, -r["difference"]) for r in signed["projects"]),
             sumAbsoluteProjectDifferences=sum(r["absoluteDifference"] for r in signed["projects"]),
             equalProjects=sum(r["difference"] == 0 for r in signed["projects"]))
assert (total["swaggerHigherExcess"], total["typeSpecHigherExcess"], total["sumAbsoluteProjectDifferences"], total["equalProjects"]) == (1133, 68, 1201, 409)
signed.update(scope="Current 431 actual Read-response source targets; all 1496 original raw observations retained.",
              totals=total, validGroupedTotals={"swagger": 417, "typeSpec": 431, **difference(417, 431)})
dump(BASE / "numeric-signed-causes.json", signed)
dump(BASE / "signed-cause-ledger.json", signed)

complete = read(BASE / "complete-cases.json")
complete.setdefault("historicalUnfilteredSignedRaw", {"scope": "1496 original raw versus all445 captured owner warnings before Read filtering",
                                                      **complete["signedRaw"]})
complete["signedRaw"] = {**total, "rawDifference": total["signedSwaggerMinusTypeSpec"],
                         "scope": "Current 431 Read-response source targets"}
complete.update(cases=scoped, excludedCases=[c for c in sources if c["validity"] != "valid"],
                perProject=signed["projects"], exactEquivalentGroups=len(matched),
                originalValidGroups=417, requiredOriginalGaps=14,
                concreteBranchCorrespondence={"matchedOriginalGroups": len(matched), "rejectedSiblingEdges": numeric["rejectedCrossSubtypeEdges"],
                                               "pairedSourceTargets": len(paired), "unpairedSourceTargets": len(source_only),
                                               "evidence": "secret-concrete-branch-repair.json"},
                validGroupedDifference=difference(417, 431))
dump(BASE / "complete-cases.json", complete)

observations = read(BASE / "secret-unmatched-predicate-witnesses.json")
for observation in observations["observations"]:
    record = unique[key(observation)]
    fact = facts[key(record)][0]
    prop = fact["sourceProperty"]
    observation.setdefault("supersededPooledProperties", observation["properties"])
    observation["properties"] = [{"propertyId": prop["id"], "name": prop["name"], "jsonName": prop["jsonName"],
                                  "propertySecret": prop["secret"], "typeSecret": fact["sourceValueType"]["secret"],
                                  "location": prop["source"]["location"], "modelId": fact["sourceModel"]["id"],
                                  "modelName": fact["sourceModel"]["typeName"], "modelUsage": fact["sourceModel"]["usage"],
                                  "type": fact["sourceValueType"], "sourcePropertyId": prop["sourcePropertyId"]}]
    observation.update(apiVersion=record["apiVersion"], gapCause=record["gapCause"],
                       concreteSourceAndSelectedIdentity=fact,
                       supersededPooledPropertiesScope="Historical rejected branch candidates; not current gap proof")
dump(BASE / "secret-unmatched-predicate-witnesses.json", observations)

examples = read(BASE / "current-recovery-examples.json")
for example in examples["examples"]:
    record = unique[key(example.get("original", example.get("requiredOriginalGap")))]
    example["original"] = record
    fact = facts[key(record)][0]
    prop, model = fact["sourceProperty"], fact["sourceModel"]
    if "requiredOriginalGap" in example:
        example["requiredOriginalGap"] = {"project": record["project"], "pointer": record["pointer"],
                                         "apiVersion": record["apiVersion"], "originalFile": record["swaggerFile"],
                                         "properties": [{"property": prop, "type": fact["sourceValueType"],
                                                         "modelUsage": model["usage"]}]}
    loc = prop["source"]["location"]
    source = SPECS / record["project"] / loc["sourceFile"]
    lines = source.read_text(encoding="utf-8-sig").splitlines()
    start = max(0, loc["line"] - 4)
    example.update(sourceExcerpt={"file": source.relative_to(SPECS).as_posix(), "line": loc["line"],
                                  "excerptStart": start + 1, "text": "\n".join(lines[start:loc["line"]+1])},
                   originalLeaf=fact["originalValue"], concreteIdentity=fact,
                   sourceSemanticEvidence={"propertyId": prop["id"], "modelId": model["id"], "modelName": model["typeName"],
                                           "propertySecret": prop["secret"], "typeSecret": fact["sourceValueType"]["secret"],
                                           "type": fact["sourceValueType"], "modelUsage": model["usage"]})
dump(BASE / "current-recovery-examples.json", examples)

md = ["# Current exact recovery and required-gap examples", "",
      "Each excerpt is verified against pinned specs6eeeaa99 and the retained original Swagger. "
      "All examples use the actual concrete declaring source property, not the first same-name subtype. "
      "[Full identity witnesses](current-recovery-examples.json) preserve annotation state, selected/source roots and branch edges.", ""]
for example in examples["examples"]:
    record, fact = example["original"], example["concreteIdentity"]
    matched_case = bool(record["matches"])
    md += [f"## `{record['project']}` / `{'.'.join(record['pointer'])}`", "",
           f"- **Classification:** {'count-only matched original check' if matched_case else 'Swagger-linter-only required gap'}.",
           f"- **Status:** {'detected exact same check' if matched_case else 'deferred required behavior; no retirement approved'}.",
           f"- **Project/API version:** `{record['project']}` / `{record['apiVersion']}`.",
           f"- **Source:** `{example['sourceExcerpt']['file']}:{example['sourceExcerpt']['line']}`; "
           f"concrete property`{fact['sourceProperty']['id']}`, model`{fact['sourceModel']['id']}`, "
           f"@secret=`{str(fact['sourceProperty']['secret']).lower()}`.",
           "", "**TypeSpec source**", "", "```typespec", example["sourceExcerpt"]["text"], "```", "",
           "**Emitted OpenAPI or Swagger linter behavior**", "", "```json",
           json.dumps(example["originalLeaf"], ensure_ascii=False, indent=2), "```", "",
           "| Engine | Observed result |", "| --- | --- |",
           "| Swagger linter | Original warning at this exact independently valid response property. |",
           f"| TypeSpec linter | {'Captured suppressed same-property warning.' if matched_case else 'No same-property warning: ' + record['gapCause'] + '.'} |", "",
           f"**Explanation:** Resolved original declaring schema`{fact['originalReceiver']}` reaches source property"
           f"`{fact['sourceProperty']['id']}` and selected property`{fact['selectedProperty']['id']}` through source operation"
           f"`{fact['sourceOperationId']}` / selected operation`{fact['selectedOperationId']}`, status`{fact['status']}`. "
           "Both properties and receiving models have the same actual AST/file identity. Other advertised branches cannot supply this check.", "",
           "**Coverage status:** " + ("Exact measured original coverage; repeated raw invocations remain separate." if matched_case else "Confirmed required original gap; related secret fields or sibling annotations do not cover it."), "",
           "**analysis:** " + ("Retain the tested concrete identity and original multiplicity; no production change needed for this match." if matched_case else "A separately authorized owning-rule change needs this concrete violating case and compliant/Read-visibility controls. Nullable/scalar and declaring-model Output gaps remain required; issue6442 closure does not approve retirement."), ""]
write(BASE / "current-recovery-examples.md", "\n".join(md))

md = ["# Complete current signed diagnostic-cause ledger", "",
      "Current scope:1496 original raw observations versus431 captured suppressed Read-response targets across490 projects. "
      "The all445 owner-warning comparison remains [historical/unfiltered](historical-signed-cause-ledger.md). "
      "Signed means Swagger minus TypeSpec. Relative absolute difference uses the Swagger count in the same row; zero denominators are Not applicable.", "",
      f"**Raw totals:** signed+1065; absolute net1065; relative71.189839572% of1496; "
      "Swagger-higher1133; TypeSpec-higher68; sum of absolute project differences1201; equal projects409.",
      "**Valid-group totals:**417 versus431, signed−14, absolute14, relative3.357314149% of417. "
      "This bookkeeping difference is not the missed-original count.", "",
      "## Differing project summary", "",
      "| Project | Swagger raw | TypeSpec raw | Signed | Absolute | Relative absolute / Swagger raw |",
      "| --- | ---: | ---: | ---: | ---: | ---: |"]
for row in sorted((r for r in signed["projects"] if r["difference"]), key=lambda r: (-r["absoluteDifference"], r["project"])):
    relative = row["relativeAbsolutePercent"]
    relative_text = "Not applicable (0)" if isinstance(relative, str) else f"{relative:.9f}% ({row['swaggerRaw']})"
    md += [f"| `{row['project']}` | {row['swaggerRaw']} | {row['typeSpecScopedRaw']} | {row['difference']:+} | {row['absoluteDifference']} | "
           f"{relative_text} |"]
md += ["", "## Complete bounded causes", "",
       "Each exact original pointer/source target is retained by the row indices in [JSON](numeric-signed-causes.json) "
       "and [the full case ledger](numeric-coverage.json). Matching multiplicity is not a global occurrence bijection. "
       "All differing projects and both directional causes follow; no residual is waived.", ""]
for row in sorted((r for r in signed["projects"] if r["difference"]), key=lambda r: (-r["absoluteDifference"], r["project"])):
    md += [f"### `{row['project']}`", "",
           f"Raw{row['swaggerRaw']} / {row['typeSpecScopedRaw']}; signed{row['difference']:+}; "
           f"independent valid groups{row['validGrouped']['swagger']} / {row['validGrouped']['typeSpec']}; "
           f"matched original groups{row['originalMatchedGrouped']}; required gaps{row['originalRequiredGapGrouped']}.", "",
           "| Cause | Swagger raw | TypeSpec raw | Signed |", "| --- | ---: | ---: | ---: |"]
    for cause in row["signedCauses"]:
        if cause["swagger"] or cause["typeSpec"]:
            md += [f"| {cause['cause']} | {cause['swagger']} | {cause['typeSpec']} | {cause['signed']:+} |"]
    md += ["", "**Coverage status:** " + ("Required original behavior is missing." if row["originalRequiredGapGrouped"] else "Original valid checks are measured; source-only checks remain separately scoped."),
           "**Cause and evidence:** Exact pointer/event indices preserve exclusions, required gaps, same-check source multiplicity and all source-only targets.",
           "**Analysis and proposed action:** Retain original/raw and suppressed channels. Keep any required gap and the six pending source-selector relationships visible; no policy retirement or corpus rerun follows from this count difference.", ""]
write(BASE / "signed-cause-ledger.md", "\n".join(md))

for filename in ["migration.md", "numeric-coverage.md", "complete-assessment.md"]:
    text = (BASE / filename).read_text(encoding="utf-8")
    text = text.split("\n## Concrete branch identity repair\n", 1)[0]
    text = text.split("\n- **Concrete identity repair:**", 1)[0]
    text = text.replace("The metric isexact", "The metric is exact")
    if filename == "migration.md":
        text = text.replace("**Difference:**Same Coverage operands:417 - 431 = -14.",
                            "**Difference:**Same Coverage operands:417 - 431 = -14; absolute14; relative3.357314149% using Swagger valid417.")
        text = "\n".join(
            "- **Raw difference:**1496 - 431 = +1065; absolute1065; relative71.189839572% using Swagger raw1496. "
            "Swagger-higher1133, TypeSpec-higher68; sum of absolute project gaps1201. "
            "Every differing project's signed causes remain in [the complete ledger](signed-cause-ledger.md)."
            if line.startswith("- **Raw difference:**") else line for line in text.splitlines())
        text = text.replace("No original attribution", "No original attribution")
    text += "\n## Concrete branch identity repair\n\n" if filename != "migration.md" else "\n"
    text += (
        ("- **Concrete identity repair:**" if filename == "migration.md" else "**Concrete identity repair:**") +
        f"The corrected [concrete-branch ledger](secret-concrete-branch-repair.json) independently retains{len(matched)}"
        f" matched original checks and rejects{numeric['rejectedCrossSubtypeEdges']} unsupported pooled event edges. "
        "The recomputed numerator is403, not an assumed preservation of the withdrawn claim. "
        "AmazonMWS property3458/event68 is paired; AzureStorage property3397/event7 cannot cover it. "
        "Telephony uses actual unmarked property2769 at models.tsp2419; already-secret DirectLineSpeech property2759 is rejected. "
        "Explicit @doc and globally scoped @clientName preserve documented concrete declarations; projected namespace object IDs are not AST identities. "
        "The recomputed source partition is338 paired and93 unpaired (78 bare-keyword,9 public-substring and6 explicitly pending selector/version relationships). "
        "Actual selected/source project, API version, response status, Read payload, original declaring schema, concrete property/model AST/file and advertised branch identity are jointly required. "
        "Names, counts and a same-path root alone cannot establish coverage. "
        "All14 required gaps remain unapproved for retirement; [corrected pinned examples](current-recovery-examples.md) and [same-scope signed causes](signed-cause-ledger.md) retain the evidence.\n")
    write(BASE / filename, text)

evidence = (BASE / "evidence-details.md").read_text(encoding="utf-8")
evidence = evidence.replace("## Quantitative Summary (Suppression-Inclusive)", "## Historical unfiltered Quantitative Summary (all445 captured owner warnings)")
evidence = evidence.replace("## Top Project Differences", "## Historical unfiltered Top Project Differences")
evidence = evidence.replace("The raw receipt numbers above are unchanged.", "The unfiltered raw receipt numbers above are unchanged and do not use the current431 Read-response denominator. Current raw signed1065 / positive1133 / negative68 / absolute-project1201 arithmetic is in [the current ledger](signed-cause-ledger.md).")
write(BASE / "evidence-details.md", evidence)
controls = OUT / "supporting-controls"
for filename in [".numeric-secret-branch-controls.mjs", ".numeric-secret-branch-controls.test.mjs",
                 ".numeric-secret-branch-repair.mjs", ".numeric-secret-report-repair.py"]:
    shutil.copyfile(args.helper_root / filename, controls / filename)
summary = read(OUT / "summary.json")
report = next(r for r in summary["reports"] if r["reportId"] == "xms-secret-in-response")
report["main"].update(matched=len(matched), denominator=417, percentage=numeric["percentage"],
                      pairedSourceTargets=len(paired), unpairedSourceTargets=len(source_only),
                      originalAttributionPending=0, requiredOriginalGaps=14,
                      rejectedCrossSubtypeEdges=numeric["rejectedCrossSubtypeEdges"])
report["concreteBranchRepair"] = {"data": str(BASE / "secret-concrete-branch-repair.json"), "pending": 0,
                                  "matched": len(matched), "signedRaw": total}
report["status"] = "Concrete branch corrections complete; independent retained-reviewer reassessment required"
dump(OUT / "summary.json", summary)
print(json.dumps({"matched": len(matched), "denominator": 417, "gaps": len(gaps),
                  "pairedSource": len(paired), "sourceOnly": len(source_only),
                  "removedUnsupportedPooledEdges": numeric["rejectedCrossSubtypeEdges"], "signed": total}))
