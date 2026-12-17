# ParametersInPost migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/no-query-in-post` is assessed against Swagger linter [`ParametersInPost`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/parameters-in-post.md). Original migration linter PR: [Azure/typespec-azure#5281](https://github.com/Azure/typespec-azure/pull/5281).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed with zero compilation failures or exclusions against pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99`. Reported diagnostics are individual occurrences within the unprojected source comparison scope, with exhaustive pre-suppression capture across all 490 programs (`0` configured + `476` suppressed = `476`; `0` unmatched configured findings).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |            726 |             476 |

**Assessed coverage:** **34 / 34 (100.0%)** exact project overlap (`0` Swagger-only; `0` TypeSpec-only; `488 / 490` equal counts). One confirmed TypeSpec linter defect causes the sole TypeSpec-higher project (`HybridConnectivity`: `2` Swagger -> `4` TypeSpec) because `no-query-in-post.ts:17` lacks `isTemplateDeclarationOrInstance(operation)` (tracked in [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438)).

**Analysis:** Excluding `SQL`/`Network` multi-file Swagger duplication (`+252`) and the `2` duplicate `HybridConnectivity` diagnostics (`-2` from `#6438`), counts match `489 / 490` projects 1:1. Refresh after `#6438` is resolved. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Both columns use the section 2 source scope and exhaustive pre-suppression policy. Grouped Swagger counts show **file-independent paths** (`raw / file-independent`).

| Difference (with evidence) | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [Multi-file Swagger duplication (`Network`, etc.)](evidence-details.md) | 252 / 0 | 0 | Multi-file Swagger repetition across emitted files (`+252` raw excess). **Coverage status:** covered. **Proposed action:** no code change recommended. |
| [`HybridConnectivity` duplicate firing from missing `isTemplateDeclarationOrInstance` guard (`EndpointResource.tsp:25-180`)](evidence-details.md) | 2 / 2 | 4 | `HybridConnectivity` defines a project-local `ArmResourceActionSync<...>` template inside its `@armProviderNamespace` with `2` POST operations (`listCredentials`, `listIngressGatewayCredentials`); `no-query-in-post.ts` fires twice per operation (`4` vs. `2`). **Coverage status:** confirmed TypeSpec linter bug. **Proposed action:** tracked in [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438). |

*(The remaining `472` Swagger diagnostics match `472` TypeSpec diagnostics 1:1 across `32` overlapping projects; `456` projects are equal at `0`.)*

**Raw-count reconciliation:** **`726 - 476 = +252 + (2 - 4) = +252 - 2 = +250`** (`488 / 490` equal; `0` unresolved residual; [evidence-details.md](evidence-details.md)).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Flag query parameters other than case-sensitive `api-version` on ARM `POST` operations | Covered (`no-query-in-post`) | Scoped to `@armProviderNamespace` (`no-query-in-post.ts:18-39`), matches `34 / 34` violating ARM projects and tests case-sensitive `API-Version`. |
| Project-local POST operation templates (`HybridConnectivity/EndpointResource.tsp:25-180`) | Duplicate bug — open issue ([Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438)) | Missing `isTemplateDeclarationOrInstance(operation)` guard double-fires on project-local templates. |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `216ccf8e69` (identical on `origin/main` `c626402264`; core `c2b1bf6297`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`).
- **Counting evidence:** [evidence-details.md](evidence-details.md), [`runs/run-1/coverage.json`](runs/run-1/coverage.json), [`runs/run-1/coverage.md`](runs/run-1/coverage.md), [`runs/run-1/manifest.json`](runs/run-1/manifest.json).
- **Validation:** 490/490 projects assessed with exhaustive pre-suppression reconciliation (`0` unmatched); rule enabled by default in `@azure-tools/typespec-azure-rulesets/resource-manager`.
- **Follow-ups:** [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438); refresh this report after the linked issue is resolved.
