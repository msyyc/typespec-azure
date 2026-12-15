# AvoidAdditionalProperties migration — Supporting Evidence

## Frozen Run Provenance

| Field | Value |
| --- | --- |
| Task ID | `avoid-additional-properties` |
| Swagger linter(s) | `AvoidAdditionalProperties` |
| TypeSpec linter target(s) | `@azure-tools/typespec-azure-resource-manager/arm-no-record` |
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
| Swagger raw diagnostics | 1535 |
| Swagger file-independent JSON paths | 1121 |
| TypeSpec configured diagnostics | 0 |
| TypeSpec captured suppressed diagnostics | 1755 |
| TypeSpec suppression-inclusive total | 1755 |
| Swagger affected projects | 275 |
| TypeSpec suppression-inclusive projects | 363 |
| Same-project overlap (suppression-inclusive) | 266 |
| Swagger-only projects | 9 |
| TypeSpec-only projects | 97 |
| Projects with equal raw counts | 265 / 490 |
| Sum of Swagger-higher project excesses | 533 |
| Sum of TypeSpec-higher project excesses | 753 |

## Detailed Causal Notes and Witnesses

- **All 9 Swagger-only projects (21 raw Swagger diagnostics, 0 TypeSpec diagnostics):**
  1. `Microsoft.AzureDataTransfer/AzureDataTransfer` (3): `models.tsp:868` `model InternalMetadataProperties { ...Record<unknown>; }` (spread populates `model.indexer`, not `baseModel`/`sourceModel`).
  2. `Microsoft.Chaos/Chaos` (1): `definitions.Target.properties.properties` (`additionalProperties: {}`).
  3. `Microsoft.KubernetesConfiguration/extensions` (6): `models.tsp:160,167` `configurationSettings?: Record<string> | null` — even carries `#suppress "@azure-tools/typespec-azure-resource-manager/arm-no-record"` that never fired.
  4. `Microsoft.KubernetesConfiguration/operations` (1): `OperationStatusResult.properties.properties` (`additionalProperties: { type: "string" }`).
  5. `Microsoft.PolicyInsights/PolicyInsights/PolicyInsightsApi` (5): `models.tsp:634` `model ComponentEventDetails { ...Record<unknown>; }`.
  6. `Microsoft.ResourceGraph/ResourceGraph/ResourceChanges` (1): `ResourceGraphCommon.ErrorDetails` (shared common model using `...Record<unknown>`).
  7. `Microsoft.ResourceGraph/ResourceGraph/ResourceGraphApi` (1): `ResourceGraphCommon.ErrorDetails`.
  8. `Microsoft.ResourceGraph/ResourceGraph/ResourceHistory` (2): `ResourceGraphCommon.ErrorDetails` and `ResourcesHistoryResult`.
  9. `Microsoft.Resources/resourceValidator` (1): `ResourceValidationRequestResource` (`additionalProperties: {}`).
- **Proposed follow-up action (not applied in this evidence-only run):** Update `packages/typespec-azure-resource-manager/src/rules/arm-no-record.ts` to also inspect `model.indexer` (excluding `Record` itself) and union variants inside `modelProperty`.

## Top Project Differences

| Project | Swagger raw | Swagger paths | TypeSpec configured | TypeSpec suppressed | TypeSpec total | Swagger - TypeSpec |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `specification/sql/resource-manager/Microsoft.Sql/SQL` | 341 | 11 | 0 | 26 | 26 | +315 |
| `specification/network/resource-manager/Microsoft.Network/Network/Network` | 94 | 11 | 0 | 27 | 27 | +67 |
| `specification/datafactory/resource-manager/Microsoft.DataFactory/DataFactory` | 121 | 121 | 0 | 60 | 60 | +61 |
| `specification/machinelearningservices/resource-manager/Microsoft.MachineLearningServices/MachineLearningServices` | 78 | 78 | 0 | 37 | 37 | +41 |
| `specification/billing/resource-manager/Microsoft.Billing/Billing` | 2 | 2 | 0 | 38 | 38 | -36 |
| `specification/recoveryservicesbackup/resource-manager/Microsoft.RecoveryServices/RecoveryServicesBackup` | 22 | 22 | 0 | 48 | 48 | -26 |
| `specification/cosmos-db/resource-manager/Microsoft.DocumentDB/DocumentDB` | 5 | 5 | 0 | 27 | 27 | -22 |
| `specification/migrate/resource-manager/Microsoft.OffAzure/OffAzure` | 2 | 2 | 0 | 23 | 23 | -21 |
| `specification/keyvault/resource-manager/Microsoft.KeyVault/KeyVault` | 0 | 0 | 0 | 17 | 17 | -17 |
| `specification/automation/resource-manager/Microsoft.Automation/Automation` | 24 | 24 | 0 | 38 | 38 | -14 |
| `specification/compute/resource-manager/Microsoft.Compute/Bulkactions` | 3 | 3 | 0 | 17 | 17 | -14 |
| `specification/portalservices/resource-manager/Microsoft.PortalServices/extensions` | 4 | 4 | 0 | 18 | 18 | -14 |
| `specification/batch/resource-manager/Microsoft.Batch/Batch` | 0 | 0 | 0 | 13 | 13 | -13 |
| `specification/eventgrid/resource-manager/Microsoft.EventGrid/EventGrid` | 2 | 2 | 0 | 15 | 15 | -13 |
| `specification/devcenter/resource-manager/Microsoft.DevCenter/DevCenter` | 5 | 5 | 0 | 17 | 17 | -12 |

_Showing top 15 of 225 differing projects; full 490-project breakdown is in [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json)._

## Replay and Recovery

1. Recover the immutable shared Swagger baseline descriptor at `msyyc/azure-rest-api-specs` commit `2c35e1f6a7139768b03234983ad201d8fefa4d0b` (`.lintdiff-baselines/swagger-arm-20261117-6eeeaa99/baseline.json`) and fetch its checksummed release asset `swagger-arm-20261117-6eeeaa99.tar.gz` via `shared_baseline.py fetch`.
2. Check out `Azure/azure-rest-api-specs` at `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc` (or `msyyc/azure-rest-api-specs` ref `evidence/shared-swagger-baseline-20261117-source`).
3. Build and pack the 20-package official Azure (`0.74.0`) + core (`1.18.1`) closure from `Azure/typespec-azure` commit `216ccf8e69c96faa956791399edc4fe648bd70d9` (core `c2b1bf62972de761df5aefe4337d611dc5e25c34`).
4. Run `native-coverage.ts` from `packages/typespec-lintdiff` (on `feat/native-coverage-batch-evidence` at `9355a41850`) with `--baseline-run <verified-baseline> --baseline-policy frozen-reference --scope source --native-mode target-only --capture-suppressed true`.
5. Raw per-project counts and member observations are preserved in [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json).
