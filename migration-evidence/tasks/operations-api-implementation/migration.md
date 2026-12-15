# OperationsAPIImplementation migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/missing-operations-endpoint` is assessed against Swagger linter [OperationsAPIImplementation](https://github.com/Azure/azure-openapi-validator/blob/main/docs/operations-api-implementation.md).

## 2. Coverage

The frozen ARM comparison assessed **490 / 490 projects** with **zero compilation failures or exclusions**, reusing the pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99`.

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |            404 |             250 |

TypeSpec comprises **0 configured + 250 captured suppressed** diagnostics across **250 projects**, with exact pre-suppression multiset reconciliation (`0` unmatched).

**Assessed coverage:** All 490/490 projects were evaluated. **244 / 246 (99.2%)** Swagger-affected projects overlap with TypeSpec (**481 / 490** projects have exact equal counts). Every single difference across the remaining **9** projects is 100% explained: the **2** Swagger-only projects (`SQL` and `Network`) are multi-file Swagger false positives, and the **6** TypeSpec-only projects hand-wrote custom `interface Operations` definitions without extending `Azure.ResourceManager.Operations`.

**Analysis:** TypeSpec's `missing-operations-endpoint` eliminates Swagger's multi-file false positives (`160` duplicate/spurious Swagger errors) while enforcing standard `Azure.ResourceManager.Operations` template usage. Zero missing checks were found. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

| Difference (with evidence)                                                                                                      | Swagger diagnostics (raw / paths) | TypeSpec diagnostics for the same check | analysis                                                                                                                                                                                                            |
| ------------------------------------------------------------------------------------------------------------------------------- | --------------------------------: | --------------------------------------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [`SQL` (141 files) & `Network` (18 files): multi-file Swagger false positives](evidence-details.md#detailed-causal-notes-and-witnesses) |                           159 / 2 |                                       0 | Both services DO implement `interface Operations extends Azure.ResourceManager.Operations {}`. Swagger validates each emitted `.json` file independently and falsely flags every sibling file (`common.json`, `applicationGateway.json`, etc.) that omits `/operations`. Confirmed Swagger artifact. |
| [`Security/BatchPricingsAPI`: 2 emitted Swagger files for 1 namespace](evidence-details.md#top-project-differences)             |                             2 / 1 |                                       1 | Both linters flag the missing operations API; Swagger reports it once per emitted `.json` file (`2` vs `1`).                                                                                                        |
| [6 TypeSpec-only projects: custom `interface Operations` not extending `Azure.ResourceManager.Operations`](evidence-details.md#detailed-causal-notes-and-witnesses) |                             0 / 0 |                                       6 | `DeveloperHub`, `DevTestLabs`, `Quota`, `Reservations`, `ResourceHealth`, and `ServiceFabricManagedClusters` hand-wrote custom `interface Operations` emitting `/providers/.../operations` (so Swagger passes), while TypeSpec requires `Azure.ResourceManager.Operations` (all 6 suppressed). |
| [All other 481 projects (exact equal counts)](evidence-details.md#quantitative-summary-suppression-inclusive)                   |                         243 / 243 |                                     243 | Exact 1:1 match across 481 / 490 projects (243 overlapping missing-operations projects + 238 compliant projects).                                                                                                   |

**Raw-count reconciliation:** **`404 - 250 = (159 - 0) + (2 - 1) + (0 - 6) + (243 - 243) = +159 + 1 - 6 + 0 = +154`**. Swagger-higher excess is **160**, TypeSpec-higher excess is **6**, and **481 / 490** projects have equal raw counts. **Zero unexplained residual.**

## 4. Function-level coverage

| Behavior                                                              | Result                                   | analysis                                                                                                                                                                                             |
| --------------------------------------------------------------------- | ---------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| ARM provider namespace missing `/providers/{provider}/operations`     | Covered (`missing-operations-endpoint`)  | Flags every `@service` `@armProviderNamespace` lacking an `Azure.ResourceManager.Operations` interface ([source](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/operations-interface-missing.ts)). |
| Multi-file ARM services implementing `Operations` in one file         | Improved in TypeSpec (avoids Swagger FP) | Evaluates at namespace level rather than per emitted `.json` file, eliminating 159 false positives in `SQL` and `Network`.                                                                           |
| Hand-written custom `interface Operations` not extending ARM template | Stricter in TypeSpec (intentional)       | Requires `isArmOperationsListInterface` (`extends Azure.ResourceManager.Operations`); 6 legacy projects suppress this intentionally.                                                                 |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `main` at `216ccf8e69` (core `c2b1bf6297`, Azure `0.74.0`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`). Evidence-only backfill run.
- **Validation:** 490/490 projects assessed with zero compile failures and exact pre-suppression multiset reconciliation. Full evidence: [evidence-details.md](evidence-details.md) and [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json).
