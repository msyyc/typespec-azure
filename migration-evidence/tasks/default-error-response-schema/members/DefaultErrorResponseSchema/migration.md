# Migration report: `DefaultErrorResponseSchema`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [DefaultErrorResponseSchema / R4007](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/packages/rulesets/src/native/legacyRules/DefaultErrorResponseSchema.ts).
- **TypeSpec rules:** [use-standard-error](https://github.com/Azure/typespec-azure/blob/c162e34ba4f2f9550a4c0c9dbd213bd96194b264/packages/typespec-azure-resource-manager/src/rules/use-standard-error.ts).
- **Implementation PR:** [Azure/typespec-azure#6478](https://github.com/Azure/typespec-azure/pull/6478)

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |                                      Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | ----------------------------------------------: | -------------------------: | ---------------------------: |
|                            273 |                           4,671 | 100% (proposed Swagger baseline context recall) |                        129 |                          828 |

## Why diagnostic counts differ

Swagger groups are project/path/method/default contexts; TypeSpec groups are distinct operation/owner payload-warning targets. Independent schema/property and marked-payload witnesses precede matching.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                                                       |
| -------------------------------- | ------: | -------: | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |     273 |      273 | All 273 malformed-default contexts have actual corresponding payload warnings, including five observed inherited-provider repairs.                                |
| Swagger False positives          |       0 |        - | Saved defaults lack the required schema/nested error/code/message shape. Repetition is not invalidity.                                                            |
| TypeSpec False Positives         |       - |        0 | Scoped captured marked custom/default payloads violate the independent standard-model requirement.                                                                |
| Functional issues                |       0 |        0 | No confirmed missing current observed default context. HEAD/unmarked source limits remain, with no captured case count invented.                                  |
| TypeSpec Improvements            |       - |     4285 | Property-presence-valid custom defaults are still nonstandard TypeSpec models; [verified example](../../evidence-details.md#standard-model-identity).             |
| Grouped cases (all observations) |     273 |     4671 | Swagger 273 shared + 0 one-sided; TypeSpec 273 corresponding + 4,398 additional warning targets.                                                                  |
| Raw diagnostics                  |     762 |     4671 | Network 528 observations for 39 contexts; other contexts 234/234. Shared owner 5,161 excludes 450 missing-response and 40 explicit-only warnings for this member. |

Matching grouped totals do not imply individual diagnostics pair, and shared keys do not establish operation-level, path-level, or API-version-level parity.

## One-sided cases

There are **0 Swagger-only**, **4,398 TypeSpec-only** and **273 shared** default contexts/target groups.

| Disposition                                                                                                                                                 | Swagger-only | TypeSpec-only |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------- | -----------: | ------------: |
| **Swagger False positives**                                                                                                                                 |            0 |             0 |
| **TypeSpec False Positives**                                                                                                                                |            0 |             0 |
| **Functional issues - Swagger**                                                                                                                             |            0 |             0 |
| **Functional issues - TypeSpec**                                                                                                                            |            0 |             0 |
| **TypeSpec Improvements**                                                                                                                                   |            0 |          4285 |
| &nbsp;&nbsp;Custom defaults pass nested property presence but violate standard-model identity; [example](../../evidence-details.md#standard-model-identity) |            0 |          4285 |
| **Needs investigation**                                                                                                                                     |            0 |             0 |
| **Outside comparison scope**                                                                                                                                |            0 |           113 |
| &nbsp;&nbsp;SDK-only overrides; [source evidence](../../evidence-details.md#source-population)                                                              |            0 |            46 |
| &nbsp;&nbsp;Source declarations absent from the selected API version; [source evidence](../../evidence-details.md#source-population)                        |            0 |            67 |
| **Total (unique observed cases)**                                                                                                                           |        **0** |      **4398** |

The WorkBookOperations interface now retains the inherited custom-error warning at `main.tsp:43`; its project error has top-level code/message and lacks outer error. The observed shared delta is 42 added/0 removed, not 42 new default defects: five structural misses close, 37 existing-policy identity warnings remain separate. For [Azure/typespec-azure#6446](https://github.com/Azure/typespec-azure/issues/6446); [source/Swagger excerpt](../../evidence-details.md#inherited-provider-repair).

_Comparison limits (non-additive):_ source/latest-version, HEAD/unmarked defaults, SDK customization and fallback-input attribution remain explicit. Source-backed recovery of 17 literal representations is matching repair, not another corpus.

## Function-level coverage

| Swagger behavior                                        | TypeSpec outcome and limit                                                                                                                                                                                                 |
| ------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Existing default lacks schema/nested error/code/message | **Covered in 273 observed contexts** — source/property witnesses and exact HTTP contexts; no missing-default requirement is invented.                                                                                      |
| Inherited provider operation customizes error type      | **Repaired target retention** — five actual structural misses warn at authored interfaces. Independent-owner/order/suppression controls are recorded.                                                                      |
| Standard errors, aliases and nullable standard bodies   | **Compliant in recorded controls** — [actual tests](https://github.com/Azure/typespec-azure/blob/c162e34ba4f2f9550a4c0c9dbd213bd96194b264/packages/typespec-azure-resource-manager/test/rules/use-standard-error.test.ts). |
| Structurally valid custom default                       | **Stronger TypeSpec model requirement** — 4,285 valid source-policy findings, not original-check recall gains.                                                                                                             |
| HEAD/unmarked malformed defaults                        | **Missing original scope** — discriminating controls/source guards retain the limit; no policy retirement is inferred.                                                                                                     |

## Notes

- **Count basis:** 273 valid original default contexts and 4,671 valid distinct scoped TypeSpec warning targets; member totals overlap the LRO member and must not be added.
- **TypeSpec impact and files:** 129 compiling projects have scoped observed configured or captured suppressed diagnostics; 828 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4,338` is retained only as historical assessment provenance, not as an impacted-file count.
- **Percentage:** proposed baseline context recall = 273/(273+0) × 100. It does not establish HEAD/unmarked semantics or full migration equivalence.
- **Difference:** 273 − 4,671 = −4,398 valid keys in different engine domains.
- **Raw difference:** 762 − 4,671 = (528 − 39) + (234 − 234) − 4,285 − 46 − 67 = −3,909; Swagger-higher 0, TypeSpec-higher 3,909, 375 equal projects. [Complete ledger](../../runs/issue-6446-20261221/project-accounting.csv).
- **Population scope:** shared repaired 490/490 ARM production capture, zero failures/exclusions, zero captured suppressed findings.
- **Revisions and run policy:** source `c162e34ba4f2f9550a4c0c9dbd213bd96194b264`, core `0c32d530fe090044ad1361ab6bc032e042c2b27a`, compiler 1.19.0, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`; [candidate](../../runs/issue-6446-20261221/candidate.json). No new corpus or control was run.
- **Validation:** [recorded checks/reviews/CI](../../runs/issue-6446-20261221/validation.json) apply only at documented scope; default activation remains separate from forced-rule capture.
- **Evidence:** [main report](../../migration.md), [source/Swagger examples and controls](../../evidence-details.md), [recount](../../report-refresh-counts.json).
