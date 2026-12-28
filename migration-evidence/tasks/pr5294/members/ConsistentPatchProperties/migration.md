# Migration report: `ConsistentPatchProperties`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/9e03f00be50eb31a81c14cd9a86315883698bde5/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`ConsistentPatchProperties`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/consistent-patch-properties.md).
- **TypeSpec rules:** [`no-unsafe-patch-body-properties`](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/no-unsafe-patch-body-properties.ts), `missing` family.
- **Implementation PR:** [Azure/typespec-azure#5294](https://github.com/Azure/typespec-azure/pull/5294)

Member of the [production PATCH assessment](../../migration.md).

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |   Percentage | TypeSpec impacted projects | TypeSpec spec files |
| -----------------------------: | ------------------------------: | -----------: | -------------------------: | ------------------: |
|                   Not assessed |                    Not assessed | Not assessed |               Not assessed |                4338 |

## Why diagnostic counts differ

Missing-parent and missing-leaf findings require exact route/property/check
correspondence, not subtraction of unrelated shared-rule warnings.

| Comparison                       |      Swagger |     TypeSpec | Explanation                                                                                                                             |
| -------------------------------- | -----------: | -----------: | --------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 | Not assessed | Not assessed | 27 shared affected projects do not prove same missing-property coverage.                                                                |
| Swagger False positives          | Not assessed |            - | Latest member validity inventory absent.                                                                                                |
| TypeSpec False Positives         |            - | Not assessed | Latest missing-family targets lack admissible producer/closure binding; potential local rows are not imported.                          |
| Functional issues                | Not assessed | Not assessed | Parent/leaf, unsupported shape and source-version decisions are separate.                                                               |
| TypeSpec Improvements            |            - | Not assessed | More leaf warnings do not by themselves mean extra valid coverage.                                                                      |
| Grouped cases (all observations) | Not assessed | Not assessed | Member grouping not retained in the current manifest.                                                                                   |
| Raw diagnostics                  |          154 | Not assessed | No admissibly bound TypeSpec missing-family count; do not use potential local rows or full owner 1,422 as this member's measured total. |

Matching grouped totals do not imply individual diagnostics pair or project-overlap recall.

## One-sided cases

| Disposition                                                                  |     Swagger-only |    TypeSpec-only |
| ---------------------------------------------------------------------------- | ---------------: | ---------------: |
| **Swagger False positives**                                                  |     Not assessed |                0 |
| **TypeSpec False Positives**                                                 |                0 |     Not assessed |
| **Functional issues - Swagger**                                              |     Not assessed |     Not assessed |
| **Functional issues - TypeSpec**                                             |     Not assessed |     Not assessed |
| **TypeSpec Improvements**                                                    |                0 |     Not assessed |
| **Needs investigation**                                                      |     Not assessed |     Not assessed |
| &nbsp;&nbsp;Parent/leaf correspondence and response/source comparison target |     Not assessed |     Not assessed |
| **Outside comparison scope**                                                 |     Not assessed |     Not assessed |
| **Total (unique observed cases)**                                            | **Not assessed** | **Not assessed** |

No Swagger-only project is recorded for this member, but overlapping projects can
still contain unmatched checks. Historical accounting records 52 unmatched
Swagger parent callbacks versus 175 TypeSpec descendant diagnostics, not 227
distinct defects. Preserve those exact-route examples without relabeling them
as current 490-project observations.

## Function-level coverage

| Swagger behavior                                             | TypeSpec outcome and limit                                                                                                                                            |
| ------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| PATCH field exists in resource/read result                   | **Supported, partial correspondence.** Uses associated resource or readable response, then same-route GET fallback.                                                   |
| Nested/encoded/inherited fields                              | **Canonical controls exist.** Missing descendants and inherited/encoded overrides are checked; fields at different tree depths are not normalized by name alone.      |
| Arrays, records, recursive references and unsupported unions | **Bounded.** Type compatibility and layout traversal do not replace a full JSON Schema solver. Keep deferred Record-object descendants and version decisions visible. |

## Notes

- **Count basis:** Current valid/grouped member totals unassessed; known 154 raw Swagger occurrences remain.
- **TypeSpec impact and files:** Member project union unassessed; combined owner 134. [4,338 production snapshot `.tsp` inputs](../../report-recount.json) across all 490 assessed programs, under the group's project-owned snapshot basis; not diagnostic files or exhaustive compiler inputs.
- **Percentage:** Not assessed; 27/27 project overlap is not recall.
- **Difference:** Not assessed without current valid/check grouping.
- **Raw difference:** Not assessed without current missing-family count.
- **Population scope:** 490-project production, not historical 487-project attribution.
- **Revisions and run policy:** Same frozen source/closure/specs and suppression capture as the group.
- **Validation:** Source/tests inspected, not rerun. The [named-cache audit](../../named-cache-audit.json) found potential individual `run-7-presupp` rows, but no immutable producer source/core/complete-payload binding for that output set. They were not imported; exact route/property correspondence remains incomplete.
- **Evidence:** [Group historical examples, latest receipt, tests and deferred decisions](../../migration.md#notes).
