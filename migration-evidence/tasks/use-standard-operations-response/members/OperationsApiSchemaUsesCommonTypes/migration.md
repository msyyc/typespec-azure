# Migration report: `OperationsApiSchemaUsesCommonTypes`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/9e03f00be50eb31a81c14cd9a86315883698bde5/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`OperationsApiSchemaUsesCommonTypes`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/packages/rulesets/src/spectral/az-arm.ts#L1071-L1085).
- **TypeSpec rules:** [`use-standard-operations-response`](https://github.com/Azure/typespec-azure/blob/d38fce3a4eba573615eaa2e78bb739c588a8f1f7/packages/typespec-azure-resource-manager/src/rules/use-standard-operations-response.ts).
- **Implementation PR:**

Member of the [group assessment](../../migration.md).

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |   Percentage | TypeSpec impacted projects | TypeSpec spec files |
| -----------------------------: | ------------------------------: | -----------: | -------------------------: | ------------------: |
|                             86 |                    Not assessed | Not assessed |               Not assessed |                4338 |

## Why diagnostic counts differ

Swagger has 86 tenant identity groups and two scoped groups. Shared TypeSpec
output also totals 86, but that numerical equality does not identify the actual
paths, 200 bodies, selected versions or corresponding member checks.

| Comparison                       |      Swagger |     TypeSpec | Explanation                                                                                           |
| -------------------------------- | -----------: | -----------: | ----------------------------------------------------------------------------------------------------- |
| Equivalent cases                 | Not assessed | Not assessed | No admissibly bound individual corpus ledger; equal totals and controls cannot certify 86/86 pairing. |
| Swagger False positives          |            2 |            - | Scoped suffix endpoints outside the tenant provider requirement.                                      |
| TypeSpec False Positives         |            - | Not assessed | Actual corpus bodies/targets unretained.                                                              |
| Functional issues                | Not assessed | Not assessed | Matching required identity checks is not adjudicated.                                                 |
| TypeSpec Improvements            |            - | Not assessed | Missing/empty bodies and identity-only contributions not attributed.                                  |
| Grouped cases (all observations) |           88 | Not assessed | Swagger 86 tenant plus two scoped groups; no TypeSpec endpoint inventory.                             |
| Raw diagnostics                  |           88 | Not assessed | Shared owner output 86 is known, not established as this member's corresponding count.                |

Matching grouped totals do not imply individual diagnostics pair or establish recall.

## One-sided cases

| Disposition                                                          |                                   Swagger-only |    TypeSpec-only |
| -------------------------------------------------------------------- | ---------------------------------------------: | ---------------: |
| **Swagger False positives**                                          |                                              2 |                0 |
| &nbsp;&nbsp;Scoped operations suffix admitted by unanchored regex    | [2](../../assessment.md#scoped-swagger-groups) |                0 |
| **TypeSpec False Positives**                                         |                                              0 |     Not assessed |
| **Functional issues - Swagger**                                      |                                   Not assessed |     Not assessed |
| **Functional issues - TypeSpec**                                     |                                   Not assessed |     Not assessed |
| **TypeSpec Improvements**                                            |                                              0 |     Not assessed |
| **Needs investigation**                                              |                                   Not assessed |     Not assessed |
| &nbsp;&nbsp;Same-run canonical-body/operation/version correspondence |                                   Not assessed |     Not assessed |
| **Outside comparison scope**                                         |                                              0 |                0 |
| **Total (unique observed cases)**                                    |                               **Not assessed** | **Not assessed** |

The source controls reject a shape-valid custom result as well as a shape-invalid
one. In the Swagger inventory, 50 tenant endpoints are reported only by this
member and 36 by both originals. These are not 50/36 attributed TypeSpec cases.

## Function-level coverage

| Swagger behavior                        | TypeSpec outcome and limit                                                                                                                                                                                                       |
| --------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Common-types operations result identity | **Implemented source predicate.** Actual canonical model identity is required; aliases/canonical returns are source controls, while copies/spreads/user namespace models are rejected. Corpus correspondence remains unassessed. |
| 200 response/body selection             | **Source/test behavior.** Missing/empty 200 responses, mixed unions and status ranges are additional branches, not measured original-member attribution.                                                                         |
| GET and tenant scope                    | **Source boundaries.** Anchored case-insensitive tenant path excludes the two scoped Swagger examples; no general emitted-reference-string parity is asserted.                                                                   |

## Notes

- **Count basis:** 86 valid Swagger tenant groups; member-attributed TypeSpec validity/count not assessed. Shared owner raw output 86 and impacted projects 86 are preserved separately.
- **TypeSpec impact and files:** Member project union not attributed; [4,338 project-snapshot inputs](../../report-recount.json) across all 490 programs, not full compiler inputs.
- **Percentage:** Not assessed; no exact 86/86 corpus pairing.
- **Difference:** Not assessed without valid attributed TypeSpec groups.
- **Raw difference:** Not assessed; `88 - 86` would silently assume shared owner attribution.
- **Population scope:** Same run2 source/selected-version population as the group.
- **Revisions and run policy:** Same assessed d38 candidate/core/package hashes; no other cache/head substituted and no exhaustive suppression-inclusive total.
- **Validation:** Source/tests and bounded own-run recovery inspected; individual correspondence ledger not recovered, no new execution.
- **Evidence:** [Current assessment](../../assessment.md), [same-run recovery](../../same-run-recovery.json), raw receipts in [group Notes](../../migration.md#notes), and existing [Azure/typespec-azure#6207](https://github.com/Azure/typespec-azure/issues/6207). No migration acceptance.
