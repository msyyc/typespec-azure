# Member Report: GetCollectionOnlyHasValueAndNextLink

Part of umbrella report [list-response-envelope migration](../../migration.md).

## 1. Scope
- **Swagger rule:** [`GetCollectionOnlyHasValueAndNextLink`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/get-collection-only-has-value-and-next-link.md) (`az-arm.ts:382-394`) — checks collection GET `200` response schemas contain only `value` and `nextLink`.
- **TypeSpec check:** `@azure-tools/typespec-azure-resource-manager/list-response-envelope` (`invalidEnvelope`).

## 2. Corpus Coverage (`490 / 490` projects, baseline `6eeeaa99`)
- **Swagger observations:** `436` raw across `65` projects.
- **Unmatched Swagger-only projects (`3` projects, `30` hits) — all verified Swagger false positives:**
  - `DataProtection` (`15` hits): `BackupVaultResourceList extends DppResourceList` (`models.tsp:595, 1075`) inherits `@nextLink nextLink?: string`; Swagger ignores `allOf` inheritance.
  - `RecoveryServicesBackup` (`13` hits): `BackupEngineBaseResourceList extends ResourceList` (`models.tsp:2854, 1913`) inherits `@nextLink nextLink?: string`; Swagger ignores `allOf` inheritance.
  - `BatchPricingsAPI` (`2` hits): external sibling `pricings.json` dragged in via `@useRef("./pricings.json#/definitions/PricingProperties")` (`models.tsp:11`).
- **True-defect project recall:** **62 / 62 (100%)** of real violating ARM projects are matched by `list-response-envelope`.

## 3. Semantic Boundaries
- Flattens TypeSpec model inheritance cleanly (eliminating the `28` `allOf` Swagger FPs above).
- `isCollectionPath` checks `endsWith("/default")` rather than Swagger's `endsWith("default")` and does not exclude `/operations` paths.
