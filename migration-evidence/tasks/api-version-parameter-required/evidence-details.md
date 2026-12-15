# ApiVersionParameterRequired migration — Supporting Evidence

## Frozen Run Provenance

| Field | Value |
| --- | --- |
| Task ID | `api-version-parameter-required` |
| Swagger linter(s) | `ApiVersionParameterRequired` |
| TypeSpec linter target(s) | `@azure-tools/typespec-azure-core/operation-missing-api-version`, `@azure-tools/typespec-azure-resource-manager/use-api-version` |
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
| Swagger raw diagnostics | 0 |
| Swagger file-independent JSON paths | 0 |
| TypeSpec configured diagnostics | 0 |
| TypeSpec captured suppressed diagnostics | 32 |
| TypeSpec suppression-inclusive total | 32 |
| Swagger affected projects | 0 |
| TypeSpec suppression-inclusive projects | 6 |
| Same-project overlap (suppression-inclusive) | 0 |
| Swagger-only projects | 0 |
| TypeSpec-only projects | 6 |
| Projects with equal raw counts | 484 / 490 |
| Sum of Swagger-higher project excesses | 0 |
| Sum of TypeSpec-higher project excesses | 32 |

## Detailed Causal Notes and Witnesses

- **Rule split on `main`:** `@azure-tools/typespec-azure-resource-manager/arm-resource-operation` (`core-operations.ts`) was replaced by `@azure-tools/typespec-azure-resource-manager/use-api-version`, whose documentation explicitly maps to `ApiVersionParameterRequired`.
- **Per-rule breakdown:** `use-api-version` emitted 31 captured suppressed warnings (0 configured); `operation-missing-api-version` emitted 1 captured suppressed warning (0 configured).
- **Affected projects (all 6 TypeSpec-only, all suppressed):**
  - `Microsoft.Resources/resources` (10 findings in `GenericResource.tsp`)
  - `Microsoft.KeyVault/KeyVault` (9 findings in `back-compatible.tsp`)
  - `Microsoft.SignalRService/SignalRService` (6 findings in `client.tsp`)
  - `Microsoft.Authorization/policy` (4 findings in `client.tsp`)
  - `Microsoft.CostManagement/CostManagement` (2 findings in `client.tsp`)
  - `Microsoft.Storage/Storage` (1 finding in `client.tsp`)

## Top Project Differences

| Project | Swagger raw | Swagger paths | TypeSpec configured | TypeSpec suppressed | TypeSpec total | Swagger - TypeSpec |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `specification/resources/resource-manager/Microsoft.Resources/resources` | 0 | 0 | 0 | 10 | 10 | -10 |
| `specification/keyvault/resource-manager/Microsoft.KeyVault/KeyVault` | 0 | 0 | 0 | 9 | 9 | -9 |
| `specification/signalr/resource-manager/Microsoft.SignalRService/SignalRService` | 0 | 0 | 0 | 6 | 6 | -6 |
| `specification/resources/resource-manager/Microsoft.Authorization/policy` | 0 | 0 | 0 | 4 | 4 | -4 |
| `specification/cost-management/resource-manager/Microsoft.CostManagement/CostManagement` | 0 | 0 | 0 | 2 | 2 | -2 |
| `specification/storage/resource-manager/Microsoft.Storage/Storage` | 0 | 0 | 0 | 1 | 1 | -1 |

## Replay and Recovery

1. Recover the immutable shared Swagger baseline descriptor at `msyyc/azure-rest-api-specs` commit `2c35e1f6a7139768b03234983ad201d8fefa4d0b` (`.lintdiff-baselines/swagger-arm-20261117-6eeeaa99/baseline.json`) and fetch its checksummed release asset `swagger-arm-20261117-6eeeaa99.tar.gz` via `shared_baseline.py fetch`.
2. Check out `Azure/azure-rest-api-specs` at `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc` (or `msyyc/azure-rest-api-specs` ref `evidence/shared-swagger-baseline-20261117-source`).
3. Build and pack the 20-package official Azure (`0.74.0`) + core (`1.18.1`) closure from `Azure/typespec-azure` commit `216ccf8e69c96faa956791399edc4fe648bd70d9` (core `c2b1bf62972de761df5aefe4337d611dc5e25c34`).
4. Run `native-coverage.ts` from `packages/typespec-lintdiff` (on `feat/native-coverage-batch-evidence` at `9355a41850`) with `--baseline-run <verified-baseline> --baseline-policy frozen-reference --scope source --native-mode target-only --capture-suppressed true`.
5. Raw per-project counts and member observations are preserved in [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json).
