# Migration report: `PatchBodyParametersSchema`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/9e03f00be50eb31a81c14cd9a86315883698bde5/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`PatchBodyParametersSchema`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/patch-body-parameters-schema.md).
- **TypeSpec rules:** [`no-unsafe-patch-body-properties`](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/no-unsafe-patch-body-properties.ts), `required`, `default`, relevant `visibility` checks.
- **Implementation PR:** [Azure/typespec-azure#5294](https://github.com/Azure/typespec-azure/pull/5294)

Member of the [production PATCH assessment](../../migration.md).

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |   Percentage | TypeSpec impacted projects | TypeSpec spec files |
| -----------------------------: | ------------------------------: | -----------: | -------------------------: | ------------------: |
|                        623-721 |                    Not assessed | Not assessed |               Not assessed |                4338 |

## Why diagnostic counts differ

Required/default/visibility predicates need a member-specific target inventory.
The current owner's 1,422 occurrences must not be reused as this member's total.

| Comparison                       |      Swagger |     TypeSpec | Explanation                                                                                                                                                                         |
| -------------------------------- | -----------: | -----------: | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 | Not assessed | Not assessed | 94/97 observed project overlap does not prove per-field coverage.                                                                                                                   |
| Swagger False positives          |            0 |            - | Zero confirmed subtotal; 98 raw occurrences still lack a unique exact property witness. Effective-input alignment is a separate policy decision.                                    |
| TypeSpec False Positives         |            - | Not assessed | No admissibly bound latest family-target ledger; potential local rows cannot be attached to this report's producer/closure.                                                         |
| Functional issues                | Not assessed | Not assessed | Source/wire visibility and optionality decisions remain pending.                                                                                                                    |
| TypeSpec Improvements            |            - | Not assessed | Falsy defaults have historical evidence, not a current unique-group subtotal.                                                                                                       |
| Grouped cases (all observations) |          709 | Not assessed | Provisional exact-route/check/property keys: 623 have actual required/default/mutability witnesses and 86 are unresolved; unresolved aliases can still collide with confirmed keys. |
| Raw diagnostics                  |          721 | Not assessed | Current Swagger member total; no admissibly bound TypeSpec family slice. Potential local rows not imported; full owner total excluded.                                              |

Matching grouped totals do not imply individual diagnostics pair or project-overlap recall.

## One-sided cases

| Disposition                                                              |     Swagger-only |    TypeSpec-only |
| ------------------------------------------------------------------------ | ---------------: | ---------------: |
| **Swagger False positives**                                              |                0 |                0 |
| **TypeSpec False Positives**                                             |                0 |     Not assessed |
| **Functional issues - Swagger**                                          |     Not assessed |     Not assessed |
| **Functional issues - TypeSpec**                                         |     Not assessed |     Not assessed |
| **TypeSpec Improvements**                                                |                0 |     Not assessed |
| **Needs investigation**                                                  |     Not assessed |     Not assessed |
| &nbsp;&nbsp;Effective-input visibility, synthetic fields and optionality |     Not assessed |     Not assessed |
| **Outside comparison scope**                                             |     Not assessed |     Not assessed |
| **Total (unique observed cases)**                                        | **Not assessed** | **Not assessed** |

The three Swagger-only projects are AzureResilienceManagement (two raw reports),
ConfidentialLedger and SAPDiscoverySites (one each). Four occurrences are known;
their distinct valid group count and policy disposition are not. Historical
falsy/default and removed Workbench examples stay in the group as separate causes.

## Function-level coverage

| Swagger behavior                                     | TypeSpec outcome and limit                                                                                                                                                                                |
| ---------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| No required/default PATCH fields                     | **Supported effective-input predicate.** `metadata.isOptional` and `defaultValue !== undefined` check authored input, including false/zero/empty-string and array defaults.                               |
| Top-level identity subtree                           | **Exempt safety checks.** Swagger skips it; TypeSpec propagates disabled required/default/visibility safety there, but layout/type checks remain separate. Non-root identity is not automatically exempt. |
| Update visibility                                    | **Different policy boundary.** Non-payload Read/Create-only fields are filtered first. Source implementation does not approve retiring the original wire check.                                           |
| Inherited ResourceUpdateAsync and template traversal | **Controls exist.** Historical 487-project family trace records 478 required/443 default warnings, not current 490-project totals.                                                                        |

## Notes

- **Count basis:** [Saved-schema recovery](../../report-recount.json) independently confirms 623 distinct exact-route/check/property groups; remaining 98 occurrences form 86 provisional unresolved keys. Multiple same-name descendants are not matched by name alone. Valid bounds `623-721`, not 721 automatically valid groups.
- **TypeSpec impact and files:** Member impacted project union unassessed; combined owner impacts 134. [4,338 production snapshot `.tsp` inputs](../../report-recount.json) across all 490 assessed programs, under the group's project-owned snapshot basis; not diagnostic files or exhaustive compiler inputs.
- **Percentage:** Not assessed; 94/97 project overlap is not recall.
- **Difference:** Not assessed because current TypeSpec family/group totals are absent, despite known Swagger validity bounds.
- **Raw difference:** Not assessed without current required/default/visibility slice; do not subtract 1,422.
- **Population scope:** Current 490-project production run; historical 487-project family controls kept separate.
- **Revisions and run policy:** Same frozen candidate/core/specs and suppression policy as the group.
- **Validation:** Source/tests inspected, no rerun. The [named-cache audit](../../named-cache-audit.json) found potential individual `run-7-presupp` rows, but no immutable output-to-source/core/complete-payload binding. An adjacent unfinished manifest cannot certify them; no rows imported. Effective-input decisions and exact attribution remain pending.
- **Evidence:** [Group source, historical family matrix, current receipts and existing issues](../../migration.md#notes).
