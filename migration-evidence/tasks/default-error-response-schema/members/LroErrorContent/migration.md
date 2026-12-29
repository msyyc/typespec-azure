# Migration report: `LroErrorContent`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [LroErrorContent](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/packages/rulesets/src/spectral/az-arm.ts#L233-L247).
- **TypeSpec rules:** [use-standard-error](https://github.com/Azure/typespec-azure/blob/c162e34ba4f2f9550a4c0c9dbd213bd96194b264/packages/typespec-azure-resource-manager/src/rules/use-standard-error.ts).
- **Implementation PR:** [Azure/typespec-azure#6478](https://github.com/Azure/typespec-azure/pull/6478)

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |                                       Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | -----------------------------------------------: | -------------------------: | ---------------------------: |
|                            999 |                           1,020 | 99.1% (proposed Swagger baseline context recall) |                         59 |                          323 |

## Why diagnostic counts differ

Equivalent cases count the same valid project/path/method/error-status context, not engine warning endpoints. The 990 corresponding contexts reach 991 authored warnings. Two exact source-proven path-parameter renames remain explicit.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                                                                   |
| -------------------------------- | ------: | -------: | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |     990 |      990 | Captured marked-payload predicates and exact HTTP contexts establish correspondence; [investigation](../../runs/issue-6446-20261221/investigation-summary.json).              |
| Swagger False positives          |       0 |        - | Saved true-LRO/reference witnesses support the 999 original contexts; repetitions are retained.                                                                               |
| TypeSpec False Positives         |       - |        0 | Scoped warnings have actual marked nonstandard/bodyless payload witnesses; validity is independent of emitted matching.                                                       |
| Functional issues                |       9 |        0 | Nine unmarked explicit payload checks remain missing from TypeSpec's marked-error predicate; [source/Swagger examples](../../evidence-details.md#unmarked-explicit-payloads). |
| TypeSpec Improvements            |       - |        2 | Marked bodyless errors are valid TypeSpec standard-body findings outside the reference selector.                                                                              |
| Grouped cases (all observations) |     999 |     1020 | Swagger 990 matched + 9 one-sided contexts; TypeSpec 991 corresponding + 29 unmatched warning targets.                                                                        |
| Raw diagnostics                  |    4178 |     1020 | 4,169 repeated-input observations for the matched contexts + 9 explicit gaps; TypeSpec 1,020 configured + 0 suppressed.                                                       |

Matching grouped totals do not imply individual diagnostics pair, and shared keys do not establish operation-level, path-level, or API-version-level parity.

## One-sided cases

There are **9 Swagger-only context groups** and **29 TypeSpec-only warning-target groups**.

| Disposition                                                                                                                                         | Swagger-only | TypeSpec-only |
| --------------------------------------------------------------------------------------------------------------------------------------------------- | -----------: | ------------: |
| **Swagger False positives**                                                                                                                         |            0 |             0 |
| **TypeSpec False Positives**                                                                                                                        |            0 |             0 |
| **Functional issues - Swagger**                                                                                                                     |            0 |             0 |
| **Functional issues - TypeSpec**                                                                                                                    |            9 |             0 |
| &nbsp;&nbsp;Eight unmarked validation-result 400 contexts and one IoTHub 404 wrapper; [cases](../../evidence-details.md#unmarked-explicit-payloads) |            9 |             0 |
| **TypeSpec Improvements**                                                                                                                           |            0 |             2 |
| &nbsp;&nbsp;Marked bodyless 400/404 responses; [examples](../../evidence-details.md#bodyless-errors-and-lro-metadata)                               |            0 |             2 |
| **Needs investigation**                                                                                                                             |            0 |             0 |
| **Outside comparison scope**                                                                                                                        |            0 |            27 |
| &nbsp;&nbsp;Source declarations absent from the selected API version                                                                                |            0 |            19 |
| &nbsp;&nbsp;SDK-only declarations                                                                                                                   |            0 |             4 |
| &nbsp;&nbsp;Source LRO metadata versus emitted true flag                                                                                            |            0 |             4 |
| **Total (unique observed cases)**                                                                                                                   |        **9** |        **29** |

DeploymentStacks supplies `ValidationBadRequestResponse<DeploymentStackValidateResult>` with `@bodyRoot`, not `@error`; its saved 400 points to that result schema. Three original observations there have no selected TypeSpec warning. A different compliant marked default cannot cover them. Any expansion must address SDK exception compatibility; no retirement approval is claimed.

_Comparison limits (non-additive):_ HEAD/unmarked variants, v2+ reference matching versus any-version model identity, source/latest-version availability and SDK/emitted-flag differences remain explicit. Inherited-provider retention is observed repaired in the shared source, not still an open current miss; for [Azure/typespec-azure#6446](https://github.com/Azure/typespec-azure/issues/6446).

## Function-level coverage

| Swagger behavior                            | TypeSpec outcome and limit                                                                                                                                                                                                                                                                  |
| ------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| LRO default/4xx/5xx standard v2+ reference  | **Partial** — 990/999 observed contexts correspond; model identity does not independently enforce the v2+ regex.                                                                                                                                                                            |
| Marked default/explicit nonstandard payload | **Covered in matching observed contexts** — per-variant source checks and actual owner targets are retained; [tests](https://github.com/Azure/typespec-azure/blob/c162e34ba4f2f9550a4c0c9dbd213bd96194b264/packages/typespec-azure-resource-manager/test/rules/use-standard-error.test.ts). |
| Unmarked explicit 400/404 payload           | **Missing original branch** — nine captured checks; keep policy decisions with guideline owners.                                                                                                                                                                                            |
| Standard/nullable/aliased marked errors     | **Recorded compliant controls** — LRO-only/default-only/both/neither controls are distinguished, not rerun.                                                                                                                                                                                 |
| Bodyless/source-only/removed declarations   | **Stronger policy/different population** — all 29 one-sided warnings retain individual cause receipts.                                                                                                                                                                                      |

## Notes

- **Count basis:** 999 valid original contexts and 1,020 valid distinct scoped source warning targets; one context reaches two warnings. Member warnings overlap the default member and are counted once in the main group.
- **TypeSpec impact and files:** 59 compiling projects have scoped observed configured or captured suppressed diagnostics; 323 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4,338` is retained only as historical assessment provenance, not as an impacted-file count.
- **Percentage:** proposed baseline context recall = 990/(990+9) × 100 = 99.1%, not full semantic equivalence.
- **Difference:** 999 − 1,020 = −21 valid keys across different engine domains.
- **Raw difference:** 4,178 − 1,020 = (4,169 − 991) + 9 − 19 − 4 − 2 − 4 = +3,158; Swagger-higher 3,184, TypeSpec-higher 26, absolute 3,210, 477 equal projects. [Ledger](../../runs/issue-6446-20261221/project-accounting.csv).
- **Population scope:** shared repaired 490/490 ARM production capture, zero failures/exclusions, zero captured suppressed findings.
- **Revisions and run policy:** source `c162e34ba4f2f9550a4c0c9dbd213bd96194b264`, core `0c32d530fe090044ad1361ab6bc032e042c2b27a`, compiler 1.19.0, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`; [candidate](../../runs/issue-6446-20261221/candidate.json). Report-only reuse, no new corpus.
- **Validation:** [recorded controls/reviews/CI](../../runs/issue-6446-20261221/validation.json) apply only at documented scope; enabled library versus disabled preset remains separate.
- **Evidence:** [all LRO-only findings](../../runs/issue-6446-20261221/native-only-lro.json), [explicit gaps](../../runs/issue-6446-20261221/unmarked-explicit-gaps.json), [source/Swagger examples](../../evidence-details.md), [recount](../../report-refresh-counts.json), [main report](../../migration.md).
