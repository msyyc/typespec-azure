# LroErrorContent coverage

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/use-standard-error` is assessed against Swagger linter
[`LroErrorContent`](https://github.com/Azure/azure-openapi-validator/blob/a970d991d2785184d2786b85e0a345dc3f37bc25/docs/lro-error-content.md).
Original implementation: [Azure/typespec-azure#5451](https://github.com/Azure/typespec-azure/pull/5451).

## 2. Coverage

All **490 / 490** frozen ARM projects compiled without failures or exclusions.
This member attributes `1,020` captured warnings to marked default/4xx/5xx payloads on source-LRO
operations or exact saved LRO contexts. This source profile is broader than existing emitted
`schema.$ref` selection. The shared `5,161` total is not attributed wholesale to this member.
Captured suppressed findings were **0 across all 490 projects**.

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |          4,178 |           1,020 |

**Assessed coverage:** **990 / 999** project/path/method/response-status contexts have predicate-backed
matches; **9** unmarked explicit payload checks remain missing. The 990 matched default contexts
correspond to 991 authored warnings, including one source multiplicity. Two literal parameter-name
differences are resolved from actual authored annotations, not fuzzy matching.
Observed Swagger-bearing project overlap is **57 / 58**; `deploymentStacks` contains three unmarked
400 validation results and no selected TypeSpec finding.

**Analysis:** Reference matching and model identity differ. The source profile also includes removed
declarations, SDK overrides, bodyless errors and four source-metadata/emitted-flag differences.
These are not full equivalence evidence.
See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Grouped checks use exact `(project, path, method, response status)` values, with the two
[source-backed literal renames](../../runs/issue-6446-20261221/literal-path-transforms.json) applied explicitly.

| Difference (with evidence)                                                                            | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | analysis                                                                                                                                                   |
| ----------------------------------------------------------------------------------------------------- | ----------------------------------: | --------------------------------------: | ---------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Matched default-reference contexts](../../evidence-details.md#matched-check-multiplicity)            |                         4,169 / 990 |                                     991 | Repeated saved inputs contribute +3,179 observations, offset by one additional authored warning at one context. Retain raw counts.                         |
| [Unmarked explicit 400/404 payloads](../../evidence-details.md#unmarked-explicit-payloads)            |                               9 / 9 |                                       0 | Missing original check scope remains. Do not credit warnings for a different marked default.                                                               |
| [Unavailable API-version declarations](../../evidence-details.md#source-population)                   |                               0 / 0 |                                      19 | Source/latest-version population difference; preserve source checking.                                                                                     |
| [SDK-only declarations](../../evidence-details.md#source-population)                                  |                               0 / 0 |                                       4 | Authored SDK customizations outside emitted HTTP service graphs; retain source-mode scope.                                                                 |
| [Bodyless marked errors](../../evidence-details.md#bodyless-errors-and-lro-metadata)                  |                               0 / 0 |                                       2 | Reference selector has no `schema.$ref` to inspect; TypeSpec still requires a standard body.                                                               |
| [Source LRO metadata versus emitted flag](../../evidence-details.md#bodyless-errors-and-lro-metadata) |                               0 / 0 |                                       4 | Recorded source metadata includes polling/helper forms not selected by saved `x-ms-long-running-operation: true`. Keep the comparison limitation explicit. |

**Raw-count reconciliation:** `4,178 - 1,020 = (4,169 - 991) + 9 - 19 - 4 - 2 - 4 = 3,158`.
Per-project Swagger-higher excess is **3,184**, TypeSpec-higher excess **26**, absolute difference
sum **3,210**; 477 projects have equal counts. See the [complete ledger](../../runs/issue-6446-20261221/project-accounting.csv).

## 4. Function-level coverage

| Behavior                                                | Result                         | analysis                                                                                                        |
| ------------------------------------------------------- | ------------------------------ | --------------------------------------------------------------------------------------------------------------- |
| Marked LRO default with nonstandard error payload       | Covered in observed contexts   | All 990 selected default contexts have current predicate evidence.                                              |
| Unmarked explicit 400 validation payload or 404 wrapper | Missing original scope         | Nine exact retained checks; keep current approved policy and leave any expansion to guideline owners.           |
| Standard marked error payload                           | Compliant                      | Real injected ARM async-template control passes.                                                                |
| Property-presence-valid custom LRO error                | Rejected by TypeSpec           | Discriminating LRO-only control verifies standard-model enforcement independently of structural default checks. |
| Bodyless marked 4xx/5xx                                 | Stricter TypeSpec policy       | Two latest-emitted examples lack a reference for the Swagger selector.                                          |
| SDK, version and source/emitted LRO selection           | Different populations/profiles | All 29 unmatched TypeSpec findings have individual cause receipts; no full parity claim.                        |

## NOTES

- **Inputs:** [Candidate/source closure](../../runs/issue-6446-20261221/candidate.json), [frozen run](../../runs/issue-6446-20261221/manifest.json); no Swagger validation was rerun.
- **Counting evidence:** [All investigated causes](../../runs/issue-6446-20261221/investigation-summary.json), [unmarked gaps](../../runs/issue-6446-20261221/unmarked-explicit-gaps.json), and [all TypeSpec-only LRO findings](../../runs/issue-6446-20261221/native-only-lro.json).
- **Validation:** [Checks and remaining publication/review gates](../../runs/issue-6446-20261221/validation.json). The shared TypeSpec warnings are counted only once in the group report.
