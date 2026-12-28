# Migration report: `ValidQueryParametersForPointOperations`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/9e03f00be50eb31a81c14cd9a86315883698bde5/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [ValidQueryParametersForPointOperations](https://github.com/Azure/azure-openapi-validator/blob/55717c46eebaa1e25b403510c9f131f3aaa395e9/docs/valid-query-parameters-for-point-operations.md).
- **TypeSpec rules:** [no-query-in-point-op](https://github.com/Azure/typespec-azure/blob/c06bde4f3d7dbd6e3a4f913283c257b9f728cab3/packages/typespec-azure-resource-manager/src/rules/no-query-in-point-op.ts).
- **Implementation PR:** [Azure/typespec-azure#6482](https://github.com/Azure/typespec-azure/pull/6482)

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |   Percentage | TypeSpec impacted projects | TypeSpec spec files |
| -----------------------------: | ------------------------------: | -----------: | -------------------------: | ------------------: |
|                   Not assessed |                         298-395 | Not assessed |                         67 |               4,338 |

Swagger's staging-only member was **not evaluated** by the production baseline. Its absent findings are not measured zero. TypeSpec has 395 recorded all-verb warnings; 298 distinct endpoint/query metadata witnesses survive in the 42-project correspondence subset, while 97 remaining occurrences lack that complete target ledger.

## Why diagnostic counts differ

Groups are concrete operation/path/verb/query contexts. No staging common overlap exists in the supplied evidence.

| Comparison                       |      Swagger |     TypeSpec | Explanation                                                                                                            |
| -------------------------------- | -----------: | -----------: | ---------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 | Not assessed | Not assessed | No matching sealed staging supplement; production GET matches do not substitute for execution of this member.          |
| Swagger False positives          | Not assessed |            - | Staging observations were not evaluated.                                                                               |
| TypeSpec False Positives         |            - |            0 | Confirmed subtotal among the 298 metadata-backed contexts; remaining 97 raw occurrences are not fully adjudicated.     |
| Functional issues                | Not assessed | Not assessed | Missing staging comparison is not a confirmed production predicate defect.                                             |
| TypeSpec Improvements            |            - | Not assessed | Independent valid source warnings are known; extra staging coverage cannot be determined without staging observations. |
| Grouped cases (all observations) | Not assessed |          298 | Known endpoint/query metadata subtotal, not the complete 395-occurrence group total.                                   |
| Raw diagnostics                  | Not assessed |          395 | Full selected rule: GET 218, DELETE 138, PUT 30, PATCH 9; 395 configured + 0 suppressed.                               |

Matching grouped totals do not imply individual diagnostics pair, and shared keys do not establish operation-level, path-level, or API-version-level parity.

## One-sided cases

Both staging one-sided sets and shared overlap are **not assessed**; no numerical zero is manufactured.

| Disposition                                                                           |     Swagger-only |    TypeSpec-only |
| ------------------------------------------------------------------------------------- | ---------------: | ---------------: |
| **Swagger False positives**                                                           |     Not assessed |     Not assessed |
| **TypeSpec False Positives**                                                          |     Not assessed |     Not assessed |
| **Functional issues - Swagger**                                                       |     Not assessed |     Not assessed |
| **Functional issues - TypeSpec**                                                      |     Not assessed |     Not assessed |
| **TypeSpec Improvements**                                                             |     Not assessed |     Not assessed |
| **Needs investigation**                                                               |     Not assessed |     Not assessed |
| &nbsp;&nbsp;Staging observations and complete all-verb source attribution are missing |     Not assessed |     Not assessed |
| **Outside comparison scope**                                                          |     Not assessed |     Not assessed |
| **Total (unique observed cases)**                                                     | **Not assessed** | **Not assessed** |

The recorded repair keeps concrete inherited endpoints and removes unexposed template-source occurrences (877 → 395); the production GET source/Swagger example remains linked in [the main evidence](../../evidence-details.md#template-source-repair-example). For [Azure/typespec-azure#6467](https://github.com/Azure/typespec-azure/issues/6467), related with [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438).

_Comparison limits (non-additive):_ 218 GET findings overlap the production member and must not be added to it. TypeSpec's case-insensitive `api-version` exception differs from Swagger's case-sensitive predicate. A staging supplement needs separate authorization and immutable identity; none was run here.

## Function-level coverage

| Swagger behavior                              | TypeSpec outcome and limit                                                                                                                                          |
| --------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Point GET/PUT/PATCH/DELETE query restrictions | **Source behavior and recorded controls verified** — 395 observations retained, with 298 exact source/HTTP target witnesses; staging quantitative coverage missing. |
| Per-parameter and per-endpoint multiplicity   | **Repaired source-template boundary** — exposed generic-interface endpoints and shared-property endpoints remain distinct.                                          |
| `api-version` case comparison                 | **Different policy** — case-insensitive TypeSpec, case-sensitive Swagger; no original policy retirement approved.                                                   |
| Staging-member counts/recall                  | **Not assessed** — production absence is not compliance or equivalence.                                                                                             |

## Notes

- **Count basis:** TypeSpec valid source groups bounded 298–395. The 298 distinct metadata-backed endpoint/query contexts are independent valid source witnesses; 97 additional raw occurrences cap unconfirmed additional groups. No complete staging denominator exists.
- **TypeSpec impact and files:** 67 full-rule diagnostic-bearing compiling projects out of 490, not the 42 production GET projects. The metadata subset covers 42 projects. The 4,338 unique project-source snapshot `.tsp` paths cover all 490 inputs, not installed/generated or exhaustive compiler closure.
- **Percentage:** not assessed; exact missing input is a matching immutable staging diagnostic supplement.
- **Difference:** staging valid grouped difference not assessed; unknown Swagger totals cannot be subtracted from TypeSpec bounds.
- **Raw difference:** not assessed; production non-evaluation is not `0 − 395`.
- **Population scope:** recorded TypeSpec before/fixed captures completed 490/490 ARM projects; production baseline did not execute this staging member.
- **Revisions and run policy:** source `c06bde4f3d7dbd6e3a4f913283c257b9f728cab3`, core `0c32d530fe090044ad1361ab6bc032e042c2b27a`, compiler 1.19.0, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`; no new staging/corpus/control run.
- **Validation:** saved package/ruleset/docs/before/fixed/review/recovery gates apply at documented scope; [reviews](../../receipts/review-checkpoints.json), [recovery](../../receipts/fresh-recovery.json). Private consumers unassessed.
- **Evidence:** [full fixed observations](../../runs/cycle-0-fixed/coverage.json), [retained metadata subset](../../analysis/operation-correspondence/summary.json), [recount](../../report-refresh-counts.json), [production member](../ParametersInPointGet/migration.md).
