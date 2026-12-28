# Migration report: `UnSupportedPatchProperties`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/9e03f00be50eb31a81c14cd9a86315883698bde5/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`UnSupportedPatchProperties`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/un-supported-patch-properties.md).
- **TypeSpec rules:** [`no-unsafe-patch-body-properties`](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/no-unsafe-patch-body-properties.ts), original-policy `immutable` subset.
- **Implementation PR:** [Azure/typespec-azure#5294](https://github.com/Azure/typespec-azure/pull/5294)

Member of the [production PATCH assessment](../../migration.md).

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |   Percentage | TypeSpec impacted projects | TypeSpec spec files |
| -----------------------------: | ------------------------------: | -----------: | -------------------------: | ------------------: |
|       60 confirmed; 46 pending |                    Not assessed | Not assessed |               Not assessed |                4338 |

## Why diagnostic counts differ

Reserved-root immutability differs from generic lifecycle immutability; effective
payload filtering must be adjudicated separately from raw occurrence counts.

| Comparison                       |      Swagger |     TypeSpec | Explanation                                                                                                                                                                |
| -------------------------------- | -----------: | -----------: | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 | Not assessed | Not assessed | 39/44 project overlap does not prove property/check matching.                                                                                                              |
| Swagger False positives          |            0 |            - | Zero confirmed subtotal. Sixty groups have writable-field witnesses; 46 have readOnly/non-Update annotations adjacent to references, whose interpretation remains pending. |
| TypeSpec False Positives         |            - | Not assessed | Current family targets lack admissible producer/closure binding; potential local rows are not imported.                                                                    |
| Functional issues                | Not assessed | Not assessed | Pending input-policy decisions are not confirmed defects.                                                                                                                  |
| TypeSpec Improvements            |            - | Not assessed | Generic immutability extension not independently grouped in current data.                                                                                                  |
| Grouped cases (all observations) |          106 | Not assessed | Exact project/route/immutable-field groups recovered from retained schemas.                                                                                                |
| Raw diagnostics                  |          106 | Not assessed | No admissibly bound TypeSpec original reserved-field slice. Potential local rows and full owner 1,422 are not measured member totals.                                      |

Matching grouped totals do not imply individual diagnostics pair or project-overlap recall.

## One-sided cases

| Disposition                                                                 |     Swagger-only |    TypeSpec-only |
| --------------------------------------------------------------------------- | ---------------: | ---------------: |
| **Swagger False positives**                                                 |                0 |                0 |
| **TypeSpec False Positives**                                                |                0 |     Not assessed |
| **Functional issues - Swagger**                                             |     Not assessed |     Not assessed |
| **Functional issues - TypeSpec**                                            |     Not assessed |     Not assessed |
| **TypeSpec Improvements**                                                   |                0 |     Not assessed |
| **Needs investigation**                                                     |     Not assessed |     Not assessed |
| &nbsp;&nbsp;Read/Create-only field exclusion and lifecycle policy ownership |     Not assessed |     Not assessed |
| **Outside comparison scope**                                                |     Not assessed |     Not assessed |
| **Total (unique observed cases)**                                           | **Not assessed** | **Not assessed** |

Five Swagger-only projects retain eight raw observations: DynatraceObservability,
Elastic, Help and ServiceGroups (one each), SecurityConnectorsDevOpsAPI (four).
The named `provisioningState`/`location` source fields are outside effective PATCH
input under Read/Create visibility. This explains absence, but does not approve
removing the original check or establish eight unique valid group findings.

Across the complete member, 46 keys have exemption annotations beside `$ref`.
An annotation-preserving read makes the original predicate false; treating
reference siblings differently can change that result. Keep their independent
validity pending until the ARM/Swagger owner confirms the applicable reference
and resolution contract. Do not call all 106 observed groups valid.

## Function-level coverage

| Swagger behavior                                              | TypeSpec outcome and limit                                                                                                                                                                                                                                                                                                |
| ------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Original id/name/type/location and writable provisioningState | **Supported scoped predicate.** `isImmutablePath` has exactly these four root names plus `properties.provisioningState`, in both production/staging refs. It has no dedicated systemData condition. Other rules' reserved-property policies must not be credited here.                                                    |
| Generic non-Update resource properties                        | **Conditional source policy.** Requires enabled safety traversal and a matched resource counterpart whose lifecycle visibility excludes Update. This can concern any property name, but no counterpart means no such lifecycle check. Historical 76 observations remain separate from current reserved-field attribution. |
| Read/Create-only absent effective input                       | **Unresolved contract boundary.** Filter runs before safety checks; require an ARM/API-owner decision rather than implicit retirement.                                                                                                                                                                                    |

## Notes

- **Count basis:** [Retained-schema recovery](../../report-recount.json) confirms 60 distinct writable original reserved-field groups. Another 46 have reference-sibling exemption annotations requiring interpretation; valid total is 60 confirmed with 46 pending. Eight project-only raw observations remain a subset, not the total. TypeSpec current member groups remain unassessed.
- **TypeSpec impact and files:** Member project union unassessed; combined 134. [4,338 production snapshot `.tsp` inputs](../../report-recount.json) across all 490 assessed programs, under the group's project-owned snapshot basis; not diagnostic files or exhaustive compiler inputs.
- **Percentage:** Not assessed; 39/44 project overlap is not recall.
- **Difference:** Not assessed without current independently valid member groups.
- **Raw difference:** Not assessed without current reserved-policy immutable slice.
- **Population scope:** 490-project production; older 487-project counts separate.
- **Revisions and run policy:** Same frozen candidate/closure/specs and suppression policy as the group.
- **Predicate scope:** [Exact production and staging source](../../predicate-scope.json) distinguishes dedicated paths from counterpart-dependent lifecycle enforcement; no measured standalone systemData prohibition.
- **Validation:** Source/tests inspected, no rerun. The [named-cache audit](../../named-cache-audit.json) found potential `run-7-presupp` rows, but no immutable source/core/complete-loaded-payload binding; no rows imported. Reference-annotation policy and current attribution remain pending.
- **Evidence:** [Group exact source, historical policy ledger, latest receipt and existing tracking](../../migration.md#notes).
