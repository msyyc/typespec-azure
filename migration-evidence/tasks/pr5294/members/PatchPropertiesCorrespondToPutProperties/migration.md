# Migration report: `PatchPropertiesCorrespondToPutProperties`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/9e03f00be50eb31a81c14cd9a86315883698bde5/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`PatchPropertiesCorrespondToPutProperties`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/patch-properties-correspond-to-put-properties.md), staging-only.
- **TypeSpec rules:** [`no-unsafe-patch-body-properties`](https://github.com/Azure/typespec-azure/blob/e8d3f5585b94d6ae05f0c16f0a7a8b2d0f3a3ce8/packages/typespec-azure-resource-manager/src/rules/no-unsafe-patch-body-properties.ts), missing/layout/type/body subset.
- **Implementation PR:** [Azure/typespec-azure#5294](https://github.com/Azure/typespec-azure/pull/5294)

Separately scoped historical member of the [PATCH assessment](../../migration.md).

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |   Percentage | TypeSpec impacted projects | TypeSpec spec files |
| -----------------------------: | ------------------------------: | -----------: | -------------------------: | ------------------: |
|                          0-182 |                           0-236 | Not assessed |               Not assessed |                4251 |

## Why diagnostic counts differ

This is the **487-project historical staging** scope. Whole-schema equality,
missing/type/body checks and production overlap require exact property/route
normalization. The 1,429 full-owner warnings must not be counted as 1,429 staging
member detections.

| Comparison                       |      Swagger |     TypeSpec | Explanation                                                                                                                                                                |
| -------------------------------- | -----------: | -----------: | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 | Not assessed | Not assessed | Five structural/type occurrences and 148 production-overlap occurrences are known, not a complete unique valid correspondence graph.                                       |
| Swagger False positives          | Not assessed |            - | 1,132 raw equality-overcheck occurrences are documented; their unique grouped count is not recovered.                                                                      |
| TypeSpec False Positives         |            - | Not assessed | Full subset validity not adjudicated.                                                                                                                                      |
| Functional issues                | Not assessed |            0 | 29 raw format/bounds occurrences expose a deferred TypeSpec predicate; unique affected-group count unassessed, zero corresponding check occurrences captured.              |
| TypeSpec Improvements            |            - | Not assessed | Three added body-shape occurrences exist, but exact unique grouping/requirement scope is separate.                                                                         |
| Grouped cases (all observations) | Not assessed |          236 | Known source/message summary for selected families, not 236 independent defects or an operation-level normalization.                                                       |
| Raw diagnostics                  |         1314 |          370 | TypeSpec families: 361 missing + four incompatibleType + two missingBody + two nonObjectBody + one emptyBody. Required/default/immutable 1,059 owner occurrences excluded. |

Matching grouped totals do not imply individual diagnostics pair or general many-to-many coverage.

## One-sided cases

| Disposition                                                                                |     Swagger-only |    TypeSpec-only |
| ------------------------------------------------------------------------------------------ | ---------------: | ---------------: |
| **Swagger False positives**                                                                |     Not assessed |                0 |
| &nbsp;&nbsp;Descriptions, readOnly and benign partial-schema equality overchecks           |     Not assessed |                0 |
| **TypeSpec False Positives**                                                               |                0 |     Not assessed |
| **Functional issues - Swagger**                                                            |     Not assessed |     Not assessed |
| **Functional issues - TypeSpec**                                                           |     Not assessed |                0 |
| &nbsp;&nbsp;Format/bounds constraints remain deferred, not approved retirement             |     Not assessed |                0 |
| **TypeSpec Improvements**                                                                  |                0 |     Not assessed |
| **Needs investigation**                                                                    |     Not assessed |     Not assessed |
| &nbsp;&nbsp;Overlapping production findings and exact staging property/route normalization |     Not assessed |     Not assessed |
| **Outside comparison scope**                                                               |     Not assessed |     Not assessed |
| **Total (unique observed cases)**                                                          | **Not assessed** | **Not assessed** |

The raw Swagger partition is `1,132 + 148 + 29 + 5 = 1,314`: equality overchecks,
overlapping production membership, format/bounds constraints, structural/type
cases. These categories are **occurrences**, not grouped totals.

MachineLearningServices `identity.userAssignedIdentities` has four captured
TypeSpec occurrences at `models.tsp:5735` and one source/message key. ProviderHub
and Quota each have a missing-body occurrence. OffAzure/MachineLearningServices
have non-object bodies and NetApp an empty body. Distinct routes/checks must
remain separate even when one model position repeats. The [retained detailed
differences](https://github.com/msyyc/typespec-azure/blob/50e67cd1d5e4a85064822d4977e0257767aee3fc/migration-evidence/tasks/pr5294/runs/20261204-consolidated-4-rules/differences.md)
preserve these source targets and full-owner raw observations.

## Function-level coverage

| Swagger behavior                                       | TypeSpec outcome and limit                                                                                                                                                                  |
| ------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| PATCH/resource structural or map-value incompatibility | **Supported bounded predicate/controls.** TypeSpec distinguishes missing fields, incompatible types and ARM-associated body shapes; source/message summaries are not exact staging matches. |
| Whole leaf-schema equality                             | **Not copied.** Description/readOnly/partial-shape differences produce 1,132 documented raw false positives; no blanket equivalence follows from excluding them.                            |
| Format/bounds constraints                              | **Deferred genuine requirement.** Twenty-nine raw records remain; no complete constraint solver or approved policy retirement.                                                              |
| Nested object fields in Record values                  | **Bounded/deferred.** [Azure/typespec-azure#6445](https://github.com/Azure/typespec-azure/issues/6445) is closed not planned; keep the original semantic limit visible.                     |

## Notes

- **Count basis:** At most 182 valid Swagger groups from 182 non-overcheck occurrences; at most 236 source/check groups in selected TypeSpec families. Independent complete validity and exact pairing remain unassessed.
- **TypeSpec impact and files:** Selected-family impacted project union not retained in compact summary; full owner impacts 133. [4,251 unique historical snapshot `.tsp` inputs](../../report-recount.json) recovered from the hash-verified 487-project archive; include captured project client/back-compat inputs, exclude installed libraries/outside-snapshot imports. Not 4,338 production files, diagnostic files or exhaustive compiler-input closure.
- **Percentage:** Not assessed; 111/335 project overlap is not recall.
- **Difference:** Valid bound `0 - 236 .. 182 - 0 = -236 .. +182`.
- **Raw difference:** Selected-family `1314 - 370 = +944`. Old `1314 - 1429 = -115` subtracts 1,059 unrelated owner warnings; retained only as historical unfiltered bookkeeping.
- **Population scope:** Immutable supplement `arm-staging-spectral-20261103` (`e0a2c22b857b13fa8ccf318bff1c8a6beaf367e1a1210cbc71cf7161fd86d482`), baseline `swagger-arm-20261026-2cd3c5dd`, specs `2cd3c5dd6d00a5f53214fe594afd2aef3f44d3f9`, 487 successful programs. Latest production baseline has no staging supplement; absence is not an executed zero.
- **Revisions and run policy:** Consolidation source `7dbbd9555574809160add98fb8fb43bf0e6d1c58`, published PR head `e8d3f5585b94d6ae05f0c16f0a7a8b2d0f3a3ce8`, core `d27e499be722442be9a5b5332b11cb99324b924c`, source/target-only. Do not relabel as production source/closure execution.
- **Predicate scope:** [The same exact reserved-path and conditional lifecycle limits](../../predicate-scope.json) apply at this staging ref. `systemData` is not a dedicated `isImmutablePath` prohibition; any generic lifecycle conclusion needs an actual matched counterpart and enabled safety traversal.
- **Validation:** Historical canonical/control results retained; assessed source predicate checked against the production rule and recorded consolidation matrix. No staging run, solver, input recovery execution or new approval is added.
- **Evidence:** [Historical summary](https://github.com/msyyc/typespec-azure/blob/50e67cd1d5e4a85064822d4977e0257767aee3fc/migration-evidence/tasks/pr5294/runs/20261204-consolidated-4-rules/summary.json), [historic scoped examples](https://github.com/msyyc/typespec-azure/blob/50e67cd1d5e4a85064822d4977e0257767aee3fc/migration-evidence/tasks/pr5294/scoped-assessment.md), and [group limits/tracking](../../migration.md#notes).
