# ResponseSchemaSpecifiedForSuccessStatusCode migration — Supporting Evidence

**Historical only:** these source216ccf/corec2b/compiler1.18.1 totals are not the current PR6489 assessment. See the [current actual PUT200/201 slice and broader first404 defect](report-refresh-assessment.md), [sealed packet](runs/refresh-20261228-pr6489/manifest.json) and complete exclusions. The current mapped slice is nine, not the whole66 default family or all379 owner warnings.

## Frozen Run Provenance

| Field                                                 | Value                                                                                              |
| ----------------------------------------------------- | -------------------------------------------------------------------------------------------------- |
| Task ID                                               | `response-schema-specified-for-success-status-code`                                                |
| Swagger linter                                        | `ResponseSchemaSpecifiedForSuccessStatusCode`                                                      |
| TypeSpec linter target                                | `@azure-tools/typespec-azure-resource-manager/no-response-body` (`default` non-empty `2xx` family) |
| Candidate commit (`Azure/typespec-azure:main`)        | `216ccf8e69c96faa956791399edc4fe648bd70d9`                                                         |
| Core submodule commit                                 | `c2b1bf62972de761df5aefe4337d611dc5e25c34`                                                         |
| Frozen specs commit (`Azure/azure-rest-api-specs`)    | `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`                                                         |
| Specs preservation ref (`msyyc/azure-rest-api-specs`) | `evidence/shared-swagger-baseline-20261117-source`                                                 |
| Shared Swagger baseline ID                            | `swagger-arm-20261117-6eeeaa99`                                                                    |
| Baseline discovery metadata commit                    | `2c35e1f6a7139768b03234983ad201d8fefa4d0b`                                                         |
| Baseline content identity                             | `7eebd1aed4f40d8305c29be3ecbf6b4ee4585db2f4b3b1b4fe5c800fac7583d8`                                 |
| Baseline reuse policy                                 | `frozen-reference` (Swagger reused without regeneration)                                           |
| Execution mode                                        | `--scope source`, `--native-mode target-only`, `--capture-suppressed true`                         |
| Tooling branch / commit                               | `Azure/typespec-azure:feat/native-coverage-batch-evidence` (`9355a41850`)                          |
| Assessed projects                                     | `490 / 490` (`0` unassessed, `0` compile failures)                                                 |

## Mixed-Rule Family Accounting (`no-response-body`)

| Message Family                                     | Configured | Captured Suppressed |   Total | Scope Disposition                                                                    |
| -------------------------------------------------- | ---------: | ------------------: | ------: | ------------------------------------------------------------------------------------ |
| `default` (non-empty `2xx` other than `202`/`204`) |          0 |                  66 |      66 | **Included** (maps to `ResponseSchemaSpecifiedForSuccessStatusCode`)                 |
| `shouldBeEmpty202`                                 |          0 |                 260 |     260 | Excluded (empty-body policy)                                                         |
| `shouldBeEmpty200` (DELETE `200`)                  |          0 |                  41 |      41 | Excluded (covered by `DeleteResponseBodyEmpty`)                                      |
| `shouldBeEmpty204`                                 |          0 |                  12 |      12 | Excluded (covered by `DeleteResponseBodyEmpty` / `DeleteResponseCodes`)              |
| **Unfiltered total**                               |      **0** |             **379** | **379** | Retained in [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json) |

## Detailed Causal Notes and Witnesses

### All 6 Swagger-Affected Projects (100% Overlap, 9/9 Unique PUT Operations Matched 1:1)

| Project                                             | Swagger Raw / Unique PUTs | TypeSpec `default` (PUT match + other verbs) | Exact Witnesses                                                                                                                                                         |
| --------------------------------------------------- | ------------------------: | -------------------------------------------: | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `Microsoft.Automation/Automation`                   |                     1 / 1 |                                  1 (`1 + 0`) | `DscNodeConfiguration.tsp:45` (`nodeConfigurations.put`)                                                                                                                |
| `Microsoft.HDInsight/HDInsight`                     |                     4 / 4 |                                  4 (`4 + 0`) | `routes.tsp:161, 201, 241, 279` (`extensions/*.put`)                                                                                                                    |
| `Microsoft.Marketplace/Marketplace`                 |                     1 / 1 |                                  1 (`1 + 0`) | `PrivateStore.tsp:43` (`privateStores.put`)                                                                                                                             |
| `Microsoft.Network/Network/Network`                 |                    15 / 1 |                                  1 (`1 + 0`) | `SwapResource.tsp:129` (`cloudServiceSlots/{singletonResource}.put`, repeated across 15 Swagger files)                                                                  |
| `Microsoft.RecoveryServices/RecoveryServicesBackup` |                     1 / 1 |                                  3 (`1 + 2`) | PUT match: `BackupResourceEncryptionConfigExtendedResource.tsp:74`; extra non-PUT: `JobResource.tsp:117` (`@get`), `routes.tsp:486`                                     |
| `Microsoft.Sql/SQL`                                 |                     1 / 1 |                                  6 (`1 + 5`) | PUT match: `MaintenanceWindows.tsp:57`; extra non-PUT: `Database.tsp:464,512` (`@patch`), `ImportExportExtensionsOperationResult.tsp:40`, `ManagedDatabase.tsp:284,336` |

### All 12 TypeSpec-Only `default`-Family Projects (50 Findings — Non-`PUT` Verbs & `client.tsp`)

- `Microsoft.Web/AppService` (28, e.g., `Site.tsp:610` `@delete`), `Microsoft.EventGrid/EventGrid` (6, e.g., `Channel.tsp:47` `@patch`), `Microsoft.DocumentDB/DocumentDB` (4, `client.tsp`), `Microsoft.ApiManagement/ApiManagement` (2, `client.tsp:228`, `routes.tsp:198`), `Microsoft.GuestConfiguration/Assignments` (2, `client.tsp`), `Microsoft.Search/Search` (2, `SharedPrivateLinkResource.tsp:83`, `client.tsp:703`), `Microsoft.Kusto/Kusto` (1, `routes.tsp:90` `@get`), `Microsoft.Maps/Maps` (1, `routes.tsp:25`), `Microsoft.PowerPlatform/PowerPlatform` (1, `client.tsp:93`), `Microsoft.Security/Security/OperationsAPI` (1, `routes.tsp:27`), `Microsoft.ServiceFabric/ServiceFabricManagedClusters` (1, `Operations.tsp:23`), `Microsoft.StorageCache/StorageCache` (1, `Cache.tsp:240`).

## Replay and Recovery

1. Recover the immutable shared Swagger baseline `swagger-arm-20261117-6eeeaa99` from `msyyc/azure-rest-api-specs` commit `2c35e1f6a7139768b03234983ad201d8fefa4d0b` via `shared_baseline.py fetch`.
2. Check out `Azure/azure-rest-api-specs` at `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc` and pack the 20-package official Azure (`0.74.0`) + core (`1.18.1`) closure from `Azure/typespec-azure` commit `216ccf8e69c96faa956791399edc4fe648bd70d9` (core `c2b1bf62972de761df5aefe4337d611dc5e25c34`).
3. Run `native-coverage.ts` (`feat/native-coverage-batch-evidence` at `9355a41850`) with `--validator-rule ResponseSchemaSpecifiedForSuccessStatusCode --tsp-rule @azure-tools/typespec-azure-resource-manager/no-response-body --baseline-run <verified-baseline> --baseline-policy frozen-reference --scope source --native-mode target-only --capture-suppressed true`.
