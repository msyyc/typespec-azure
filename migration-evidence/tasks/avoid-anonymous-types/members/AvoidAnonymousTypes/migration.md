# Migration report: `AvoidAnonymousTypes`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`AvoidAnonymousTypes`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/packages/rulesets/src/spectral/functions/avoid-anonymous-schema.ts).
- **TypeSpec rules:** [`no-unnamed-types`](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-core/src/rules/no-unnamed-types.ts).
- **Implementation PR:** [Azure/typespec-azure#5551](https://github.com/Azure/typespec-azure/pull/5551)

Member of the [anonymous group](../../migration.md). Request-parameter findings
belong to the other member and do not enter this denominator.

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings | Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | ---------: | -------------------------: | ---------------------------: |
|                             14 |                              46 |     35.71% |                         18 |                           23 |

## Why diagnostic counts differ

Five response groups have proven same-check correspondences. Nine named
dictionary-property groups lack the selected Core predicate. The remaining 41
TypeSpec groups check additional unnamed source-model/union policy and have no
captured original-rule counterpart in their projects.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                                                |
| -------------------------------- | ------: | -------: | ---------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |       5 |        5 | Same selected operation/response/schema and source-body requirement; all five actual schema witnesses are retained.                                        |
| Swagger False positives          |       0 |        - | All 14 original member groups are independently valid.                                                                                                     |
| TypeSpec False Positives         |       - |        0 | All 46 scoped source naming groups are independently valid under their own source policy.                                                                  |
| Functional issues                |       9 |        0 | Named dictionary properties are not rejected by the selected Core predicate; related ARM behavior remains unmeasured.                                      |
| TypeSpec Improvements            |       - |       41 | Additional valid source checks, not 41 matched emitted-schema defects.                                                                                     |
| Grouped cases (all observations) |      14 |       46 | 5 common + 9 original-only; 5 common + 41 TypeSpec-only.                                                                                                   |
| Raw diagnostics                  |      32 |       46 | Swagger: 23 response occurrences + 9 property occurrences; TypeSpec: 5 response checks + 41 default-family source checks, including captured suppressions. |

## One-sided cases

The member has **9 Swagger-only**, **41 TypeSpec-only** and **5 common** groups.

| Disposition                                                                              | Swagger-only | TypeSpec-only |
| ---------------------------------------------------------------------------------------- | -----------: | ------------: |
| **Swagger False positives**                                                              |            0 |             0 |
| **TypeSpec False Positives**                                                             |            0 |             0 |
| **Functional issues - Swagger**                                                          |            0 |             0 |
| **Functional issues - TypeSpec**                                                         |            9 |             0 |
| &nbsp;&nbsp;Named dictionary properties, including literal `additionalProperties` fields |            9 |             0 |
| **TypeSpec Improvements**                                                                |            0 |            41 |
| &nbsp;&nbsp;Additional source naming policy                                              |            0 |            40 |
| &nbsp;&nbsp;SDK-only CustomLocations source model                                        |            0 |             1 |
| **Needs investigation**                                                                  |            0 |             0 |
| **Outside comparison scope**                                                             |            0 |             0 |
| **Total (unique observed cases)**                                                        |        **9** |        **41** |

Additional source findings are not automatically missing Swagger checks or
un-emitted types. The comparison remains selected-Core and ARM-scoped.

## Function-level coverage

| Swagger behavior                                    | TypeSpec outcome and limit                                                                                                                                                                                                                                                                   |
| --------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Anonymous response dictionary/object                | **Covered for all five observed response groups.** Concrete generic source bodies, actual selected operations and same-version Swagger schemas are in [the completed response correspondence](../../numeric-correspondence.md#response-correspondences).                                     |
| Definition dictionary properties                    | **Missing from the selected Core predicate.** Nine required groups remain uncovered; related `arm-no-record` source/tests do not establish captured member coverage. Keep [Azure/typespec-azure#6441](https://github.com/Azure/typespec-azure/issues/6441) and the original source examples. |
| Inline source models/unions/enums/scalars           | **Additional source policy.** Forty-one independently valid default-family groups have no captured original-rule finding in their projects; they do not inflate member recall.                                                                                                               |
| Inline `allOf` and data-plane dictionary boundaries | **Not established by this ARM result.** Retain separate controls and audience limits; do not infer whole-policy equivalence.                                                                                                                                                                 |

## Notes

- **Count basis:** Member + project + original canonical schema target; TypeSpec check + semantic owner/callback context. Do not add the other member's five missing parameter groups.
- **TypeSpec impact and files:** 18 compiling projects have scoped observed configured or captured suppressed diagnostics; 23 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4342` is retained only as historical assessment provenance, not as an impacted-file count.
- **Percentage:** Proposed member Swagger baseline recall, `5 / (5 + 9) = 35.71%`.
- **Difference:** Same Coverage operands: `14 - 46 = -32`; different grouping domains outside the common subset make this bookkeeping, not an exact defect subtraction.
- **Raw difference:** `32 - 46 = -14 = 18 repeated response-input occurrences + 9 uncovered properties - 41 additional source checks`.
- **Population scope:** 490 successful source programs and metadata packets; selected Swagger versions. Only the five claimed correspondences have individually aligned operation/body/schema evidence; no general projection parity is asserted.
- **Revisions and run policy:** Same frozen source/core/specs, artifact closure, configured/suppressed capture and public recovery as the [main report](../../migration.md#notes). No new compilation or Swagger generation.
- **Validation:** Seven focused identity regressions and the retained canonical response controls; complete Swagger and TypeSpec linter inventories are available for independent review.
- **Evidence:** [Completed member/source-case partition](../../numeric-correspondence.json), [signed causes and source/schema witnesses](../../numeric-correspondence.md), [whole-population assessment](../../complete-assessment.md) and [historical source examples](../../policy-evidence.md). Known gaps remain separate from migration acceptance.
