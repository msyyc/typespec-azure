# List response envelope migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/list-response-envelope` is assessed against Swagger linters [`GetCollectionOnlyHasValueAndNextLink`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/get-collection-only-has-value-and-next-link.md), [`XmsPageableForListCalls`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/xms-pageable-for-list-calls.md), and [`CollectionObjectPropertiesNaming`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/collection-object-properties-naming.md). Original migration linter PRs: [Azure/typespec-azure#5358](https://github.com/Azure/typespec-azure/pull/5358), [Azure/typespec-azure#5379](https://github.com/Azure/typespec-azure/pull/5379), and [Azure/typespec-azure#5582](https://github.com/Azure/typespec-azure/pull/5582).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed with zero compilation failures or exclusions against pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99`. Reported diagnostics are combined individual occurrences across the three mapped Swagger linters (`436` `GetCollectionOnlyHasValueAndNextLink` + `461` `XmsPageableForListCalls` + `3` `CollectionObjectPropertiesNaming` = `900`) versus `list-response-envelope` (`612` configured + `0` suppressed = `612`; exhaustive pre-suppression capture across all 490 programs with `0` unmatched configured findings).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |            900 |             612 |

**Assessed coverage:** **79 / 82 (96.3%)** raw Swagger project overlap (`3` Swagger-only projects; `3` TypeSpec-only projects; `473 / 490` equal). Source inspection confirms all `32` findings across the `3` Swagger-only projects are Swagger linter false positives or external-file references, giving **79 / 79 (100.0%)** project overlap on genuine ARM violations and **3 / 3 (100.0%)** exact defect-level match on `CollectionObjectPropertiesNaming`. Per-member assessments are recorded in [GetCollectionOnlyHasValueAndNextLink](members/GetCollectionOnlyHasValueAndNextLink/migration.md), [XmsPageableForListCalls](members/XmsPageableForListCalls/migration.md), and [CollectionObjectPropertiesNaming](members/CollectionObjectPropertiesNaming/migration.md). Exact cross-member comparable-defect normalization remains unassessed.

**Analysis:** Multi-file Swagger duplication in `Network` (`+308`) and verified Swagger false positives (`+32`) explain the entire Swagger-higher excess (`+340`), while TypeSpec checks broader `@list` and client-scope operations (`-52`). See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Both columns use the section 2 combined three-member scope and exhaustive pre-suppression policy. Grouped Swagger counts show **file-independent JSONPaths** (`raw / file-independent`).

| Difference (with evidence) | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [`Network` multi-file Swagger duplication](evidence-details.md) | 340 / 32 | 32 | Pure multi-file duplication across `Network` Swagger files (`+308` raw excess); file-independent counts match `32` vs. `32`. **Coverage status:** covered. **Proposed action:** no code change recommended. |
| [`DataProtection` (`15`) & `RecoveryServicesBackup` (`13`) Swagger `allOf` inheritance FPs](members/GetCollectionOnlyHasValueAndNextLink/migration.md) | 28 / 28 | 0 | `BackupVaultResourceList extends DppResourceList` (`DataProtection/models.tsp:595, 1075`) and `BackupEngineBaseResourceList extends ResourceList` (`RecoveryServicesBackup/models.tsp:2854, 1913`) inherit `@nextLink nextLink?: string`; the Swagger linter ignores `allOf` base properties while the TypeSpec linter flattens inheritance. **Coverage status:** confirmed Swagger linter false positive. **Proposed action:** no code change recommended. |
| [`BatchPricingsAPI` external `@useRef` file FP](members/XmsPageableForListCalls/migration.md) | 4 / 4 | 0 | `BatchPricingsAPI/models.tsp:11` uses `@useRef("./pricings.json#/definitions/PricingProperties")`; Swagger ran on external sibling `pricings.json` (`2` `GetCollectionOnlyHasValueAndNextLink` + `2` `XmsPageableForListCalls`). **Coverage status:** external-file Swagger false positive. **Proposed action:** no code change recommended. |
| [TypeSpec-only & TypeSpec-higher projects (`PolicyInsightsApi`, `AzureArcData`, `Bulkactions`, `Search`)](evidence-details.md) | 528 / 526 | 580 | Net `-52`: `PolicyInsightsApi` (`1` vs. `18` across `4` unique locations: `main.tsp:60`, `models.tsp:17, 437`), `AzureArcData` (`0` vs. `4`: `models.tsp:4068, 4135`), `Bulkactions` (`0` vs. `4`: `models.tsp:934`, `bulkCreate.tsp:198`), and `Search` (`0` vs. `5`: `client.tsp:167, 404, 534, 595` + `SearchService.tsp:16`). **Coverage status:** broader TypeSpec `@list` / source scope. **Proposed action:** retain current checks. |

**Raw-count reconciliation:** **`900 - 612 = (340 - 32) + (28 - 0) + (4 - 0) + (528 - 580) = +308 + 28 + 4 - 52 = +288`** (Swagger-higher excess `+340`; TypeSpec-higher excess `52`; `473 / 490` equal; `0` unresolved residual; [evidence-details.md](evidence-details.md)).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Collection GET `200` response contains only `value` and `nextLink` (`GetCollectionOnlyHasValueAndNextLink`) | Covered | `invalidEnvelope` flattens inherited properties (avoiding `28` Swagger `allOf` FPs; [member note](members/GetCollectionOnlyHasValueAndNextLink/migration.md)). Minor path-suffix boundary: `isCollectionPath` checks `endsWith("/default")` and does not exclude `/operations`. |
| Collection GET operations declare `@list` / `x-ms-pageable` (`XmsPageableForListCalls`) | Covered | `missingList` + `pagingMetadata` verify both `@list` presence and `@pageItems`/`@nextLink` metadata ([member note](members/XmsPageableForListCalls/migration.md)). |
| Pageable GET/POST `value` property is an array (`CollectionObjectPropertiesNaming`) | Covered | `valueArray` matches `3 / 3` Swagger observations (`MachineLearningServices/models.tsp:4571` and `AppService/models.tsp:14838` × 2; [member note](members/CollectionObjectPropertiesNaming/migration.md)). |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `216ccf8e69` (rule identical on `origin/main` `38067df8fc`; core `c2b1bf6297`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`).
- **Counting evidence:** [GetCollectionOnlyHasValueAndNextLink](members/GetCollectionOnlyHasValueAndNextLink/migration.md), [XmsPageableForListCalls](members/XmsPageableForListCalls/migration.md), [CollectionObjectPropertiesNaming](members/CollectionObjectPropertiesNaming/migration.md), [evidence-details.md](evidence-details.md), [`runs/run-1/coverage.json`](runs/run-1/coverage.json), [`runs/run-1/manifest.json`](runs/run-1/manifest.json).
- **Validation:** 490/490 projects assessed with exhaustive pre-suppression reconciliation (`0` unmatched); rule enabled in ARM `all` and currently disabled (`false`) in `@azure-tools/typespec-azure-rulesets/resource-manager`.
- **Follow-ups:** PR [Azure/typespec-azure#6044](https://github.com/Azure/typespec-azure/pull/6044) consolidated a 4th Swagger check (`XmsPageableMustHaveCorrespondingResponse`), tracked separately.
