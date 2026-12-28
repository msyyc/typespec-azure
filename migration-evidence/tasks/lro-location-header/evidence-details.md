# LroLocationHeader migration — Supporting Evidence

**Historical scope only:** this retained source216ccf/corec2b/compiler1.18.1 evidence is not the current PR6485 assessment. Its configured/suppressed partition differs from the old main report. See the [current source903e34 assessment](report-refresh-assessment.md) and [sealed run](runs/refresh-20261228-pr6485/manifest.json); do not use the old 168 total as isolated code-delta evidence.

## Frozen Run Provenance

| Field                                                 | Value                                                                                                      |
| ----------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| Task ID                                               | `lro-location-header`                                                                                      |
| Swagger linter(s)                                     | `LroLocationHeader`                                                                                        |
| TypeSpec linter target(s)                             | `@azure-tools/typespec-azure-resource-manager/lro-location-header`                                         |
| Candidate commit (`Azure/typespec-azure:main`)        | `216ccf8e69c96faa956791399edc4fe648bd70d9`                                                                 |
| Core submodule commit                                 | `c2b1bf62972de761df5aefe4337d611dc5e25c34`                                                                 |
| Frozen specs commit (`Azure/azure-rest-api-specs`)    | `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`                                                                 |
| Specs preservation ref (`msyyc/azure-rest-api-specs`) | `evidence/shared-swagger-baseline-20261117-source`                                                         |
| Shared Swagger baseline ID                            | `swagger-arm-20261117-6eeeaa99`                                                                            |
| Baseline discovery metadata commit                    | `2c35e1f6a7139768b03234983ad201d8fefa4d0b`                                                                 |
| Baseline content identity                             | `7eebd1aed4f40d8305c29be3ecbf6b4ee4585db2f4b3b1b4fe5c800fac7583d8`                                         |
| Baseline reuse policy                                 | `frozen-reference` (Swagger reused without regeneration)                                                   |
| Execution mode                                        | Single-pass `--batch-manifest`, `--scope source`, `--native-mode target-only`, `--capture-suppressed true` |
| Tooling branch / commit                               | `Azure/typespec-azure:feat/native-coverage-batch-evidence` (`9355a41850`)                                  |
| Assessed projects                                     | `490 / 490` (`0` unassessed, `0` compile failures)                                                         |

## Quantitative Summary (Suppression-Inclusive)

| Metric                                       |     Value |
| -------------------------------------------- | --------: |
| Swagger raw diagnostics                      |       235 |
| Swagger file-independent JSON paths          |       156 |
| TypeSpec configured diagnostics              |         2 |
| TypeSpec captured suppressed diagnostics     |       166 |
| TypeSpec suppression-inclusive total         |       168 |
| Swagger affected projects                    |        47 |
| TypeSpec suppression-inclusive projects      |        48 |
| Same-project overlap (suppression-inclusive) |        47 |
| Swagger-only projects                        |         0 |
| TypeSpec-only projects                       |         1 |
| Projects with equal raw counts               | 483 / 490 |
| Sum of Swagger-higher project excesses       |        78 |
| Sum of TypeSpec-higher project excesses      |        11 |

## Detailed Causal Notes and Witnesses

- **Zero Swagger-only projects:** All 47 Swagger-affected projects are matched by TypeSpec `lro-location-header` (41 with identical raw counts).
- **Network multi-file duplication (`91` raw / `12` unique paths vs `13` TypeSpec):** `expressRoute.json` (14), `networkGateway.json` (13), `virtualWan.json` (12), `applicationGateway.json` (8), `loadBalancer.json` (8), `networkWatcher.json` (8), `serviceGateway.json` (8), `virtualNetwork.json` (8), `virtualNetworkAppliance.json` (8), `networkSecurityPerimeter.json` (3), plus 1 additional file (1).
- **Kusto TypeSpec-only witness:** `specification/azure-kusto/resource-manager/Microsoft.Kusto/Kusto/routes.tsp:90` (`getLocation` with `@sharedRoute` and `?operationResultResponseType=Location`) emits under `x-ms-paths` rather than `paths`.

## Top Project Differences

| Project                                                                        | Swagger raw | Swagger paths | TypeSpec configured | TypeSpec suppressed | TypeSpec total | Swagger - TypeSpec |
| ------------------------------------------------------------------------------ | ----------: | ------------: | ------------------: | ------------------: | -------------: | -----------------: |
| `specification/network/resource-manager/Microsoft.Network/Network/Network`     |          91 |            12 |                   0 |                  13 |             13 |                +78 |
| `specification/netapp/resource-manager/Microsoft.NetApp/NetApp`                |           2 |             2 |                   0 |                   5 |              5 |                 -3 |
| `specification/compute/resource-manager/Microsoft.Compute/Compute/Compute`     |           2 |             2 |                   2 |                   2 |              4 |                 -2 |
| `specification/search/resource-manager/Microsoft.Search/Search`                |           2 |             2 |                   0 |                   4 |              4 |                 -2 |
| `specification/web/resource-manager/Microsoft.Web/AppService`                  |          20 |            20 |                   0 |                  22 |             22 |                 -2 |
| `specification/azure-kusto/resource-manager/Microsoft.Kusto/Kusto`             |           0 |             0 |                   0 |                   1 |              1 |                 -1 |
| `specification/databoxedge/resource-manager/Microsoft.DataBoxEdge/DataBoxEdge` |           1 |             1 |                   0 |                   2 |              2 |                 -1 |

## Replay and Recovery

1. Recover the immutable shared Swagger baseline descriptor at `msyyc/azure-rest-api-specs` commit `2c35e1f6a7139768b03234983ad201d8fefa4d0b` (`.lintdiff-baselines/swagger-arm-20261117-6eeeaa99/baseline.json`) and fetch its checksummed release asset `swagger-arm-20261117-6eeeaa99.tar.gz` via `shared_baseline.py fetch`.
2. Check out `Azure/azure-rest-api-specs` at `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc` (or `msyyc/azure-rest-api-specs` ref `evidence/shared-swagger-baseline-20261117-source`).
3. Build and pack the 20-package official Azure (`0.74.0`) + core (`1.18.1`) closure from `Azure/typespec-azure` commit `216ccf8e69c96faa956791399edc4fe648bd70d9` (core `c2b1bf62972de761df5aefe4337d611dc5e25c34`).
4. Run `native-coverage.ts` from `packages/typespec-lintdiff` (on `feat/native-coverage-batch-evidence` at `9355a41850`) with `--baseline-run <verified-baseline> --baseline-policy frozen-reference --scope source --native-mode target-only --capture-suppressed true`.
5. Raw per-project counts and member observations are preserved in [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json).
