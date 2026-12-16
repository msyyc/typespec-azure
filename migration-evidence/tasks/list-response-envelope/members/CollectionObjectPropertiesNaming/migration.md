# CollectionObjectPropertiesNaming migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/list-response-envelope` (`valueArray`) is assessed against Swagger linter [`CollectionObjectPropertiesNaming`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/collection-object-properties-naming.md). Member of [list-response-envelope migration](../../migration.md).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed against baseline `swagger-arm-20261117-6eeeaa99` with exhaustive pre-suppression capture. The Swagger linter reports **3** findings across **2** projects (`MachineLearningServices`, `AppService`), and `list-response-envelope` (`valueArray`: *"Collection responses must declare a 'value' property of array type."*) directly matches all **3** alongside **4** broader `@list` findings (`AzureArcData` `2`, `Bulkactions` `2`) within the shared `612` total.

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |              3 |               7 |

**Assessed coverage:** **2 / 2 (100.0%)** project overlap and **3 / 3 (100.0%)** exact defect-level match (`MachineLearningServices/models.tsp:4571` for `Compute_ListNodes`; `AppService/models.tsp:14838` × 2 for `WorkflowRunActions_ListExpressionTraces` and `WorkflowRunActionRepetitions_ListExpressionTraces`).

**Analysis:** `valueArray` catches 100% of Swagger observations and additionally catches `@list` operations whose `operationId` does not match Swagger's `/.+_List([^_]*)$/` regex. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

TypeSpec counts isolate the `valueArray` check (`7` across `4` projects) from unrelated `invalidEnvelope`/`missingList` messages in the shared rule.

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [Broader `@list` operations without `_List*` `operationId` (`AzureArcData`, `Bulkactions`)](../../migration.md#3-why-diagnostic-counts-differ) | 0 | 4 | `AzureArcData` (`models.tsp:4068, 4135`, `2`) and `Bulkactions` (`models.tsp:934`, `bulkCreate.tsp:198`, `2`) use `@list` without matching Swagger's `/.+_List([^_]*)$/` regex. **Coverage status:** stricter TypeSpec semantic check. **Proposed action:** retain current check. |

**Raw-count reconciliation:** **`3 - 7 = 0 - 4 = -4`** (`3` matched 1:1 in `MachineLearningServices` and `AppService`; `-4` broader TypeSpec `@list` catches; `0` unresolved residual).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Pageable GET/POST `200` schema declares an array `value` property | Covered | Direct `3 / 3` defect-level match (`MachineLearningServices/models.tsp:4571`, `AppService/models.tsp:14838` × 2) plus `4` broader `@list` findings. |

## NOTES

- **Inputs:** Shared 490/490 pre-suppression assessment on `216ccf8e69` / `6eeeaa99` — see [umbrella NOTES](../../migration.md#notes).
