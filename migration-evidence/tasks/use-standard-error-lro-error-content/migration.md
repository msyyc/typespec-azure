# Migration report: `LroErrorContent`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [LroErrorContent](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/packages/rulesets/src/spectral/az-arm.ts).
- **TypeSpec rules:** [use-standard-error](https://github.com/Azure/typespec-azure/blob/c162e34ba4f2f9550a4c0c9dbd213bd96194b264/packages/typespec-azure-resource-manager/src/rules/use-standard-error.ts).
- **Implementation PR:** [Azure/typespec-azure#6478](https://github.com/Azure/typespec-azure/pull/6478)

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |                                       Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | -----------------------------------------------: | -------------------------: | ---------------------------: |
|                            999 |                           1,020 | 99.1% (proposed Swagger baseline context recall) |                         59 |                          323 |

This report reuses and **re-scopes the already captured repaired-source LRO member**, not the older all-operation `5,119` total. Source/response predicate facts support independent validity; exact context matching is a separate step. The shared `5,161` owner warnings are never attributed wholesale to LRO checks.

## Why diagnostic counts differ

Swagger groups are project/path/method/error-status contexts. TypeSpec groups are distinct LRO-profile operation/owner warning targets. The shared overlap unit is the corresponding valid response context; 990 such contexts reach 991 authored warnings. Two literal path-parameter renames are source-backed, not fuzzy.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                                                                                                                                                                                                                                                                                  |
| -------------------------------- | ------: | -------: | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |     990 |      990 | Actual marked nonstandard payloads match the same captured LRO error-reference contexts. One context has two authored warnings; raw warning endpoints remain 991. [Frozen correspondence](https://github.com/msyyc/typespec-azure/blob/abf74590dc1c136a847994c0874c1c169310f7a9/migration-evidence/tasks/default-error-response-schema/runs/issue-6446-20261221/investigation-summary.json). |
| Swagger False positives          |       0 |        - | Saved LRO flags/reference checks support 999 valid original contexts; repeated input occurrences are not false positives.                                                                                                                                                                                                                                                                    |
| TypeSpec False Positives         |       - |        0 | All 1,020 scoped warnings have marked nonstandard/bodyless payload facts under the TypeSpec source policy. Broader source scope does not invalidate them.                                                                                                                                                                                                                                    |
| Functional issues                |       9 |        0 | Nine unmarked explicit 400/404 variants bypass TypeSpec's marked-error predicate. This is a TypeSpec scope gap, not nine Swagger bugs.                                                                                                                                                                                                                                                       |
| TypeSpec Improvements            |       - |        2 | Two marked bodyless errors violate the TypeSpec standard-body requirement; Swagger's reference-only selector skips them.                                                                                                                                                                                                                                                                     |
| Grouped cases (all observations) |     999 |     1020 | Swagger 990 matched + 9 unmatched contexts; TypeSpec 991 corresponding warning targets + 29 unmatched targets. Engine group domains differ.                                                                                                                                                                                                                                                  |
| Raw diagnostics                  |    4178 |     1020 | 4,169 repeated-input observations correspond to 990 matched contexts/991 warnings; nine explicit checks are unmatched. Scoped TypeSpec is 1,020 configured + 0 suppressed.                                                                                                                                                                                                                   |

Matching grouped totals do not imply individual diagnostics pair, and shared keys do not establish operation-level, path-level, or API-version-level parity beyond the evidenced contexts.

## One-sided cases

The saved member has **9 Swagger-only context groups** and **29 TypeSpec-only warning-target groups**.

| Disposition                                                                                                                                     | Swagger-only | TypeSpec-only |
| ----------------------------------------------------------------------------------------------------------------------------------------------- | -----------: | ------------: |
| **Swagger False positives**                                                                                                                     |            0 |             0 |
| **TypeSpec False Positives**                                                                                                                    |            0 |             0 |
| **Functional issues - Swagger**                                                                                                                 |            0 |             0 |
| **Functional issues - TypeSpec**                                                                                                                |            9 |             0 |
| &nbsp;&nbsp;Unmarked validation-result 400/404 wrappers bypass `@error`; [exact cases](report-refresh-assessment.md#unmarked-explicit-payloads) |            9 |             0 |
| **TypeSpec Improvements**                                                                                                                       |            0 |             2 |
| &nbsp;&nbsp;Marked bodyless errors have no reference for Swagger to select; [examples](report-refresh-assessment.md#bodyless-errors)            |            0 |             2 |
| **Needs investigation**                                                                                                                         |            0 |             0 |
| **Outside comparison scope**                                                                                                                    |            0 |            27 |
| &nbsp;&nbsp;Source declarations absent from the selected API version                                                                            |            0 |            19 |
| &nbsp;&nbsp;SDK-only declarations                                                                                                               |            0 |             4 |
| &nbsp;&nbsp;Source LRO metadata without a true emitted LRO flag                                                                                 |            0 |             4 |
| **Total (unique observed cases)**                                                                                                               |        **9** |        **29** |

The eight validation-result 400 contexts and one IoTHub 404 wrapper are a genuine missing original branch. `ValidationBadRequestResponse<TBody>` has `@bodyRoot`, not `@error`; deploymentStacks alone supplies three 400 observations and no selected TypeSpec warning. Do not credit another default warning or silently add an error marker, which can change SDK exception behavior. Guideline owners must decide future expansion/retirement.

The older report's inherited-library gap is no longer the current result: the frozen repaired capture observes **42 added / 0 removed** all-operation warnings, with five structural repairs and 37 existing-policy identity warnings. It is not 42 new LRO warnings. For [Azure/typespec-azure#6446](https://github.com/Azure/typespec-azure/issues/6446).

_Comparison limits (non-additive):_ HEAD/unmarked responses, any-version TypeSpec model identity versus v2+ Swagger references, source versus latest-emitted scope and exact fallback-input attribution remain visible. Four source-metadata-only warnings include BotService/Web result GETs and Network service-gateway helpers; they are not new emitted matches.

## Function-level coverage

| Swagger behavior                                                       | TypeSpec outcome and limit                                                                                                                                                                                                                                                                                                              |
| ---------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| LRO default/4xx/5xx reference must name common-types v2+ ErrorResponse | **Partial** — 990/999 observed contexts correspond. TypeSpec checks marked model identity, not the independent v2+ reference regex. `arm-common-types-version` is not an executed member owner in this capture.                                                                                                                         |
| Marked default/explicit nonstandard LRO payload                        | **Covered in observed matching contexts** — source checks each marked variant separately; inherited project interfaces now retain warnings. [Assessed source](https://github.com/Azure/typespec-azure/blob/c162e34ba4f2f9550a4c0c9dbd213bd96194b264/packages/typespec-azure-resource-manager/src/rules/use-standard-error.ts#L32-L112). |
| Unmarked explicit 400/404 payload                                      | **Missing original scope** — nine captured contexts; no blanket retirement or accepted-boundary claim.                                                                                                                                                                                                                                  |
| Standard marked payload, aliases and nullable bodies                   | **Compliant in recorded controls** — [tests](https://github.com/Azure/typespec-azure/blob/c162e34ba4f2f9550a4c0c9dbd213bd96194b264/packages/typespec-azure-resource-manager/test/rules/use-standard-error.test.ts), recorded injected LRO-only/default-only/both/neither controls. None is rerun here.                                  |
| Marked bodyless payload; source-only/removed declarations              | **Stronger requirement/different population** — preserve the two valid body requirements and 27 source-profile differences separately.                                                                                                                                                                                                  |

## Notes

- **Count basis:** 999 valid original response contexts and 1,020 independently valid LRO-profile operation/owner warning targets. Missing correspondence would not erase validity; actual captured predicate and context facts support both independently here.
- **TypeSpec impact and files:** 59 compiling projects have scoped observed configured or captured suppressed diagnostics; 323 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4,338` is retained only as historical assessment provenance, not as an impacted-file count.
- **Percentage:** proposed Swagger baseline context recall = 990 / (990 + 9) × 100 = 99.1%, only for captured LRO-reference contexts. It does not prove full predicates, v2+ enforcement or migration acceptance.
- **Difference:** 999 − 1,020 = −21 valid grouped keys across different engine domains; not an independent-defect gap.
- **Raw difference:** 4,178 − 1,020 = (4,169 − 991) + 9 − 19 − 4 − 2 − 4 = +3,158. Swagger-higher excess 3,184, TypeSpec-higher 26, absolute difference 3,210; 477 projects have equal counts. [Recount and shared source receipt](report-refresh-counts.json).
- **Population scope:** repaired capture completed 490/490 frozen ARM projects with no failures/exclusions; production only. Do not sum this report's warnings with the sibling group or relabel the older `run-1` as repaired.
- **Revisions and run policy:** reused source `c162e34ba4f2f9550a4c0c9dbd213bd96194b264`, tree `777b0fec3ee3bce20042c0ef76b9baf55110bf38`, core `0c32d530fe090044ad1361ab6bc032e042c2b27a`, compiler 1.19.0, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`. [Frozen sibling candidate](https://github.com/msyyc/typespec-azure/blob/abf74590dc1c136a847994c0874c1c169310f7a9/migration-evidence/tasks/default-error-response-schema/runs/issue-6446-20261221/candidate.json). The Swagger baseline and producer remain unchanged; no new corpus was run.
- **Validation:** [shared recorded checks/reviews/CI](https://github.com/msyyc/typespec-azure/blob/abf74590dc1c136a847994c0874c1c169310f7a9/migration-evidence/tasks/default-error-response-schema/runs/issue-6446-20261221/validation.json) apply only at their documented scope. Rule remains disabled in the resource-manager preset; forced activation and exhaustive suppression capture are distinct. Private consumers remain unassessed.
- **Evidence:** [current re-scoped assessment/examples](report-refresh-assessment.md), [recount](report-refresh-counts.json), [original older report](https://github.com/msyyc/typespec-azure/blob/a4150fa7e64ef71ff606cea1f0dc9dd96ed577ac/migration-evidence/tasks/use-standard-error-lro-error-content/migration.md). Existing `evidence-details.md`/`runs/run-1` are historical, not current-source proof.
