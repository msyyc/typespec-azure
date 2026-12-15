# DefinitionsPropertiesNamesCamelCase migration — Supporting Evidence

## Frozen Run Provenance

| Field | Value |
| --- | --- |
| Task ID | `definitions-properties-names-camel-case` |
| Swagger linter(s) | `DefinitionsPropertiesNamesCamelCase` |
| TypeSpec linter target(s) | `@azure-tools/typespec-azure-core/casing-style` |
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
| Swagger raw diagnostics | 614 |
| Swagger file-independent JSON paths | 568 |
| TypeSpec configured diagnostics | 206 |
| TypeSpec captured suppressed diagnostics | 4794 |
| TypeSpec suppression-inclusive total | 5000 |
| Swagger affected projects | 56 |
| TypeSpec suppression-inclusive projects | 242 |
| Same-project overlap (suppression-inclusive) | 56 |
| Swagger-only projects | 0 |
| TypeSpec-only projects | 186 |
| Projects with equal raw counts | 254 / 490 |
| Sum of Swagger-higher project excesses | 25 |
| Sum of TypeSpec-higher project excesses | 4411 |

## Detailed Causal Notes and Witnesses

- **Mixed-rule family breakdown of `@azure-tools/typespec-azure-core/casing-style` (`5,000` unfiltered):**
  - **Included (Property family):** `3,192` (`130` configured + `3062` suppressed) across `169` projects; overlaps `55 / 56` Swagger projects.
  - **Excluded (Non-property families):** `1,808` (`76` configured + `1732` suppressed): `Model` (`1,369`), `Operation` (`249`), `Interface` (`133`), `Namespace` (`57`).
- **Confirmed gap witness (`Microsoft.CognitiveServices/CognitiveServices`):** `models.tsp:844-851` declares `policyTarget` with `@encodedName("application/json", "policy_target")` and `policyTargetKind` with `@encodedName("application/json", "policy_target_kind")`. Swagger emits 26 snake_case property-casing errors while `casing-style` emits 0 Property diagnostics.

## Top Project Differences

| Project | Swagger raw | Swagger paths | TypeSpec configured | TypeSpec suppressed | TypeSpec total | Swagger - TypeSpec |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement` | 1 | 1 | 0 | 447 | 447 | -446 |
| `specification/policyinsights/resource-manager/Microsoft.PolicyInsights/PolicyInsights/PolicyInsightsApi` | 0 | 0 | 0 | 315 | 315 | -315 |
| `specification/recoveryservicessiterecovery/resource-manager/Microsoft.RecoveryServices/SiteRecovery` | 0 | 0 | 0 | 232 | 232 | -232 |
| `specification/network/resource-manager/Microsoft.Network/Network/Network` | 50 | 4 | 0 | 239 | 239 | -189 |
| `specification/datafactory/resource-manager/Microsoft.DataFactory/DataFactory` | 2 | 2 | 0 | 187 | 187 | -185 |
| `specification/compute/resource-manager/Microsoft.Compute/Compute/Compute` | 5 | 5 | 174 | 0 | 174 | -169 |
| `specification/recoveryservicesbackup/resource-manager/Microsoft.RecoveryServices/RecoveryServicesBackup` | 0 | 0 | 0 | 167 | 167 | -167 |
| `specification/containerservice/resource-manager/Microsoft.ContainerService/aks` | 23 | 23 | 0 | 162 | 162 | -139 |
| `specification/web/resource-manager/Microsoft.Web/AppService` | 94 | 94 | 0 | 208 | 208 | -114 |
| `specification/databoxedge/resource-manager/Microsoft.DataBoxEdge/DataBoxEdge` | 0 | 0 | 0 | 101 | 101 | -101 |
| `specification/machinelearningservices/resource-manager/Microsoft.MachineLearningServices/MachineLearningServices` | 1 | 1 | 0 | 99 | 99 | -98 |
| `specification/securityinsights/resource-manager/Microsoft.SecurityInsights/SecurityInsights` | 1 | 1 | 0 | 91 | 91 | -90 |
| `specification/azurestackhci/resource-manager/Microsoft.AzureStackHCI/StackHCIVM` | 1 | 1 | 0 | 72 | 72 | -71 |
| `specification/network/resource-manager/Microsoft.Network/Network/Vmss` | 0 | 0 | 0 | 59 | 59 | -59 |
| `specification/managednetworkfabric/resource-manager/Microsoft.ManagedNetworkFabric/ManagedNetworkFabric` | 0 | 0 | 0 | 56 | 56 | -56 |

_Showing top 15 of 236 differing projects; full 490-project breakdown is in [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json)._

## Replay and Recovery

1. Recover the immutable shared Swagger baseline descriptor at `msyyc/azure-rest-api-specs` commit `2c35e1f6a7139768b03234983ad201d8fefa4d0b` (`.lintdiff-baselines/swagger-arm-20261117-6eeeaa99/baseline.json`) and fetch its checksummed release asset `swagger-arm-20261117-6eeeaa99.tar.gz` via `shared_baseline.py fetch`.
2. Check out `Azure/azure-rest-api-specs` at `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc` (or `msyyc/azure-rest-api-specs` ref `evidence/shared-swagger-baseline-20261117-source`).
3. Build and pack the 20-package official Azure (`0.74.0`) + core (`1.18.1`) closure from `Azure/typespec-azure` commit `216ccf8e69c96faa956791399edc4fe648bd70d9` (core `c2b1bf62972de761df5aefe4337d611dc5e25c34`).
4. Run `native-coverage.ts` from `packages/typespec-lintdiff` (on `feat/native-coverage-batch-evidence` at `9355a41850`) with `--baseline-run <verified-baseline> --baseline-policy frozen-reference --scope source --native-mode target-only --capture-suppressed true`.
5. Raw per-project counts and member observations are preserved in [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json).
