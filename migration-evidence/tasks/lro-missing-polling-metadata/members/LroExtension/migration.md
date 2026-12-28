# Migration report: `LroExtension`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/9e03f00be50eb31a81c14cd9a86315883698bde5/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [LroExtension](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/packages/rulesets/src/spectral/az-common.ts#L102-L114).
- **TypeSpec rules:** [lro-missing-polling-metadata](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/lro-missing-polling-metadata.ts); inspected delegated [PUT](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/arm-put-response-codes.ts), [DELETE](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/arm-delete-response-codes.ts), [POST](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/arm-post-response-codes.ts) response-code owners.
- **Implementation PR:** [Azure/typespec-azure#5652](https://github.com/Azure/typespec-azure/pull/5652)

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |   Percentage | TypeSpec impacted projects | TypeSpec spec files |
| -----------------------------: | ------------------------------: | -----------: | -------------------------: | ------------------: |
|                             41 |                            1-14 | Not assessed |                          5 |               4,338 |

The numeric TypeSpec slice is the selected rule's recorded 14 direct findings, not a complete delegated union. Advisor's exact endpoint is confirmed; the remaining selected target events and delegated same-check attribution are incomplete.

## Why diagnostic counts differ

Groups retain project/path/method/202-marker checks. Exact correspondence is distinct from project hits.

| Comparison                       | Swagger |     TypeSpec | Explanation                                                                                                                                    |
| -------------------------------- | ------: | -----------: | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |       1 |            1 | Confirmed subtotal: Advisor `POST .../generateRecommendations`; 13 other claimed direct matches lack a retained per-event source/check ledger. |
| Swagger False positives          |       0 |            - | All 41 retained 202-without-truthy-marker checks were independently verified against saved documents.                                          |
| TypeSpec False Positives         |       - | Not assessed | Advisor valid; remaining selected target validity is not fully recovered.                                                                      |
| Functional issues                |       1 |            0 | Confirmed custom Components purge ownership gap; other 26 selected-only checks need actual delegated attribution.                              |
| TypeSpec Improvements            |       - |            0 | No independently established additional finding in this selected member slice.                                                                 |
| Grouped cases (all observations) |      41 |           14 | Complete original check keys; recorded selected-rule distinct direct-target subtotal, not a combined four-owner grouping.                      |
| Raw diagnostics                  |      41 |           14 | Selected-rule member slice: 13 PATCH 202 + one provider POST 202 claimed direct matches; zero captured suppressed.                             |

Matching grouped totals do not imply individual diagnostics pair, and shared keys do not establish operation-level, path-level, or API-version-level parity.

## One-sided cases

Recorded selected-rule disposition: **27 Swagger-only**, **0 TypeSpec-only**; 14 direct matches are claimed but only the Advisor subtotal has complete retained same-check evidence.

| Disposition                                                                                                                                   | Swagger-only | TypeSpec-only |
| --------------------------------------------------------------------------------------------------------------------------------------------- | -----------: | ------------: |
| **Swagger False positives**                                                                                                                   |            0 |             0 |
| **TypeSpec False Positives**                                                                                                                  |            0 |             0 |
| **Functional issues - Swagger**                                                                                                               |            0 |             0 |
| **Functional issues - TypeSpec**                                                                                                              |            1 |             0 |
| &nbsp;&nbsp;Custom Components purge has 202 but escapes current owners; [example](../../report-refresh-assessment.md#custom-components-purge) |            1 |             0 |
| **TypeSpec Improvements**                                                                                                                     |            0 |             0 |
| **Needs investigation**                                                                                                                       |           26 |             0 |
| &nbsp;&nbsp;PUT/DELETE/non-collection POST need actual delegated same-check attribution                                                       |           26 |             0 |
| **Outside comparison scope**                                                                                                                  |            0 |             0 |
| **Total (unique observed cases)**                                                                                                             |       **27** |         **0** |

The 27 checks are 7 PUT, 6 DELETE and 14 POST cases across 14 projects. The old 14/15 project and 211-warning delegated probe is not proof that these exact 27 operations/checks were detected. ApiManagement reconnect also carries a source suppression; absence without captured callback attribution is pending, not automatically a confirmed gap. For [Azure/typespec-azure#6395](https://github.com/Azure/typespec-azure/issues/6395), related with [Azure/typespec-azure#6444](https://github.com/Azure/typespec-azure/issues/6444).

_Comparison limits (non-additive):_ source metadata is not a literal emitted marker; delegated `getArmResources` traversal excludes custom/legacy routes. Data-plane and general many-to-many scope remain deferred.

## Function-level coverage

| Swagger behavior                                           | TypeSpec outcome and limit                                                                                                                                                                |
| ---------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| PATCH 202 and marked provider/collection POST 202          | **Selected source predicate implemented** — violating and compliant semantic-header controls exist; source/tests inspected, not rerun. Only exact retained cases receive matching credit. |
| Registered PUT/DELETE/POST 202 without headers             | **Delegated same-check coverage not established** — status/body policy is not the literal marker predicate; source traversal and observed project hits remain separate.                   |
| Custom purge/reconnect routes                              | **Partial/missing ownership** — Components is confirmed; reconnect suppression/traversal attribution remains pending.                                                                     |
| GET excluded, paths selection, template/service boundaries | **Explicit limits** — actual original selector and selected source guards retained.                                                                                                       |

## Notes

- **Count basis:** 41 independent valid original check keys; selected TypeSpec valid target groups bounded 1–14. Advisor is confirmed, others require actual target events. Delegated totals are not added.
- **TypeSpec impact and files:** five recorded selected-slice projects out of 490; 15 original-bearing projects. The 4,338 unique project-source snapshot `.tsp` paths cover all inputs, not installed/generated or exhaustive compiler closure.
- **Percentage:** not assessed; 14/41 direct-hit or 14/15 project ratios are not independently proved baseline recall.
- **Difference:** selected valid grouped bookkeeping difference bounded 41 − 14 through 41 − 1 = +27 to +40, not a combined-owner gap total.
- **Raw difference:** recorded selected member 41 − 14 = +27; group project directions are in [the main report](../../migration.md).
- **Population scope:** selected capture completed 490/490 ARM production projects, zero failures/exclusions/suppressed findings; no combined delegated capture receipt.
- **Revisions and run policy:** source `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, compiler 1.18.1, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`; no new run.
- **Validation:** saved selected-rule tests/reconciliation remain at documented scope. Named selected-rule caches lack completed driver/worker-option and full payload binding to the reported target-only profile, so unknown-profile events are not imported. Delegated callback/control/retention gates remain separately unestablished; project hits do not close them.
- **Evidence:** [owner matrix and verified examples](../../report-refresh-assessment.md), [source project table](../../evidence-details.md), [recount](../../report-refresh-counts.json), [main report](../../migration.md).
