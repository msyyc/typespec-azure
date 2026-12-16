# Member Report: CollectionObjectPropertiesNaming

Part of umbrella report [list-response-envelope migration](../../migration.md).

## 1. Scope
- **Swagger rule:** [`CollectionObjectPropertiesNaming`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/collection-object-properties-naming.md) (`az-arm.ts:1203-1215`) — requires pageable GET/POST list operations (`operationId` matching `/.+_List([^_]*)$/`) to return a `200` schema with an array property named `value`.
- **TypeSpec check:** `@azure-tools/typespec-azure-resource-manager/list-response-envelope` (`valueArray`: *"Collection responses must declare a 'value' property of array type."*).

## 2. Corpus Coverage (`490 / 490` projects, baseline `6eeeaa99`)
- **Swagger observations:** **3** raw across **2** projects — **3 / 3 (100%) exact defect-level match**:
  1. `Microsoft.MachineLearningServices/MachineLearningServices`: `Compute_ListNodes` (`POST .../listNodes`) -> matched at `models.tsp:4571` (`valueArray`).
  2. `Microsoft.Web/AppService`: `WorkflowRunActions_ListExpressionTraces` (`POST .../listExpressionTraces`) -> matched at `models.tsp:14838` (`valueArray`).
  3. `Microsoft.Web/AppService`: `WorkflowRunActionRepetitions_ListExpressionTraces` (`POST .../listExpressionTraces`) -> matched at `models.tsp:14838` (`valueArray`).

## 3. Semantic Boundaries
- Broader than Swagger's `operationId` regex: catches `@list` operations missing an array `value` property regardless of `operationId` naming (e.g., `AzureArcData/models.tsp:4068, 4135` and `Bulkactions/models.tsp:934`, `bulkCreate.tsp:198`).
