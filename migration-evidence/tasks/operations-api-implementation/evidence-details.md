# OperationsAPIImplementation migration — Supporting Evidence

## Frozen Run Provenance

| Field | Value |
| --- | --- |
| Task ID | `operations-api-implementation` |
| Swagger linter(s) | `OperationsAPIImplementation` |
| TypeSpec linter target(s) | `@azure-tools/typespec-azure-resource-manager/missing-operations-endpoint` |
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
| Swagger raw diagnostics | 404 |
| Swagger file-independent JSON paths | 246 |
| TypeSpec configured diagnostics | 0 |
| TypeSpec captured suppressed diagnostics | 250 |
| TypeSpec suppression-inclusive total | 250 |
| Swagger affected projects | 246 |
| TypeSpec suppression-inclusive projects | 250 |
| Same-project overlap (suppression-inclusive) | 244 |
| Swagger-only projects | 2 |
| TypeSpec-only projects | 6 |
| Projects with equal raw counts | 481 / 490 |
| Sum of Swagger-higher project excesses | 160 |
| Sum of TypeSpec-higher project excesses | 6 |

## Detailed Causal Notes and Witnesses

- **2 Swagger-only projects (multi-file false positives):**
  - `Microsoft.Sql/SQL`: 141 emitted Swagger files flagged individually even though `SQL` defines `Azure.ResourceManager.Operations`.
  - `Microsoft.Network/Network/Network`: 18 emitted Swagger files flagged individually even though `Network` defines `Azure.ResourceManager.Operations`.
- **6 TypeSpec-only projects (hand-written custom `interface Operations` without `extends Azure.ResourceManager.Operations`, all suppressed in `main.tsp`):**
  - `Microsoft.DevHub/DeveloperHub` (`main.tsp:39`)
  - `Microsoft.DevTestLab/DevTestLabs` (`main.tsp:49`)
  - `Microsoft.Quota/Quota` (`main.tsp:45`)
  - `Microsoft.Capacity/Reservations/Reservations` (`main.tsp:35`)
  - `Microsoft.ResourceHealth/ResourceHealth` (`main.tsp:38`)
  - `Microsoft.ServiceFabric/ServiceFabricManagedClusters` (`main.tsp:37`)

## Top Project Differences

| Project | Swagger raw | Swagger paths | TypeSpec configured | TypeSpec suppressed | TypeSpec total | Swagger - TypeSpec |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `specification/sql/resource-manager/Microsoft.Sql/SQL` | 141 | 1 | 0 | 0 | 0 | +141 |
| `specification/network/resource-manager/Microsoft.Network/Network/Network` | 18 | 1 | 0 | 0 | 0 | +18 |
| `specification/developerhub/resource-manager/Microsoft.DevHub/DeveloperHub` | 0 | 0 | 0 | 1 | 1 | -1 |
| `specification/devtestlabs/resource-manager/Microsoft.DevTestLab/DevTestLabs` | 0 | 0 | 0 | 1 | 1 | -1 |
| `specification/quota/resource-manager/Microsoft.Quota/Quota` | 0 | 0 | 0 | 1 | 1 | -1 |
| `specification/reservations/resource-manager/Microsoft.Capacity/Reservations/Reservations` | 0 | 0 | 0 | 1 | 1 | -1 |
| `specification/resourcehealth/resource-manager/Microsoft.ResourceHealth/ResourceHealth` | 0 | 0 | 0 | 1 | 1 | -1 |
| `specification/security/resource-manager/Microsoft.Security/Security/BatchPricingsAPI` | 2 | 1 | 0 | 1 | 1 | +1 |
| `specification/servicefabricmanagedclusters/resource-manager/Microsoft.ServiceFabric/ServiceFabricManagedClusters` | 0 | 0 | 0 | 1 | 1 | -1 |

## Replay and Recovery

1. Recover the immutable shared Swagger baseline descriptor at `msyyc/azure-rest-api-specs` commit `2c35e1f6a7139768b03234983ad201d8fefa4d0b` (`.lintdiff-baselines/swagger-arm-20261117-6eeeaa99/baseline.json`) and fetch its checksummed release asset `swagger-arm-20261117-6eeeaa99.tar.gz` via `shared_baseline.py fetch`.
2. Check out `Azure/azure-rest-api-specs` at `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc` (or `msyyc/azure-rest-api-specs` ref `evidence/shared-swagger-baseline-20261117-source`).
3. Build and pack the 20-package official Azure (`0.74.0`) + core (`1.18.1`) closure from `Azure/typespec-azure` commit `216ccf8e69c96faa956791399edc4fe648bd70d9` (core `c2b1bf62972de761df5aefe4337d611dc5e25c34`).
4. Run `native-coverage.ts` from `packages/typespec-lintdiff` (on `feat/native-coverage-batch-evidence` at `9355a41850`) with `--baseline-run <verified-baseline> --baseline-policy frozen-reference --scope source --native-mode target-only --capture-suppressed true`.
5. Raw per-project counts and member observations are preserved in [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json).
