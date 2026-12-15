# ApiVersionParameterRequired migration

## 1. Scope

The TypeSpec linters `@azure-tools/typespec-azure-core/operation-missing-api-version` and `@azure-tools/typespec-azure-resource-manager/use-api-version` (which replaced the earlier `@azure-tools/typespec-azure-resource-manager/arm-resource-operation` rule on canonical `main`) are assessed against Swagger linter [ApiVersionParameterRequired](https://github.com/Azure/azure-openapi-validator/blob/main/docs/api-version-parameter-required.md).

## 2. Coverage

The frozen ARM comparison assessed **490 / 490 projects** with **zero compilation failures or exclusions**, reusing the pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99`.

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |              0 |              32 |

These are individual diagnostic occurrences within the unprojected source comparison scope. TypeSpec comprises **0 configured + 32 captured suppressed** diagnostics across **6 projects**: **31** from `@azure-tools/typespec-azure-resource-manager/use-api-version` and **1** from `@azure-tools/typespec-azure-core/operation-missing-api-version`. Pre-suppression capture ran on every compiled program with exact multiset reconciliation (`0` unmatched configured findings).

**Assessed coverage:** All 490/490 projects were evaluated. Zero projects trigger `ApiVersionParameterRequired` in the frozen ARM Swagger baseline (`0/0` Swagger projects), while TypeSpec reports 32 suppressed diagnostics across 6 TypeSpec-only projects (`Microsoft.Resources/resources`, `Microsoft.KeyVault/KeyVault`, `Microsoft.SignalRService/SignalRService`, `Microsoft.Authorization/policy`, `Microsoft.CostManagement/CostManagement`, and `Microsoft.Storage/Storage`). Because Swagger has zero positive corpus observations, production defect recall on missing `api-version` parameters is established by rule source inspection and canonical unit tests rather than corpus overlap.

**Analysis:** The 32 TypeSpec-only suppressed findings reflect stricter TypeSpec checks (requiring `Azure.ResourceManager.CommonTypes.ApiVersionParameter` on custom operations) and source declarations in `client.tsp` / `back-compatible.tsp` that are absent from latest emitted ARM Swagger. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

| Difference (with evidence)                                                                                                   | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis                                                                                                                                                                                                                                   |
| ---------------------------------------------------------------------------------------------------------------------------- | ------------------: | --------------------------------------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [Client/back-compat and custom operations missing `ApiVersionParameter`](evidence-details.md#detailed-causal-notes-and-witnesses) |                   0 |                                      32 | `use-api-version` reports 31 suppressed warnings across 6 projects (mostly `client.tsp` / `back-compatible.tsp` helper operations or custom operations in `GenericResource.tsp` that declare a plain parameter or are not emitted to latest Swagger); `operation-missing-api-version` reports 1 suppressed warning. Retain current TypeSpec checks; no code change recommended. |

**Raw-count reconciliation:** **`0 - 32 = -32`** (Swagger-higher excess `0`, TypeSpec-higher excess `32`, `484 / 490` projects equal at `0`). Zero unexplained residual.

## 4. Function-level coverage

| Behavior                                                                               | Result                                                                               | analysis                                                                                                                                                                                      |
| -------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Operation missing an `api-version` parameter in a versioned service                    | Covered (`operation-missing-api-version`)                                            | Checks every operation in a versioned namespace for an `apiVersion: string` parameter ([source](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-core/src/rules/operation-missing-api-version.ts)). |
| ARM operation missing standard `Azure.ResourceManager.CommonTypes.ApiVersionParameter` | Covered (`use-api-version`, stricter than Swagger)                                   | Requires spreading `Azure.ResourceManager.CommonTypes.ApiVersionParameter` on non-template operations; supersedes legacy `arm-resource-operation` ([source](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/use-api-version.ts)). |
| Non-query `api-version` parameter placement (e.g., header/path instead of query)       | Covered indirectly via `use-api-version`; partial in `operation-missing-api-version` | `use-api-version` enforces `CommonTypes.ApiVersionParameter` (which carries `@query("api-version")`), preventing non-query placement on ARM operations; `operation-missing-api-version` alone checks `prop.name === "apiVersion"` without checking `@query`. |
| Production positive-corpus recall                                                      | Unassessed in frozen corpus (`0` Swagger hits)                                       | All 490 emitted ARM Swagger specs already include `api-version` query parameters.                                                                                                             |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `main` at `216ccf8e69` (core `c2b1bf6297`, Azure `0.74.0`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`). Evidence-only backfill run; no rule code changed.
- **Mapping note:** On canonical `main`, `@azure-tools/typespec-azure-resource-manager/arm-resource-operation` was replaced by `@azure-tools/typespec-azure-resource-manager/use-api-version`, which explicitly documents `ApiVersionParameterRequired` provenance.
- **Validation:** 490/490 projects assessed with exact pre-suppression multiset reconciliation; target-only execution does not measure per-project default activation (verified separately via ruleset registration). Detailed receipts: [evidence-details.md](evidence-details.md) and [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json).
