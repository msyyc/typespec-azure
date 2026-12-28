# Migration report: `AvoidAnonymousTypes`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/9e03f00be50eb31a81c14cd9a86315883698bde5/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`AvoidAnonymousTypes`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/packages/rulesets/src/spectral/functions/avoid-anonymous-schema.ts).
- **TypeSpec rules:** [`no-unnamed-types`](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-core/src/rules/no-unnamed-types.ts).
- **Implementation PR:** [Azure/typespec-azure#5551](https://github.com/Azure/typespec-azure/pull/5551)

Member of the [anonymous group](../../migration.md).

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |   Percentage | TypeSpec impacted projects | TypeSpec spec files |
| -----------------------------: | ------------------------------: | -----------: | -------------------------: | ------------------: |
|                             14 |                            6-46 | Not assessed |                         18 |                4338 |

## Why diagnostic counts differ

Groups retain the selected response/property predicate. Source anonymous models,
unions and concrete generic response checks are not interchangeable emitted keys.

| Comparison                       |      Swagger |     TypeSpec | Explanation                                                                                                                                      |
| -------------------------------- | -----------: | -----------: | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| Equivalent cases                 | Not assessed | Not assessed | Five historical response-context matches are retained separately; latest batch lacks a complete source/selected-version pairing ledger.          |
| Swagger False positives          |            0 |            - | Source dictionary naming does not invalidate the original inline-schema predicate.                                                               |
| TypeSpec False Positives         |            - |            0 | Zero confirmed subtotal; 40 suppressed occurrences need complete check/group adjudication.                                                       |
| Functional issues                |            9 |            0 | Nine named dictionary-property contexts lack the selected Core check; related ARM suppressions do not prove exact observed owner correspondence. |
| TypeSpec Improvements            |            - |            1 | Confirmed CustomLocations SDK-only anonymous response; suppressed source additions remain ungrouped.                                             |
| Grouped cases (all observations) |           14 | Not assessed | Five response plus nine property keys; TypeSpec grouped cardinality is bounded by 46 occurrences.                                                |
| Raw diagnostics                  |           32 |           46 | Network's 20 raw reports represent two documented response schemas; Core is six configured plus 40 suppressed.                                   |

Matching grouped totals do not imply individual diagnostics pair or establish a many-to-many dictionary assessment.

## One-sided cases

| Disposition                                                              |                                    Swagger-only |                           TypeSpec-only |
| ------------------------------------------------------------------------ | ----------------------------------------------: | --------------------------------------: |
| **Swagger False positives**                                              |                                               0 |                                       0 |
| **TypeSpec False Positives**                                             |                                               0 |                                       0 |
| **Functional issues - Swagger**                                          |                                               0 |                                       0 |
| **Functional issues - TypeSpec**                                         |                                               9 |                                       0 |
| &nbsp;&nbsp;Dictionary properties are named Record source types          | [9](../../migration.md#function-level-coverage) |                                       0 |
| **TypeSpec Improvements**                                                |                                               0 |                                       1 |
| &nbsp;&nbsp;SDK-only implicit anonymous HTTP response                    |                                               0 | [1](../../migration.md#one-sided-cases) |
| **Needs investigation**                                                  |                                    Not assessed |                            Not assessed |
| &nbsp;&nbsp;Latest response matches and suppressed target/check grouping |                                    Not assessed |                            Not assessed |
| **Outside comparison scope**                                             |                                               0 |                                       0 |
| **Total (unique observed cases)**                                        |                                **Not assessed** |                        **Not assessed** |

The DeveloperHub dictionary response and CustomLocations implicit SDK response
in the group illustrate different causes. Network retains two original response
schemas across nine inputs and extra emissions; source ownership does not
explain every internal repeated emission. All raw reports remain unchanged.

## Function-level coverage

| Swagger behavior                                             | TypeSpec outcome and limit                                                                                                                                                                                              |
| ------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Anonymous response dictionary/object                         | **Source naming controls cover supported forms.** Concrete declarations and nonempty friendly names pass; unnamed project generic instances warn; trusted-package exceptions require actual compiler location metadata. |
| Definition `additionalProperties` and inline `allOf` objects | **Partial.** Core does not reject named dictionary properties; ARM Record checks are related only. Emitted inline composition branches need their own supported controls, not inferred naming equivalence.              |
| Anonymous source unions/models/enums/scalars                 | **Additional source scope.** Nullable and return-envelope unions, HTTP metadata and template instances have distinct exemptions. Forty suppressed occurrences are known raw evidence, not 40 unique verified defects.   |

## Notes

- **Count basis:** Fourteen valid Swagger member/schema keys; six confirmed TypeSpec source targets and an upper bound of 46 groups.
- **TypeSpec impact and files:** 18 suppression-inclusive impacted projects; [4,338 snapshot `.tsp` inputs](../../report-recount.json) across the 490-project population, under the group's project-owned snapshot basis; not diagnostic files or exhaustive compiler inputs.
- **Percentage:** Not assessed; historical five response matches do not validate the whole latest group or data-plane scope.
- **Difference:** `14 - [6,46] = [-32,+8]` across the declared key domains.
- **Raw difference:** `32 - 46 = -14`; retain `20 -> 2` Network repetition and all suppressed source findings without inventing delegated counts.
- **Population scope:** Same 490-project batch as the group; the 487-project response-only assessment and later public CI remain distinct.
- **Revisions and run policy:** Same frozen source/core/specs and exhaustive batch suppression capture as the group.
- **Validation:** Source/tests inspected; historical executed controls and failed External Integration retained, not relabeled or rerun.
- **Evidence:** [Group policy/receipts](../../migration.md#notes), existing [Azure/typespec-azure#6441](https://github.com/Azure/typespec-azure/issues/6441), and draft [Azure/azure-rest-api-specs#48088](https://github.com/Azure/azure-rest-api-specs/pull/48088). No rollout acceptance or broadened many-to-many totals.
