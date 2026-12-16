# List response envelope migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/list-response-envelope` is assessed against three Swagger linters:
- [GetCollectionOnlyHasValueAndNextLink](https://github.com/Azure/azure-openapi-validator/blob/main/docs/get-collection-only-has-value-and-next-link.md) — [member report](members/GetCollectionOnlyHasValueAndNextLink/migration.md)
- [XmsPageableForListCalls](https://github.com/Azure/azure-openapi-validator/blob/main/docs/xms-pageable-for-list-calls.md) — [member report](members/XmsPageableForListCalls/migration.md)
- [CollectionObjectPropertiesNaming](https://github.com/Azure/azure-openapi-validator/blob/main/docs/collection-object-properties-naming.md) — [member report](members/CollectionObjectPropertiesNaming/migration.md)

Original migration PRs: [Azure/typespec-azure#5358](https://github.com/Azure/typespec-azure/pull/5358), [Azure/typespec-azure#5379](https://github.com/Azure/typespec-azure/pull/5379), [Azure/typespec-azure#5582](https://github.com/Azure/typespec-azure/pull/5582). *(Note: PR [Azure/typespec-azure#6044](https://github.com/Azure/typespec-azure/pull/6044) subsequently added a 4th check for `XmsPageableMustHaveCorrespondingResponse`, tracked separately on `swagger-linter-status`.)*

## 2. Coverage

Assessed **490 / 490 frozen ARM projects** (`0` failures/exclusions) against pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99` with pre-suppression capture (`612` configured + `0` suppressed = **`612`** across **82 projects**; rule is currently disabled by default in `resource-manager.ts`).

| Count | Swagger linter (raw / file-indep) | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics (3 mapped rules) | 900 / 590 | 612 |

Per-member Swagger breakdown:
- `GetCollectionOnlyHasValueAndNextLink`: **436** raw observations across **65** projects.
- `XmsPageableForListCalls`: **461** raw observations across **77** projects.
- `CollectionObjectPropertiesNaming`: **3** raw observations across **2** projects (`MachineLearningServices`, `AppService`) — **3 / 3 (100%)** directly matched by `list-response-envelope` (`valueArray`).

**Assessed coverage:** **79 / 82 (96.3%)** raw project overlap (`3` Swagger-only projects, `3` TypeSpec-only projects, `473 / 490` equal). Source inspection below proves **all 3 Swagger-only projects (`32` hits) are Swagger false positives / external-file references**, yielding **79 / 79 (100%) true-defect project recall**.

## 3. Why diagnostic counts differ

| Difference (with evidence) | Swagger raw (file-indep) | TypeSpec | Analysis |
| --- | ---: | ---: | --- |
| [`Network` multi-file Swagger duplication](evidence-details.md) | 340 (`32`) | 32 | Swagger duplicates `32` unique findings across multiple Network Swagger files (`+308` raw excess); file-independent counts match **32 vs. 32** (`1:1`). |
| [`DataProtection` (`15`) & `RecoveryServicesBackup` (`13`) Swagger `allOf` inheritance FPs](members/GetCollectionOnlyHasValueAndNextLink/migration.md) | 28 (`28`) | 0 | **Verified Swagger false positives:** `BackupVaultResourceList extends DppResourceList` (`DataProtection/models.tsp:595, 1075`) and `BackupEngineBaseResourceList extends ResourceList` (`RecoveryServicesBackup/models.tsp:2854, 1913`) both inherit `@nextLink nextLink?: string` from their base model. Swagger inspects only local `properties` (ignoring `allOf`), whereas TypeSpec flattens inherited properties. |
| [`BatchPricingsAPI` external `@useRef` file FP](members/XmsPageableForListCalls/migration.md) | 4 (`4`) | 0 | **Verified external-file false positive:** `BatchPricingsAPI/models.tsp:11` uses `@useRef("./pricings.json#/definitions/PricingProperties")`. Swagger ran on sibling `pricings.json` (`2` `GetCollectionOnlyHasValueAndNextLink` + `2` `XmsPageableForListCalls`), which is outside `BatchPricingsAPI`'s own TypeSpec endpoints. |
| [TypeSpec-only & TypeSpec-higher projects (`PolicyInsightsApi`, `AzureArcData`, `Bulkactions`, `Search`, etc.)](evidence-details.md) | 528 (`526`) | 580 | Net `-52`: `PolicyInsightsApi` (`1` SW vs. `18` TS across `4` unique locations: `main.tsp:60`, `models.tsp:17, 437`), `AzureArcData` (`0` vs. `4`: `models.tsp:4068, 4135`), `Bulkactions` (`0` vs. `4`: `models.tsp:934`, `bulkCreate.tsp:198`), and `Search` (`0` vs. `5`: `client.tsp:167, 404, 534, 595` + `SearchService.tsp:16`). |

**Raw-count reconciliation:** **`900 - 612 = +308 + 28 + 4 - 52 = +288`** (`+340` Swagger-higher excess, `-52` TypeSpec-higher excess, `473 / 490` equal, `0` unresolved residual).

## 4. Function-level coverage

| Behavior | Result | Analysis |
| --- | --- | --- |
| Collection GET response model has only `value` and `nextLink` (`GetCollectionOnlyHasValueAndNextLink`) | Covered (`invalidEnvelope`) | Flattens inherited properties (avoiding `28` Swagger `allOf` FPs in `DataProtection`/`RecoveryServicesBackup`). Minor path-suffix difference: `isCollectionPath` checks `endsWith("/default")` and does not exempt `/operations`. |
| Collection GET operations declare `@list` / `x-ms-pageable` (`XmsPageableForListCalls`) | Covered (`missingList` + `pagingMetadata`) | Checks both `@list` presence and `@pageItems`/`@nextLink` metadata on collection GETs. |
| Pageable GET/POST `value` property is an array (`CollectionObjectPropertiesNaming`) | Covered (`valueArray`) | Directly matches **3 / 3 (100%)** Swagger corpus observations (`MachineLearningServices/models.tsp:4571` and `AppService/models.tsp:14838` × 2). |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `216ccf8e69` (rule identical on `origin/main` `38067df8fc`; core `c2b1bf6297`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`).
- **Ruleset status:** Enabled in ARM `all`; currently disabled (`false`) in `@azure-tools/typespec-azure-rulesets/resource-manager`.
- **Receipts:** [evidence-details.md](evidence-details.md), [`runs/run-1/coverage.json`](runs/run-1/coverage.json), [`runs/run-1/coverage.md`](runs/run-1/coverage.md), [`runs/run-1/manifest.json`](runs/run-1/manifest.json).
