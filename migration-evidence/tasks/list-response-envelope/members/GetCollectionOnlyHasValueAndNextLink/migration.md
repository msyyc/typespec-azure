# Migration report: `GetCollectionOnlyHasValueAndNextLink`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/9e03f00be50eb31a81c14cd9a86315883698bde5/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`GetCollectionOnlyHasValueAndNextLink`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/get-collection-only-has-value-and-next-link.md).
- **TypeSpec rules:** [`list-response-envelope`](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/list-response-envelope.ts), `invalidEnvelope` family.
- **Implementation PR:** [Azure/typespec-azure#5358](https://github.com/Azure/typespec-azure/pull/5358)

Member of the [list envelope group](../../migration.md).

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |   Percentage | TypeSpec impacted projects | TypeSpec spec files |
| -----------------------------: | ------------------------------: | -----------: | -------------------------: | ------------------: |
|                            283 |                           0-322 | Not assessed |               Not assessed |                4338 |

## Why diagnostic counts differ

This member's file-independent JSON paths and `invalidEnvelope` source targets
are separate domains. Known false positives remain excluded from valid bounds.

| Comparison                       |      Swagger |     TypeSpec | Explanation                                                                                                                          |
| -------------------------------- | -----------: | -----------: | ------------------------------------------------------------------------------------------------------------------------------------ |
| Equivalent cases                 | Not assessed | Not assessed | Shared affected projects do not prove exact envelope/check correspondence.                                                           |
| Swagger False positives          |           28 |            - | Inherited-nextLink keys only; the sibling PricingList really lacks nextLink and remains valid. Comparison applicability is separate. |
| TypeSpec False Positives         |            - |            0 | Confirmed subtotal only; complete source-target validity not adjudicated.                                                            |
| Functional issues                |            0 |            0 | Zero confirmed affected-group subtotal; selector boundaries still need decisions.                                                    |
| TypeSpec Improvements            |            - |            0 | No independently grouped added-envelope subtotal.                                                                                    |
| Grouped cases (all observations) |          311 | Not assessed | Member file-independent keys; 322 TypeSpec envelope occurrences are not proven unique groups.                                        |
| Raw diagnostics                  |          436 |          322 | Actual family count, not the shared rule's 612 warnings.                                                                             |

Matching grouped totals do not imply individual diagnostics pair or project-overlap recall.

## One-sided cases

| Disposition                                                                            |                             Swagger-only |    TypeSpec-only |
| -------------------------------------------------------------------------------------- | ---------------------------------------: | ---------------: |
| **Swagger False positives**                                                            |                                       28 |                0 |
| &nbsp;&nbsp;Required nextLink inherited through allOf                                  | [28](../../migration.md#one-sided-cases) |                0 |
| **TypeSpec False Positives**                                                           |                                        0 |                0 |
| **Functional issues - Swagger**                                                        |                                        0 |                0 |
| **Functional issues - TypeSpec**                                                       |                                        0 |                0 |
| **TypeSpec Improvements**                                                              |                                        0 |                0 |
| **Needs investigation**                                                                |                             Not assessed |     Not assessed |
| &nbsp;&nbsp;Valid PricingList sibling check needs comparison-applicability attribution |         [1](../../sibling-validity.json) |                0 |
| &nbsp;&nbsp;Exact member pairing, source grouping and selector boundaries              |                             Not assessed |     Not assessed |
| **Outside comparison scope**                                                           |                                        0 |                0 |
| **Total (unique observed cases)**                                                      |                         **Not assessed** | **Not assessed** |

DataProtection's `BackupVaultResourceList` and RecoveryServicesBackup's
`BackupEngineBaseResourceList` inherit a valid `nextLink` through their list bases.
TypeSpec flattens inherited payload fields; local-only Swagger property inspection
produces the 28 invalid keys. The retained sibling `pricings.json` has
`Pricings_List` returning `PricingList`, whose only property is `value`.
Its missing `nextLink` is a genuine violation: two raw occurrences at one member
key. Whether it belongs to the same TypeSpec operation/comparison scope remains
pending; it is not a false positive because the file is a sibling.

## Function-level coverage

| Swagger behavior                                         | TypeSpec outcome and limit                                                                                                                            |
| -------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| Collection GET 200 has exactly value and nextLink        | **Predicate covered; grouped validity partial.** `invalidEnvelope` checks inherited Read payload, absent fields, extras and indexers.                 |
| Collection path exemptions                               | **Different boundary.** `/operations` and terminal-default tests do not use identical selectors. Retain the decision rather than approve equivalence. |
| Inherited, encoded, explicit/implicit and variant bodies | **Canonical controls exist.** Source inspection confirms these paths; complete 490-project pairing is not supplied by test counts.                    |

## Notes

- **Count basis:** [Saved-schema recovery](../../report-recount.json) confirms 283 valid envelope member groups and 28 inherited-envelope false positives. The genuine sibling PricingList group stays valid; only its comparison applicability is pending. TypeSpec bounds remain `0-322`, not inferred from code. [Sibling witness](../../sibling-validity.json).
- **TypeSpec impact and files:** Family-specific project union unavailable from the aggregate; shared rule impacts 82. [4,338 snapshot `.tsp` inputs](../../report-recount.json) across all 490 assessed programs, under the group's project-owned snapshot basis; not diagnostic files or exhaustive compiler inputs.
- **Percentage:** Not assessed; 62/65 observed project overlap is not recall.
- **Difference:** Valid bounds `283 - 322 .. 283 - 0 = -39 .. +283`.
- **Raw difference:** Same-family `436 - 322 = +114`; old `436 - 612` subtracts unrelated owner checks.
- **Population scope:** Same 490 successful ARM projects and selected-version/source policy as the group.
- **Revisions and run policy:** Same frozen candidate/core/specs and exhaustive suppression capture; 322 configured envelope warnings, zero captured suppressed.
- **Validation:** Source/tests and retained summaries inspected, no rerun. The [bounded named-cache audit](../../named-cache-audit.json) found individual `all9-presupp` pairs but no immutable producer source/core/complete-payload binding to this report; no rows imported. Exact operation/check grouping remains pending for that precise reason, not physical absence.
- **Evidence:** [Group source, family counts, cases and signed raw ledger](../../migration.md#notes).
