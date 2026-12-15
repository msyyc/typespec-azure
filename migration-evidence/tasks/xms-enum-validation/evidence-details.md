# XmsEnumValidation migration — Supporting Evidence

## Frozen Run Provenance

| Field | Value |
| --- | --- |
| Task ID | `xms-enum-validation` |
| Swagger linter(s) | `XmsEnumValidation` |
| TypeSpec linter target(s) | `@azure-tools/typespec-azure-core/no-enum`, `@azure-tools/typespec-azure-core/no-closed-literal-union` |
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
| Swagger raw diagnostics | 1 |
| Swagger file-independent JSON paths | 1 |
| TypeSpec configured diagnostics | 0 |
| TypeSpec captured suppressed diagnostics | 551 |
| TypeSpec suppression-inclusive total | 551 |
| Swagger affected projects | 1 |
| TypeSpec suppression-inclusive projects | 105 |
| Same-project overlap (suppression-inclusive) | 1 |
| Swagger-only projects | 0 |
| TypeSpec-only projects | 104 |
| Projects with equal raw counts | 385 / 490 |
| Sum of Swagger-higher project excesses | 0 |
| Sum of TypeSpec-higher project excesses | 550 |

## Detailed Causal Notes and Witnesses

- **The single Swagger finding (`Microsoft.SecurityInsights/SecurityInsights`):**
  - Swagger path: `definitions.Availability.properties.status` -> `{"type": "number", "description": "The connector Availability Status", "enum": [1]}` (no `x-ms-enum`).
  - TypeSpec source: `specification/securityinsights/resource-manager/Microsoft.SecurityInsights/SecurityInsights/models.tsp:13346` (`status?: 1;`).
  - The 5 TypeSpec findings in `SecurityInsights` are all `no-enum` warnings on unrelated `enum` declarations (`models.tsp:3656, 3682, 3713, 3744`, etc.) — demonstrating why project overlap (`1/1`) alone cannot prove defect correspondence.
- **Per-rule breakdown:** `@azure-tools/typespec-azure-core/no-enum` = `536` suppressed (`0` configured); `@azure-tools/typespec-azure-core/no-closed-literal-union` = `15` suppressed (`0` configured).

## Top Project Differences

| Project | Swagger raw | Swagger paths | TypeSpec configured | TypeSpec suppressed | TypeSpec total | Swagger - TypeSpec |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `specification/web/resource-manager/Microsoft.Web/AppService` | 0 | 0 | 0 | 65 | 65 | -65 |
| `specification/batch/resource-manager/Microsoft.Batch/Batch` | 0 | 0 | 0 | 43 | 43 | -43 |
| `specification/sql/resource-manager/Microsoft.Sql/SQL` | 0 | 0 | 0 | 41 | 41 | -41 |
| `specification/databox/resource-manager/Microsoft.DataBox/DataBox` | 0 | 0 | 0 | 26 | 26 | -26 |
| `specification/compute/resource-manager/Microsoft.Compute/Compute/Compute` | 0 | 0 | 0 | 19 | 19 | -19 |
| `specification/storage/resource-manager/Microsoft.Storage/Storage` | 0 | 0 | 0 | 17 | 17 | -17 |
| `specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement` | 0 | 0 | 0 | 14 | 14 | -14 |
| `specification/azurearcdata/resource-manager/Microsoft.AzureArcData/AzureArcData` | 0 | 0 | 0 | 12 | 12 | -12 |
| `specification/eventhub/resource-manager/Microsoft.EventHub/Eventhub` | 0 | 0 | 0 | 12 | 12 | -12 |
| `specification/keyvault/resource-manager/Microsoft.KeyVault/KeyVault` | 0 | 0 | 0 | 10 | 10 | -10 |
| `specification/servicebus/resource-manager/Microsoft.ServiceBus/ServiceBus` | 0 | 0 | 0 | 10 | 10 | -10 |
| `specification/network/resource-manager/Microsoft.Network/Network/Network` | 0 | 0 | 0 | 9 | 9 | -9 |
| `specification/cdn/resource-manager/Microsoft.Cdn/Cdn` | 0 | 0 | 0 | 8 | 8 | -8 |
| `specification/certificateregistration/resource-manager/Microsoft.CertificateRegistration/CertificateRegistration` | 0 | 0 | 0 | 8 | 8 | -8 |
| `specification/monitor/resource-manager/Microsoft.Insights/Insights/AutoScaleApi` | 0 | 0 | 0 | 8 | 8 | -8 |

_Showing top 15 of 105 differing projects; full 490-project breakdown is in [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json)._

## Replay and Recovery

1. Recover the immutable shared Swagger baseline descriptor at `msyyc/azure-rest-api-specs` commit `2c35e1f6a7139768b03234983ad201d8fefa4d0b` (`.lintdiff-baselines/swagger-arm-20261117-6eeeaa99/baseline.json`) and fetch its checksummed release asset `swagger-arm-20261117-6eeeaa99.tar.gz` via `shared_baseline.py fetch`.
2. Check out `Azure/azure-rest-api-specs` at `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc` (or `msyyc/azure-rest-api-specs` ref `evidence/shared-swagger-baseline-20261117-source`).
3. Build and pack the 20-package official Azure (`0.74.0`) + core (`1.18.1`) closure from `Azure/typespec-azure` commit `216ccf8e69c96faa956791399edc4fe648bd70d9` (core `c2b1bf62972de761df5aefe4337d611dc5e25c34`).
4. Run `native-coverage.ts` from `packages/typespec-lintdiff` (on `feat/native-coverage-batch-evidence` at `9355a41850`) with `--baseline-run <verified-baseline> --baseline-policy frozen-reference --scope source --native-mode target-only --capture-suppressed true`.
5. Raw per-project counts and member observations are preserved in [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json).
