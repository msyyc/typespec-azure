# Member Report: XmsPageableForListCalls

Part of umbrella report [list-response-envelope migration](../../migration.md).

## 1. Scope
- **Swagger rule:** [`XmsPageableForListCalls`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/xms-pageable-for-list-calls.md) (`az-arm.ts:425-436`) — requires `x-ms-pageable` on collection GET operations.
- **TypeSpec check:** `@azure-tools/typespec-azure-resource-manager/list-response-envelope` (`missingList`, `pagingMetadata`).

## 2. Corpus Coverage (`490 / 490` projects, baseline `6eeeaa99`)
- **Swagger observations:** `461` raw across `77` projects.
- **Unmatched Swagger-only projects (`1` project, `2` hits) — verified external-file false positive:**
  - `BatchPricingsAPI` (`2` hits): Swagger validated external sibling `pricings.json` (`sourceDocuments: [".../pricings.json"]`) referenced via `@useRef("./pricings.json#/definitions/PricingProperties")` (`models.tsp:11`), not an operation defined by `BatchPricingsAPI`.
- **True-defect project recall:** **76 / 76 (100%)** of real violating ARM projects are matched by `list-response-envelope`.

## 3. Semantic Boundaries
- Also catches unemitted/client-scope collection GETs missing `@list` (e.g., `Search/client.tsp:167, 404, 534, 595`).
- PR [Azure/typespec-azure#6044](https://github.com/Azure/typespec-azure/pull/6044) additionally consolidated `XmsPageableMustHaveCorrespondingResponse` into this rule.
