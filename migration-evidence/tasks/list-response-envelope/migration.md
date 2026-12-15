# GetCollectionOnlyHasValueAndNextLink + XmsPageableForListCalls + CollectionObjectPropertiesNaming migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/list-response-envelope` is assessed against three consolidated ARM collection-response Swagger linter rules:

- [`GetCollectionOnlyHasValueAndNextLink`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/get-collection-only-has-value-and-next-link.md) — [member report](members/GetCollectionOnlyHasValueAndNextLink/migration.md)
- [`XmsPageableForListCalls`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/xms-pageable-for-list-calls.md) — [member report](members/XmsPageableForListCalls/migration.md)
- [`CollectionObjectPropertiesNaming`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/collection-object-properties-naming.md) — [member report](members/CollectionObjectPropertiesNaming/migration.md)

Original migration linter PRs: [Azure/typespec-azure#5358](https://github.com/Azure/typespec-azure/pull/5358), [Azure/typespec-azure#5379](https://github.com/Azure/typespec-azure/pull/5379), and [Azure/typespec-azure#5582](https://github.com/Azure/typespec-azure/pull/5582) (subsequently consolidated into `list-response-envelope` in [Azure/typespec-azure#6044](https://github.com/Azure/typespec-azure/pull/6044), which retired `list-operation-missing-pageable`).

## 2. Coverage

Assessed across all **490 / 490** frozen ARM TypeSpec projects in the shared Swagger baseline (`swagger-arm-20261117-6eeeaa99`; `0` failed or unassessed projects; rule enabled in ARM `all` and disabled in `@azure-tools/typespec-azure-rulesets/resource-manager`).
Reported diagnostics are individual occurrences with exhaustive pre-suppression capture across all 490 compiled programs: **`900` raw Swagger linter diagnostics** (`590` file-independent: `436` `GetCollectionOnlyHasValueAndNextLink` + `461` `XmsPageableForListCalls` + `3` `CollectionObjectPropertiesNaming`) versus **`612` TypeSpec linter diagnostics (`612` configured + `0` captured suppressed)**.

| Count | Swagger linter | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics | 900 | 612 |

**Analysis:** **Assessed coverage:** Across all 490 ARM projects, `list-response-envelope` matches **79 / 82 (96.3%)** of Swagger-firing projects (**473 / 490** projects match 1:1 in exact raw count), with `3` Swagger-only projects (`DataProtection` `15`, `RecoveryServicesBackup` `13`, `BatchPricingsAPI` `4`) and `3` TypeSpec-only projects (`Search` `5`, `AzureArcData` `4`, `Bulkactions` `4`). By message family, TypeSpec emits `322` exact `value`/`nextLink` envelope checks, `280` missing `@list` checks, `7` array-`value` checks, and `3` JSON-naming checks (`322 + 280 + 7 + 3 = 612`). The largest single count gap is `Network` multi-file Swagger emission (`340` raw -> `32` file-independent Swagger vs. `32` TypeSpec, `+308`). Exact cross-member equivalent-defect normalization remains unassessed. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Grouped Swagger counts below use file-independent `(project, rule, JSON path)` keys. Grouping preserves distinct checks and does not assert equivalent defects. Both columns retain section 2's inclusion and exhaustive pre-suppression policy.

| Difference (with evidence) | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | analysis |
| --- | --- | ---: | --- |
| Multi-file Swagger emission in `Network` ([details](evidence-details.md#top-differing-projects)) | 340 / 32 | 32 | `Network` repeats its `32` file-independent collection findings across multiple emitted Swagger files (`+308`), while TypeSpec matches all `32` exact findings 1:1. **Coverage status:** covered. **Proposed action:** none. |
| Three Swagger-only projects (`DataProtection`, `RecoveryServicesBackup`, `BatchPricingsAPI`) ([details](evidence-details.md#top-differing-projects)) | 32 / 30 | 0 | `DataProtection` (`15`), `RecoveryServicesBackup` (`13`), and `BatchPricingsAPI` (`4` raw / `2` file-indep; external JSON) are flagged by Swagger's path/response heuristics but not matched by `list-response-envelope` (`+32`). **Coverage status:** missing / external-JSON boundary (retain investigation). **Proposed action:** review custom non-standard list paths and external JSON boundary before expanding heuristics. |
| Other Swagger-higher overlapping projects (0 project(s)) ([details](evidence-details.md#top-differing-projects)) | 0 / 0 | 0 | Minor residual multi-file/cross-member overlap (none, total `+0`). **Coverage status:** covered at project level. **Proposed action:** none. |
| TypeSpec-higher projects (13 projects, incl. 3 TypeSpec-only) ([details](evidence-details.md#top-differing-projects)) | 211 / 211 | 263 | `PolicyInsightsApi` (`-17`), `ApiManagement` (`-10`), `Search` (`-5`), `AzureArcData` (`-4`), `Bulkactions` (`-4`), `DocumentDB` (`-4`), `AppService` (`-2`), and `6` smaller projects (`-52` total) reflect unprojected source declarations, template instantiations, and stricter TypeSpec collection-envelope checks. **Coverage status:** stricter TypeSpec / source-scope reporting. **Proposed action:** retain check (version projection tracked separately). |

**Raw-count reconciliation:** `900 - 612 = +288 = (+308 Network multi-file) + (+32 3 Swagger-only projects) + (-52 13 TypeSpec-higher projects) + 0` (unresolved). Directional per-project excesses are `+340` Swagger-higher and `-52` TypeSpec-higher.

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Require collection response models to contain only `value` and optional `nextLink` (`GetCollectionOnlyHasValueAndNextLink`) | Covered | Emits `322` envelope diagnostics across ARM projects; see [member report](members/GetCollectionOnlyHasValueAndNextLink/migration.md). |
| Require collection GET operations to declare `@list` / `x-ms-pageable` (`XmsPageableForListCalls`) | Covered | Emits `280` missing-`@list` diagnostics; retired standalone `list-operation-missing-pageable` consolidated into `list-response-envelope` in [#6044](https://github.com/Azure/typespec-azure/pull/6044). See [member report](members/XmsPageableForListCalls/migration.md). |
| Require `@list` collection responses to declare array-typed JSON-named `value` and `nextLink` (`CollectionObjectPropertiesNaming`) | Covered | Emits `7` array-`value` + `3` JSON-naming diagnostics; see [member report](members/CollectionObjectPropertiesNaming/migration.md). |
| Compliant `Azure.ResourceManager.ResourceListResult` and standard `@list` operations | Compliant | Verified across `405` zero-finding ARM projects and unit tests in `list-response-envelope.test.ts`. |
| Custom non-standard list paths / opaque external JSON (`DataProtection`, `RecoveryServicesBackup`, `BatchPricingsAPI`) | Partial / outside source boundary | `3` Swagger-only projects (`32` raw Swagger occurrences) remain unmatched by current TypeSpec collection heuristics. |

## NOTES

- **Inputs:** Fresh 490-project pre-suppression run at `Azure/typespec-azure` `main` @ `216ccf8e69c96faa956791399edc4fe648bd70d9` (`core` @ `c2b1bf62972de761df5aefe4337d611dc5e25c34`, post-[#6044](https://github.com/Azure/typespec-azure/pull/6044) consolidation of PRs [#5358](https://github.com/Azure/typespec-azure/pull/5358), [#5379](https://github.com/Azure/typespec-azure/pull/5379), [#5582](https://github.com/Azure/typespec-azure/pull/5582)), shared Swagger baseline `swagger-arm-20261117-6eeeaa99` (`msyyc/azure-rest-api-specs` `evidence/shared-swagger-baseline` @ `2c35e1f6a7139768b03234983ad201d8fefa4d0b`, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`), `--baseline-policy frozen-reference`.
- **Counting evidence:** [evidence-details.md](evidence-details.md), [coverage.md](runs/run-1/coverage.md), [coverage.json](runs/run-1/coverage.json), [manifest.json](runs/run-1/manifest.json), and member notes ([GetCollectionOnlyHasValueAndNextLink](members/GetCollectionOnlyHasValueAndNextLink/migration.md), [XmsPageableForListCalls](members/XmsPageableForListCalls/migration.md), [CollectionObjectPropertiesNaming](members/CollectionObjectPropertiesNaming/migration.md)).
- **Validation:** Consolidated rule and unit tests (`list-response-envelope.test.ts`) merged on `main` via [#5358](https://github.com/Azure/typespec-azure/pull/5358), [#5582](https://github.com/Azure/typespec-azure/pull/5582), and [#6044](https://github.com/Azure/typespec-azure/pull/6044); 490/490 frozen ARM projects compiled with 0 failures in [manifest.json](runs/run-1/manifest.json).
