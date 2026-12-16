# GetOperationMustNotBeLongRunning migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-client-generator-core/no-get-lro` is assessed against Swagger linter [`GetOperationMustNotBeLongRunning`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/get-operation-must-not-be-long-running.md). Original migration linter PR: [Azure/typespec-azure#5889](https://github.com/Azure/typespec-azure/pull/5889).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed with zero compilation failures or exclusions against pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99`. Reported diagnostics are individual occurrences within the unprojected source comparison scope, with exhaustive pre-suppression capture across all 490 programs (`4` configured + `0` suppressed = `4`; `0` unmatched configured findings).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |              4 |               4 |

**Assessed coverage:** **2 / 2 (100.0%)** project overlap and **4 / 4 (100.0%)** exact defect-level pairing (`490 / 490` equal counts; `0` Swagger-only; `0` TypeSpec-only): `Microsoft.CostManagement/CostManagement` (`GenerateDetailedCostReportOperationResult.tsp:34`, `routes.tsp:1187`) and `Microsoft.Web/AppService` (`CsmDeploymentStatus.tsp:70`, `CsmDeploymentStatus.tsp:133`).

**Analysis:** `@azure-tools/typespec-client-generator-core/no-get-lro` matches every `Legacy.markAsLro` GET occurrence in the frozen corpus 1:1. Two operational boundaries remain visible: raw `@TypeSpec.OpenAPI.extension` LRO markers on GET are uncovered, and the rule is disabled by default (`client-sdk.ts:7` `false`, absent from `resource-manager.ts`). See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Both columns use the section 2 source scope and exhaustive pre-suppression policy.

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [No count difference across all 490 projects](evidence-details.md) | 0 | 0 | All `4` violating GET operations (`CostManagement` `2`, `AppService` `2`) and all `488` compliant projects match 1:1. **Coverage status:** covered for `Legacy.markAsLro`. **Proposed action:** no code change recommended; enablement in `azure-rest-api-specs` is a separate rollout decision. |

**Raw-count reconciliation:** **`4 - 4 = 0`** (`490 / 490` projects equal; Swagger-higher excess `0`; TypeSpec-higher excess `0`; `0` unresolved residual; [evidence-details.md](evidence-details.md)).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Reject `GET` operations marked long-running via `Legacy.markAsLro` | Covered | Exact `4 / 4` defect-level match plus `17` unit tests and `50` controls; `@azure-tools/typespec-autorest` (`openapi.ts:643, 660`) never emits `x-ms-long-running-operation` on GET from general LRO metadata. |
| Raw `@TypeSpec.OpenAPI.extension("x-ms-long-running-operation", true)` or `x-ms-long-running-operation-options` on GET | Missing Swagger scope | Verified by raw-only controls (`0` corpus hits); `no-get-lro` inspects `markAsLroKey` only. |
| Default ruleset activation | Disabled by default | Registered in TCGC `best-practices:csharp`, set to `false` in `client-sdk.ts:7`, and absent from `resource-manager.ts`. |

## NOTES

- **Inputs:** Merged candidate `Azure/typespec-azure` `216ccf8e69` (rule identical on `origin/main` `38067df8fc`; core `c2b1bf6297`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`).
- **Counting evidence:** [evidence-details.md](evidence-details.md), [`runs/wave1-20261216/manifest.json`](runs/wave1-20261216/manifest.json).
- **Validation:** 490/490 projects assessed with exhaustive pre-suppression reconciliation (`0` unmatched); rule requires explicit activation until enabled in `azure-rest-api-specs`.
