# Migration report: `CollectionObjectPropertiesNaming`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/9e03f00be50eb31a81c14cd9a86315883698bde5/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`CollectionObjectPropertiesNaming`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/collection-object-properties-naming.md).
- **TypeSpec rules:** [`list-response-envelope`](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/list-response-envelope.ts), `valueArray` family.
- **Implementation PR:** [Azure/typespec-azure#5582](https://github.com/Azure/typespec-azure/pull/5582)

Member of the [list envelope group](../../migration.md).

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |                        Percentage | TypeSpec impacted projects | TypeSpec spec files |
| -----------------------------: | ------------------------------: | --------------------------------: | -------------------------: | ------------------: |
|                              3 |                               7 | 100% (array-check context recall) |                          4 |                4338 |

## Why diagnostic counts differ

The common unit is `(project, operation, 200 value-array check)`, preserving two
AppService operations even when they share a source property location.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                    |
| -------------------------------- | ------: | -------: | -------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |       3 |        3 | Compute_ListNodes and both AppService expression-trace operations have the same invalid array-value check.     |
| Swagger False positives          |       0 |        - | No invalid baseline check identified.                                                                          |
| TypeSpec False Positives         |       - |        0 | All seven documented operation/check contexts have invalid array value.                                        |
| Functional issues                |       0 |        0 | No required baseline check missing in these contexts.                                                          |
| TypeSpec Improvements            |       - |        4 | AzureArcData and Bulkactions each add two actual list-operation checks outside Swagger's operationId selector. |
| Grouped cases (all observations) |       3 |        7 | Exact operation/check groups, not source-location deduplication.                                               |
| Raw diagnostics                  |       3 |        7 | Same-family subset only; other 605 owner warnings are excluded.                                                |

Matching grouped totals do not imply parity beyond the proven operation/check scope.

## One-sided cases

| Disposition                                                                     | Swagger-only |                           TypeSpec-only |
| ------------------------------------------------------------------------------- | -----------: | --------------------------------------: |
| **Swagger False positives**                                                     |            0 |                                       0 |
| **TypeSpec False Positives**                                                    |            0 |                                       0 |
| **Functional issues - Swagger**                                                 |            0 |                                       0 |
| **Functional issues - TypeSpec**                                                |            0 |                                       0 |
| **TypeSpec Improvements**                                                       |            0 |                                       4 |
| &nbsp;&nbsp;Source @list operations do not match the Swagger operationId suffix |            0 | [4](../../migration.md#one-sided-cases) |
| **Needs investigation**                                                         |            0 |                                       0 |
| **Outside comparison scope**                                                    |            0 |                                       0 |
| **Total (unique observed cases)**                                               |        **0** |                                   **4** |

MachineLearningServices `models.tsp:4571` supplies Compute_ListNodes. AppService
`models.tsp:14838` is used by WorkflowRunActions_ListExpressionTraces and
WorkflowRunActionRepetitions_ListExpressionTraces. They are three checks, not two
locations. AzureArcData `models.tsp:4068,4135` and Bulkactions
`models.tsp:934`/`bulkCreate.tsp:198` supply the four broader checks.

## Function-level coverage

| Swagger behavior                        | TypeSpec outcome and limit                                                                                                                                       |
| --------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Pageable GET/POST 200 value is an array | **Covered in the documented contexts.** Source `valueArray` requires a model array at the JSON `value` field; canonical violating/compliant list controls exist. |
| OperationId ending in _List suffix      | **Broader TypeSpec selector.** Actual `@list` supplies semantic list identity, so four valid additional checks do not satisfy the original name regex.           |
| Missing/non-model bodies and variants   | **Source controls exist.** Not added as extra corpus cases without observed evidence.                                                                            |

## Notes

- **Count basis:** Three valid baseline and seven valid source operation/check groups; no location-only collapse.
- **TypeSpec impact and files:** Four impacted family projects; [4,338 snapshot `.tsp` inputs](../../report-recount.json) across all 490 assessed programs, under the group's project-owned snapshot basis; not diagnostic files or exhaustive compiler inputs.
- **Percentage:** Proposed array-check recall `3 / (3 + 0) = 100%`, not whole three-member group recall. With fewer than five baseline cases, canonical violating/compliant controls remain necessary.
- **Difference:** Valid groups `3 - 7 = -4`.
- **Raw difference:** `3 - 7 = -4`; all four additions are independently documented.
- **Population scope:** Same 490 successful ARM programs and selected-version/source limits as the group.
- **Revisions and run policy:** Same frozen candidate/core/specs; seven configured plus zero suppressed valueArray warnings.
- **Validation:** Source/tests and published exact contexts inspected, not rerun. The [named-cache check](../../named-cache-audit.json) does not add source-current or better-attested raw evidence; potential local rows lack complete producer binding and were not imported. The published three/seven check subtotal remains unchanged, with no blanket acceptance.
- **Evidence:** [Group receipts/source/family ledger](../../migration.md#notes); separate [Azure/typespec-azure#6044](https://github.com/Azure/typespec-azure/pull/6044) is not included.
