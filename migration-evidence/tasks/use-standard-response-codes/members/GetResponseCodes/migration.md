# Migration report: `GetResponseCodes`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/9e03f00be50eb31a81c14cd9a86315883698bde5/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [GetResponseCodes](https://github.com/Azure/azure-openapi-validator/blob/55717c46eebaa1e25b403510c9f131f3aaa395e9/packages/rulesets/src/spectral/functions/get-response-codes.ts).
- **TypeSpec rules:** [use-standard-response-codes](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/use-standard-response-codes.ts).
- **Implementation PR:** [Azure/typespec-azure#5556](https://github.com/Azure/typespec-azure/pull/5556)

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |   Percentage | TypeSpec impacted projects | TypeSpec spec files |
| -----------------------------: | ------------------------------: | -----------: | -------------------------: | ------------------: |
|                             96 |                            0-96 | Not assessed |                         15 |               4,338 |

The Swagger valid keys are independently replayed from saved status sets. TypeSpec's recorded 96 GET-policy warnings provide an upper bound, not 96 independently recovered semantic targets. Source alignment and a nonempty aggregate alone do not establish an independently adjudicated corpus subtotal.

## Why diagnostic counts differ

Groups are project/GET-path/status-set checks. Exact target pairing is missing despite equal aggregate counts.

| Comparison                       |      Swagger |     TypeSpec | Explanation                                                                                       |
| -------------------------------- | -----------: | -----------: | ------------------------------------------------------------------------------------------------- |
| Equivalent cases                 | Not assessed | Not assessed | The retained 96/96 count and source alignment lack the per-event TypeSpec operation/check ledger. |
| Swagger False positives          |            0 |            - | All 96 saved GET status sets fail the actual original predicate.                                  |
| TypeSpec False Positives         |            - | Not assessed | Full target/context validity cannot be reconstructed from aggregate member counts alone.          |
| Functional issues                | Not assessed | Not assessed | Source predicates align, but admissible current events are needed to count affected cases.        |
| TypeSpec Improvements            |            - | Not assessed | Additional valid scoped groups need the missing admissible target attribution.                    |
| Grouped cases (all observations) |           96 | Not assessed | Original keys are complete; TypeSpec target grouping missing.                                     |
| Raw diagnostics                  |           96 |           96 | Recorded GET-policy subtotal only, not a same-check or per-event match certificate.               |

Matching grouped totals do not imply individual diagnostics pair, and shared keys do not establish operation-level, path-level, or API-version-level parity.

## One-sided cases

Exact case-level one-sided/shared sets are **not assessed**; equal totals cannot reconstruct them.

| Disposition                                                           |     Swagger-only |    TypeSpec-only |
| --------------------------------------------------------------------- | ---------------: | ---------------: |
| **Swagger False positives**                                           |                0 |                0 |
| **TypeSpec False Positives**                                          |                0 |     Not assessed |
| **Functional issues - Swagger**                                       |                0 |                0 |
| **Functional issues - TypeSpec**                                      |                0 |                0 |
| **TypeSpec Improvements**                                             |                0 |                0 |
| **Needs investigation**                                               |     Not assessed |     Not assessed |
| &nbsp;&nbsp;Exact GET operation/status-set warning events are missing |     Not assessed |     Not assessed |
| **Outside comparison scope**                                          |                0 |     Not assessed |
| **Total (unique observed cases)**                                     | **Not assessed** | **Not assessed** |

Seventy-one original wire operations also have NoErrorCodeResponses findings. Those are different original member checks, not seventy-one duplicated GET defects. The [AppService source/schema example](../../report-refresh-assessment.md#appservice-multi-code-sourceschema-example) retains status/code multiplicity; it does not invent TypeSpec event edges.

_Comparison limits (non-additive):_ source versus latest-emitted version, source-only operations and compound GET policy warnings. A default response is ignored by both actual predicates despite the old Swagger message mentioning it.

## Function-level coverage

| Swagger behavior                                    | TypeSpec outcome and limit                                                                                                                                                                                                                                                                                             |
| --------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| GET must include 200 and allow only 200/202/default | **Predicate aligned** — source GET policy requires 200, allows 202 and ignores default. [Actual tests](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/test/rules/use-standard-response-codes.test.ts); exact captured pairing pending. |
| Empty/no-200/extra status sets                      | **Source/control behavior retained** — distinct messages and set checks exist; recorded execution is not rerun.                                                                                                                                                                                                        |
| Multiple original checks at one operation           | **Not a deduplication rule** — member/check identity remains separate, even if one TypeSpec warning can witness several violated predicates.                                                                                                                                                                           |

## Notes

- **Count basis:** 96 independent original valid operation/status-set keys; TypeSpec distinct valid GET-policy groups bounded 0–96 until exact target events are recovered. No false-positive total or invented match is inferred.
- **TypeSpec impact and files:** 15 recorded GET-policy diagnostic-bearing projects out of 490. The 4,338 unique project-source snapshot `.tsp` paths cover all inputs, not installed/generated or exhaustive compiler closure.
- **Percentage:** not assessed; 96/96 aggregate equality cannot establish exact same-check recall.
- **Difference:** valid grouped difference bounded 96 − 96 through 96 − 0 = 0 to +96.
- **Raw difference:** 96 − 96 = 0 recorded member subtotal; exact target/project pairing not proved by this equation.
- **Population scope:** shared 490/490 ARM production capture, zero failures/exclusions/suppressed findings.
- **Revisions and run policy:** source `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, compiler 1.18.1, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`; no corpus/control rerun.
- **Validation:** source/tests inspected, saved suppression gates retained. Named caches contain candidate events, but their configured/running preparation records do not bind the reported completed target-only profile and full source/package identity. Unknown-profile events are not imported; completed driver/worker-option and payload binding are required.
- **Evidence:** [main report](../../migration.md), [independent baseline/check audit](../../report-refresh-assessment.md), [recount](../../report-refresh-counts.json). Migration acceptance remains with reviewers.
