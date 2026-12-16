# GetOperationMustNotBeLongRunning migration

## 1. Scope

- **TypeSpec linter:** `@azure-tools/typespec-client-generator-core/no-get-lro`
- **Original Swagger linter:** [`GetOperationMustNotBeLongRunning`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/get-operation-must-not-be-long-running.md)
- **Original migration PR:** [Azure/typespec-azure#5889](https://github.com/Azure/typespec-azure/pull/5889) (merged to canonical `main`)

## 2. Coverage

Refreshed on merged canonical `main` (`216ccf8e69`, identical on `origin/main` `38067df8fc`) across **490 / 490 frozen ARM projects** (`0` failures/exclusions) against pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99` with exhaustive pre-suppression capture (`4` configured + `0` suppressed = **`4`**; `0` unmatched configured findings).

| Count | Swagger linter (raw / file-indep) | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics | 4 / 4 | 4 |

**Assessed coverage:** **2 / 2 (100.0%)** project overlap and **4 / 4 (100.0%)** exact defect-level pairing (`490 / 490` equal counts, `0` Swagger-only, `0` TypeSpec-only):
1. `Microsoft.CostManagement/CostManagement` — `GenerateDetailedCostReportOperationResult.tsp:34`
2. `Microsoft.CostManagement/CostManagement` — `routes.tsp:1187`
3. `Microsoft.Web/AppService` — `CsmDeploymentStatus.tsp:70`
4. `Microsoft.Web/AppService` — `CsmDeploymentStatus.tsp:133`

## 3. Why diagnostic counts differ

**No discrepancy (`4 - 4 = 0`, `490 / 490` equal counts, `0` unresolved residual).** Every real `Legacy.markAsLro` GET operation in the frozen ARM corpus matches 1:1.

## 4. Function-level coverage

| Behavior | Result | Analysis |
| --- | --- | --- |
| Reject `GET` operations marked long-running via `Legacy.markAsLro` | Covered (`no-get-lro`) | Matches `4 / 4` real corpus hits plus `17` unit tests and `50` controls; `@azure-tools/typespec-autorest` (`openapi.ts:643, 660`) never emits `x-ms-long-running-operation` on GET from native LRO metadata. |
| Raw `@TypeSpec.OpenAPI.extension("x-ms-long-running-operation", true)` or `x-ms-long-running-operation-options` on GET | **Uncovered boundary** | Candidly verified by raw-only controls (`0` occurrences in the 490-project ARM corpus); `no-get-lro` checks `markAsLroKey` only. |
| Default ruleset activation | **Disabled by default** | Registered in TCGC `best-practices:csharp`, set to `false` in `client-sdk.ts:7`, and absent from `resource-manager.ts`. Requires explicit enablement in `azure-rest-api-specs` before enforcing repo-wide. |

## NOTES

- **Inputs:** Merged candidate `Azure/typespec-azure` `216ccf8e69` (rule identical on `origin/main` `38067df8fc`; core `c2b1bf6297`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`).
- **Receipts:** [evidence-details.md](evidence-details.md), [`runs/wave1-20261216/manifest.json`](runs/wave1-20261216/manifest.json).
