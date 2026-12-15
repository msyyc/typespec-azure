# XMSSecretInResponse migration — Supporting Evidence

## Frozen Run Provenance

| Field | Value |
| --- | --- |
| Task ID | `xms-secret-in-response` |
| Swagger linter(s) | `XMSSecretInResponse` |
| TypeSpec linter target(s) | `@azure-tools/typespec-azure-resource-manager/secret-prop` |
| Candidate commit (`Azure/typespec-azure:main`) | `216ccf8e69c96faa956791399edc4fe648bd70d9` |
| Core submodule commit | `c2b1bf62972de761df5aefe4337d611dc5e25c34` |
| Frozen specs commit (`Azure/azure-rest-api-specs`) | `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc` |
| Specs preservation ref (`msyyc/azure-rest-api-specs`) | `evidence/shared-swagger-baseline-20261117-source` |
| Shared Swagger baseline ID | `swagger-arm-20261117-6eeeaa99` |
| Baseline discovery metadata commit | `2c35e1f6a7139768b03234983ad201d8fefa4d0b` |
| Baseline content identity | `7eebd1aed4f40d8305c29be3ecbf6b4ee4585db2f4b3b1b4fe5c800fac7583d8` |
| Baseline reuse policy | `frozen-reference` (Swagger reused without regeneration) |
| Execution mode | Single-pass `--batch-manifest`, `--scope source`, `--native-mode target-only`, `--capture-suppressed true` |
| Tooling branch / commit | `Azure/typespec-azure:feat/native-coverage-batch-evidence` (`9355a41850`) |
| Assessed projects | `490 / 490` (`0` unassessed, `0` compile failures) |

## Quantitative Summary (Suppression-Inclusive)

| Metric | Value |
| --- | ---: |
| Swagger raw diagnostics | 1496 |
| Swagger file-independent JSON paths | 496 |
| TypeSpec configured diagnostics | 0 |
| TypeSpec captured suppressed diagnostics | 445 |
| TypeSpec suppression-inclusive total | 445 |
| Swagger affected projects | 104 |
| TypeSpec suppression-inclusive projects | 118 |
| Same-project overlap (suppression-inclusive) | 93 |
| Swagger-only projects | 11 |
| TypeSpec-only projects | 25 |
| Projects with equal raw counts | 409 / 490 |
| Sum of Swagger-higher project excesses | 1120 |
| Sum of TypeSpec-higher project excesses | 69 |

## Detailed Causal Notes and Witnesses

- **All 11 Swagger-only projects (14 raw Swagger diagnostics):**
  - Input-only request models (`UsageFlags.Output === false`): `Automation` (`SourceControlSecurityTokenProperties.accessToken/refreshToken`), `AzureResilienceManagement` (`ServiceGroupTenantParameters.skipToken`), `KubernetesConfiguration/fluxConfigurations` (`BucketDefinition.accessKey`, `BucketPatchDefinition.accessKey`), `ResourceGraph/ResourceChanges` (`ResourceChangesRequestParameters.$skipToken`), `ResourceGraph/ResourceHistory` (`ResourcesHistoryRequestOptions.$skipToken`).
  - Shared `CommonModels.tsp:120` `MigrationGuidelineContext.contextKey` (6 projects): `Migrate/AKSAssessments`, `AvsAssessments`, `HeterogenousAssessments`, `MachineAssessments`, `WebAppAssessments`, `WebAppCompoundAssessments`.
- **Key TypeSpec-only cause (25 projects):** TypeSpec flags bare `key` (54 total findings) on models with >2 properties (e.g., `AIGatewayAlias.tsp:62`, `AppConfiguration/models.tsp:882,1075`, `CognitiveServices/models.tsp:2921`), which Swagger skips due to `!lowerName.startsWith(keyword)`.

## Top Project Differences

| Project | Swagger raw | Swagger paths | TypeSpec configured | TypeSpec suppressed | TypeSpec total | Swagger - TypeSpec |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `specification/sql/resource-manager/Microsoft.Sql/SQL` | 800 | 30 | 0 | 15 | 15 | +785 |
| `specification/network/resource-manager/Microsoft.Network/Network/Network` | 267 | 37 | 0 | 21 | 21 | +246 |
| `specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement` | 19 | 19 | 0 | 6 | 6 | +13 |
| `specification/iotoperations/resource-manager/Microsoft.IoTOperations/IoTOperations` | 1 | 1 | 0 | 12 | 12 | -11 |
| `specification/botservice/resource-manager/Microsoft.BotService/BotService` | 18 | 18 | 0 | 9 | 9 | +9 |
| `specification/web/resource-manager/Microsoft.Web/AppService` | 34 | 34 | 0 | 27 | 27 | +7 |
| `specification/certificateregistration/resource-manager/Microsoft.CertificateRegistration/CertificateRegistration` | 4 | 4 | 0 | 1 | 1 | +3 |
| `specification/compute/resource-manager/Microsoft.Compute/Compute/Compute` | 5 | 5 | 0 | 2 | 2 | +3 |
| `specification/containerregistry/resource-manager/Microsoft.ContainerRegistry/RegistryTasks` | 9 | 9 | 0 | 6 | 6 | +3 |
| `specification/containerservice/resource-manager/Microsoft.ContainerService/fleet` | 0 | 0 | 0 | 3 | 3 | -3 |
| `specification/datamigration/resource-manager/Microsoft.DataMigration/DataMigration` | 2 | 2 | 0 | 5 | 5 | -3 |
| `specification/devtestlabs/resource-manager/Microsoft.DevTestLab/DevTestLabs` | 6 | 6 | 0 | 3 | 3 | +3 |
| `specification/eventgrid/resource-manager/Microsoft.EventGrid/EventGrid` | 0 | 0 | 0 | 3 | 3 | -3 |
| `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/CloudFunction` | 1 | 1 | 0 | 4 | 4 | -3 |
| `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/ContainerClusters` | 2 | 2 | 0 | 5 | 5 | -3 |

_Showing top 15 of 81 differing projects; full 490-project breakdown is in [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json)._

## Replay and Recovery

1. Recover the immutable shared Swagger baseline descriptor at `msyyc/azure-rest-api-specs` commit `2c35e1f6a7139768b03234983ad201d8fefa4d0b` (`.lintdiff-baselines/swagger-arm-20261117-6eeeaa99/baseline.json`) and fetch its checksummed release asset `swagger-arm-20261117-6eeeaa99.tar.gz` via `shared_baseline.py fetch`.
2. Check out `Azure/azure-rest-api-specs` at `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc` (or `msyyc/azure-rest-api-specs` ref `evidence/shared-swagger-baseline-20261117-source`).
3. Build and pack the 20-package official Azure (`0.74.0`) + core (`1.18.1`) closure from `Azure/typespec-azure` commit `216ccf8e69c96faa956791399edc4fe648bd70d9` (core `c2b1bf62972de761df5aefe4337d611dc5e25c34`).
4. Run `native-coverage.ts` from `packages/typespec-lintdiff` (on `feat/native-coverage-batch-evidence` at `9355a41850`) with `--baseline-run <verified-baseline> --baseline-policy frozen-reference --scope source --native-mode target-only --capture-suppressed true`.
5. Raw per-project counts and member observations are preserved in [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json).
