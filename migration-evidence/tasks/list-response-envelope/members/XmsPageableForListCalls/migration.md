# Migration report: `XmsPageableForListCalls`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/9e03f00be50eb31a81c14cd9a86315883698bde5/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`XmsPageableForListCalls`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/xms-pageable-for-list-calls.md).
- **TypeSpec rules:** [`list-response-envelope`](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/list-response-envelope.ts), `missingList` and relevant `pagingMetadata` checks.
- **Implementation PR:** [Azure/typespec-azure#5379](https://github.com/Azure/typespec-azure/pull/5379)

Member of the [list envelope group](../../migration.md).

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |   Percentage | TypeSpec impacted projects | TypeSpec spec files |
| -----------------------------: | ------------------------------: | -----------: | -------------------------: | ------------------: |
|                            276 |                           0-283 | Not assessed |               Not assessed |                4338 |

## Why diagnostic counts differ

An absent wire `x-ms-pageable` and source decorator/metadata naming checks require
exact operation/check attribution, not a common rule ID.

| Comparison                       |      Swagger |     TypeSpec | Explanation                                                                                                                                 |
| -------------------------------- | -----------: | -----------: | ------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 | Not assessed | Not assessed | 76 shared affected projects do not prove every pageability check pairs.                                                                     |
| Swagger False positives          |            0 |            - | The sibling Pricings_List really lacks x-ms-pageable; file attribution does not make it invalid.                                            |
| TypeSpec False Positives         |            - |            0 | Zero confirmed subtotal; metadata validity still needs target witnesses.                                                                    |
| Functional issues                |            0 |            0 | No confirmed affected-group subtotal.                                                                                                       |
| TypeSpec Improvements            |            - |            0 | Source/client additions remain ungrouped; do not credit every higher count.                                                                 |
| Grouped cases (all observations) |          276 | Not assessed | Known member JSON-path keys; TypeSpec family grouping not recovered.                                                                        |
| Raw diagnostics                  |          461 | Not assessed | 280 missingList plus three pagingMetadata occurrences are known; the latter need check-specific inclusion for this original wire predicate. |

Matching grouped totals do not imply individual diagnostics pair or project-overlap recall.

## One-sided cases

| Disposition                                                                        |                     Swagger-only |    TypeSpec-only |
| ---------------------------------------------------------------------------------- | -------------------------------: | ---------------: |
| **Swagger False positives**                                                        |                                0 |                0 |
| **TypeSpec False Positives**                                                       |                                0 |                0 |
| **Functional issues - Swagger**                                                    |                                0 |                0 |
| **Functional issues - TypeSpec**                                                   |                                0 |                0 |
| **TypeSpec Improvements**                                                          |                                0 |                0 |
| **Needs investigation**                                                            |                     Not assessed |     Not assessed |
| &nbsp;&nbsp;Valid sibling Pricings_List needs comparison-applicability attribution | [1](../../sibling-validity.json) |                0 |
| &nbsp;&nbsp;Source metadata predicates and selected Swagger operation matching     |                     Not assessed |     Not assessed |
| **Outside comparison scope**                                                       |                                0 |                0 |
| **Total (unique observed cases)**                                                  |                 **Not assessed** | **Not assessed** |

BatchPricingsAPI references inventory-retained `pricings.json`; its selected
`Pricings_List` at `/{scopeId}/providers/Microsoft.Security/pricings` lacks
`x-ms-pageable`. Two raw reports form one genuine valid member key. Matching it
to the TypeSpec operation graph/external-reference comparison policy remains
pending, not a false-positive disposition. Search's client overrides at
`client.tsp:167,404,534,595` show why source-visible collection operations do not
automatically correspond to emitted service operations; their exact family
contributions remain separate from the shared owner total.

## Function-level coverage

| Swagger behavior                           | TypeSpec outcome and limit                                                                                                                                                                       |
| ------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Collection GET declares pageability        | **Related source check.** `missingList` rejects unmarked collection GETs, while actual `@list` operations drive paging checks. No literal wire-extension equivalence is implied.                 |
| Page items/next link metadata and names    | **Additional/check-specific scope.** Source checks require `@pageItems`/`@nextLink` and canonical naming; three observed metadata warnings must be attributed before member totals are complete. |
| Client, version, inheritance and templates | **Bounded.** Canonical tests cover these source forms; source-only diagnostics do not establish selected-version wire recall.                                                                    |

## Notes

- **Count basis:** [Retained operation recovery](../../report-recount.json) confirms 276 valid member groups with absent x-ms-pageable, including the genuine sibling group. Its comparison applicability is pending, not a validity exclusion. TypeSpec bounds `0-283` retain known families without asserting correspondence. [Sibling witness](../../sibling-validity.json).
- **TypeSpec impact and files:** Family-specific impacted project union not recoverable from aggregate; shared rule impact 82. [4,338 snapshot `.tsp` inputs](../../report-recount.json) across all 490 assessed programs, under the group's project-owned snapshot basis; not diagnostic files or exhaustive compiler inputs.
- **Percentage:** Not assessed; 76/77 project overlap is not recall.
- **Difference:** Bounds `276 - 283 .. 276 - 0 = -7 .. +276`; no exact grouped difference.
- **Raw difference:** Not assessed for the original predicate. Known family envelope is `461 - 283 = +178`, only if all three metadata occurrences are included; `461 - 280 = +181` for missingList alone. Neither subtracts the unrelated total 612.
- **Population scope:** Same 490 successful ARM projects and source/selected-version limits as the group.
- **Revisions and run policy:** Same frozen candidate/core/specs and suppression capture; zero suppressed occurrences.
- **Validation:** Source/tests and saved summaries inspected, no new execution. The [named-cache audit](../../named-cache-audit.json) found potential individual metadata warnings in `all9-presupp` but no immutable source/core/complete-payload binding. Their presence does not settle this member's original-check attribution; no rows imported.
- **Evidence:** [Group original reports, source, metadata counts and cases](../../migration.md#notes).
