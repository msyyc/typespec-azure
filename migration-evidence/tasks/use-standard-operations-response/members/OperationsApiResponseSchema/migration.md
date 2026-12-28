# Migration report: `OperationsApiResponseSchema`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/9e03f00be50eb31a81c14cd9a86315883698bde5/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`OperationsApiResponseSchema`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/packages/rulesets/src/spectral/functions/operations-api-schema.ts).
- **TypeSpec rules:** [`use-standard-operations-response`](https://github.com/Azure/typespec-azure/blob/d38fce3a4eba573615eaa2e78bb739c588a8f1f7/packages/typespec-azure-resource-manager/src/rules/use-standard-operations-response.ts).
- **Implementation PR:**

Member of the [group assessment](../../migration.md).

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |   Percentage | TypeSpec impacted projects | TypeSpec spec files |
| -----------------------------: | ------------------------------: | -----------: | -------------------------: | ------------------: |
|                             36 |                    Not assessed | Not assessed |               Not assessed |                4338 |

## Why diagnostic counts differ

Swagger has 36 tenant shape groups and two scoped groups. The shared TypeSpec
rule reports 86 occurrences, but individual operation/body/version records and
member attribution are absent. Do not call 36 of those warnings attributed matches.

| Comparison                       |      Swagger |     TypeSpec | Explanation                                                                                                        |
| -------------------------------- | -----------: | -----------: | ------------------------------------------------------------------------------------------------------------------ |
| Equivalent cases                 | Not assessed | Not assessed | The 36 observed Swagger tenant groups have no recovered same-run TypeSpec body/operation ledger.                   |
| Swagger False positives          |            2 |            - | Scoped suffix matches, not tenant provider operations endpoints.                                                   |
| TypeSpec False Positives         |            - | Not assessed | Actual source targets/bodies are not retained.                                                                     |
| Functional issues                | Not assessed | Not assessed | Required-shape corpus correspondence is not adjudicated.                                                           |
| TypeSpec Improvements            |            - | Not assessed | Identity-only versus shape/body contributions are unmeasured.                                                      |
| Grouped cases (all observations) |           38 | Not assessed | Swagger 36 tenant plus two scoped groups; shared owner project counts do not supply this member's endpoint groups. |
| Raw diagnostics                  |           38 | Not assessed | Shared rule total 86 is known, not a member-attributed 36 or 86.                                                   |

Matching grouped totals do not imply individual diagnostics pair or establish recall.

## One-sided cases

| Disposition                                                       |                                   Swagger-only |    TypeSpec-only |
| ----------------------------------------------------------------- | ---------------------------------------------: | ---------------: |
| **Swagger False positives**                                       |                                              2 |                0 |
| &nbsp;&nbsp;Scoped suffix paths admitted by unanchored regex      | [2](../../assessment.md#scoped-swagger-groups) |                0 |
| **TypeSpec False Positives**                                      |                                              0 |     Not assessed |
| **Functional issues - Swagger**                                   |                                   Not assessed |     Not assessed |
| **Functional issues - TypeSpec**                                  |                                   Not assessed |     Not assessed |
| **TypeSpec Improvements**                                         |                                              0 |     Not assessed |
| **Needs investigation**                                           |                                   Not assessed |     Not assessed |
| &nbsp;&nbsp;Same-run operation/body/version and shape attribution |                                   Not assessed |     Not assessed |
| **Outside comparison scope**                                      |                                              0 |                0 |
| **Total (unique observed cases)**                                 |                               **Not assessed** | **Not assessed** |

The group preserves SiteRecovery and KubernetesConfiguration's scoped path
examples. The Swagger-only inventory reports 36 tenant endpoints under both
original members; this does not identify 36 TypeSpec shape detections.

## Function-level coverage

| Swagger behavior                              | TypeSpec outcome and limit                                                                                                                                                                        |
| --------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Required value-array item fields              | **Related source implementation.** Canonical common-type identity supplies its required fields, but corpus detection of the 36 tenant groups is not proved without actual operation/body records. |
| Shape-valid versus shape-invalid custom model | **Distinguished in source tests.** Both can trigger canonical-identity enforcement. Test cases do not assign corpus warnings to this shape member.                                                |
| Non-tenant operations suffix                  | **Source exclusion.** Two independently scoped Swagger groups; do not exclude the whole KubernetesConfiguration project.                                                                          |

## Notes

- **Count basis:** 36 valid Swagger tenant groups; actual TypeSpec member groups not assessed. Shared owner output 86 remains a separate known total.
- **TypeSpec impact and files:** Member impact not attributed; shared rule impacts 86 projects. [4,338 snapshots](../../report-recount.json) across all 490 programs, not full compiler imports or diagnostic files.
- **Percentage:** Not assessed; no exact 36/36 corpus correspondence.
- **Difference:** Not assessed without valid member-attributed TypeSpec groups.
- **Raw difference:** Not assessed; old `38 - 36` assigns an unsupported TypeSpec subset.
- **Population scope:** Same 490-project source/selected-version run2 scope as the group.
- **Revisions and run policy:** Same frozen d38 source/core/package identity; no different-head relabeling or exhaustive suppression total.
- **Validation:** Source/tests and bounded same-run recovery inspected; no new execution. No admissibly bound individual ledger recovered.
- **Evidence:** [Current group assessment](../../assessment.md), [same-run missing-data receipt](../../same-run-recovery.json), raw receipts in [group Notes](../../migration.md#notes), and existing [Azure/typespec-azure#6207](https://github.com/Azure/typespec-azure/issues/6207). No migration acceptance.
