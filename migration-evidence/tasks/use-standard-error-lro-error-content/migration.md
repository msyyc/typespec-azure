# LroErrorContent migration

## 1. Scope

- **TypeSpec linter:** `@azure-tools/typespec-azure-resource-manager/use-standard-error`
- **Original Swagger linter:** [`LroErrorContent`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/lro-error-content.md)
- **Original migration linter PR:** [Azure/typespec-azure#5451](https://github.com/Azure/typespec-azure/pull/5451)

## 2. Coverage

Assessed across all **490 / 490** ARM TypeSpec projects in the frozen shared Swagger baseline (`swagger-arm-20261117-6eeeaa99`; `0` failed or unassessed projects; `0` diagnostics under default project configuration because the rule is enabled in ARM `all` and disabled in `@azure-tools/typespec-azure-rulesets/resource-manager`).

| Count | Swagger linter | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics | 4178 | 5119 |

**Analysis:** **Assessed coverage:** `@azure-tools/typespec-azure-resource-manager/use-standard-error` matches **98.3% (57 / 58)** of `LroErrorContent`-firing ARM projects (`1` Swagger-only project: `deploymentStacks` with `3` diagnostics on explicit `400` responses). Because `use-standard-error` enforces `Azure.ResourceManager.CommonTypes.ErrorResponse` across **all** ARM operations (both LRO and non-LRO, consolidating `LroErrorContent` and `DefaultErrorResponseSchema` — the latter separately documented in `evidence/default-error-response-schema`), it emits `5119` diagnostics across `143` projects (`4669` custom error payloads + `450` missing `@error` responses), compared to `4178` raw (`993` file-independent) `LroErrorContent` Swagger occurrences (`+3179` multi-file Swagger duplicates, `3179` of them in `Network`). See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

| Difference (with evidence) | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | Analysis |
| --- | --- | ---: | --- |
| Multi-file Swagger emission (primarily `Network`) ([details](evidence-details.md#1-multi-file-swagger-emission)) | 4178 / 993 | 990 (in-scope LRO overlap) | Grouped by unique `(project, path, verb, response)`. `Network` alone emits `3513` raw vs. `334` file-independent `LroErrorContent` occurrences (`+3179`), plus `+6` across other multi-file projects (`+3179` total multi-file duplicates). **Coverage status:** covered. **Proposed action:** none (expected source vs. emitted-file multiplicity). |
| Broader native scope: all ARM operations (LRO + non-LRO, `DefaultErrorResponseSchema`, and missing `@error`) ([details](evidence-details.md#2-broader-native-scope-all-arm-operations)) | 0 / 0 | 4129 (net beyond LRO file-indep) | `use-standard-error` checks every ARM operation's `@error` responses (both LRO and non-LRO, including `450` `missingErrorResponse` diagnostics) rather than restricting to LRO operations, adding `86` non-LRO projects and higher per-project counts (`AppService` `72` -> `831`, `Network` `334` file-indep -> `832`, `SecurityInsights` `0` -> `143`). **Coverage status:** intentional broader native policy (also covers `DefaultErrorResponseSchema`). **Proposed action:** none (documented combined policy). |
| `deploymentStacks` explicit `400` response without `@error` ([details](evidence-details.md#3-deploymentstacks-swagger-only-case)) | 3 / 3 | 0 | `deploymentStacks` `/validate` POST operations define an explicit `400` response schema that Swagger `LroErrorContent` flags (`3` paths) while TypeSpec checks `@error`-marked responses. **Coverage status:** narrow scope difference on non-`@error` `4xx` responses (explicit `400` is separately disallowed by `use-standard-response-codes`). **Proposed action:** no duplicate check needed; handled by `use-standard-response-codes`. |

**Signed reconciliation (`Swagger - TypeSpec`):** `4178 - 5119 = -941` = `+3179` (multi-file Swagger emission: `4178 - 993`) `+ 3` (`deploymentStacks` explicit `400` without `@error`) `-4123` (broader all-ARM + `missingErrorResponse` native coverage beyond `990` file-independent LRO overlap) `+ 0` (unresolved).

## 4. Function-level coverage

| Behavior | Result | Analysis |
| --- | --- | --- |
| Require `Azure.ResourceManager.CommonTypes.ErrorResponse` on ARM operation `@error` responses (LRO and non-LRO) | Covered | Covers 57 / 58 `LroErrorContent` projects (`4669` custom-error diagnostics across 143 projects) and unit tests in `use-standard-error.test.ts`. |
| Require every ARM operation to define at least one `@error` response | Covered | Emits `450` `missingErrorResponse` diagnostics across ARM projects. |
| Explicit non-`@error` `4xx` error responses on LRO operations (e.g., `deploymentStacks` `400`) | Delegated to `use-standard-response-codes` | `3` Swagger occurrences in `deploymentStacks`; explicit `4xx` responses are disallowed by `use-standard-response-codes`. |

## NOTES

- **Assessed revision & baseline:** `Azure/typespec-azure` `main` @ `216ccf8e69c96faa956791399edc4fe648bd70d9` (`core` @ `c2b1bf62972de761df5aefe4337d611dc5e25c34`, merged rule PR [#5451](https://github.com/Azure/typespec-azure/pull/5451)), pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99` (`msyyc/azure-rest-api-specs` `evidence/shared-swagger-baseline` @ `2c35e1f6a7139768b03234983ad201d8fefa4d0b`, specs commit `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`), `--baseline-policy frozen-reference`.
- **Companion report:** `DefaultErrorResponseSchema` coverage for `use-standard-error` is separately documented at `evidence/default-error-response-schema`.
- **Supporting evidence:** [evidence-details.md](evidence-details.md), [coverage.md](runs/run-1/coverage.md), [coverage.json](runs/run-1/coverage.json), [manifest.json](runs/run-1/manifest.json).
