# LroErrorContent migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/use-standard-error` is assessed against Swagger linter rule [`LroErrorContent`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/lro-error-content.md).
Original migration linter PR: [Azure/typespec-azure#5451](https://github.com/Azure/typespec-azure/pull/5451).

## 2. Coverage

Assessed across all **490 / 490** frozen ARM TypeSpec projects in the shared Swagger baseline (`swagger-arm-20261117-6eeeaa99`; `0` failed or unassessed projects; `0` diagnostics under default project configuration because the rule is enabled in ARM `all` and disabled in `@azure-tools/typespec-azure-rulesets/resource-manager`).
Reported diagnostics are individual occurrences in source mode with authored suppressions retained; exhaustive pre-suppression capture across all 490 projects was not run in this report-only refresh (no `#suppress` impact is expected because the rule is disabled by default).

| Count | Swagger linter | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics | 4,178 | 5,119 |

**Analysis:** **Assessed coverage:** `@azure-tools/typespec-azure-resource-manager/use-standard-error` matches **57 / 58** `LroErrorContent`-firing ARM projects (`1` Swagger-only project: `deploymentStacks` with `3` diagnostics on explicit `400` responses). Because `use-standard-error` enforces `Azure.ResourceManager.CommonTypes.ErrorResponse` across **all** ARM operations (LRO and non-LRO, consolidating `LroErrorContent` and `DefaultErrorResponseSchema` — the latter separately documented on `evidence/default-error-response-schema`), it emits `5,119` diagnostics across `143` projects (`4,669` custom error payloads + `450` missing `@error` responses), compared to `4,178` raw (`999` file-independent) `LroErrorContent` Swagger linter occurrences (`+3,179` multi-file Swagger duplicates, all in `Network`). See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Grouped Swagger counts below use file-independent `(project, rule, JSON path)` keys. Grouping preserves distinct checks and does not assert equivalent defects. Both columns retain the section 2 inclusion and suppression policy.

| Difference (with evidence) | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | analysis |
| --- | --- | ---: | --- |
| Multi-file Swagger emission in `Network` ([details](evidence-details.md#1-multi-file-swagger-emission)) | 4,178 / 999 | 996 (file-indep overlap baseline) | `Network` emits `3,513` raw vs. `334` file-independent `LroErrorContent` occurrences (`+3,179` multi-file duplicates); all other 57 firing projects have `raw == file-independent` (`999` total file-independent entries). **Coverage status:** covered for the 57 overlapping projects (`996` file-independent entries). **Proposed action:** none (expected source vs. emitted-file multiplicity). |
| Broader TypeSpec linter scope: all ARM operations (LRO + non-LRO, `DefaultErrorResponseSchema`, and missing `@error`) ([details](evidence-details.md#2-broader-native-scope-all-arm-operations)) | 0 / 0 | 4,123 (net beyond 996 overlap) | `use-standard-error` checks every ARM operation's `@error` responses (LRO and non-LRO, including `450` `missingErrorResponse` diagnostics) rather than restricting to LRO operations, adding `86` non-LRO projects and higher per-project counts (`AppService` `72 -> 831`, `Network` `334` file-indep `-> 832`, `SecurityInsights` `0 -> 143`). **Coverage status:** intentional broader TypeSpec linter policy (also covers `DefaultErrorResponseSchema`). **Proposed action:** none (documented combined policy). |
| `deploymentStacks` explicit `400` response without `@error` ([details](evidence-details.md#3-deploymentstacks-swagger-only-case)) | 3 / 3 | 0 | `deploymentStacks` `/validate` POST operations define an explicit `400` response schema flagged by Swagger `LroErrorContent` (`3` paths), while TypeSpec checks `@error`-marked responses. **Coverage status:** narrow scope difference on non-`@error` `4xx` responses (explicit `400` is separately disallowed by `use-standard-response-codes`). **Proposed action:** no duplicate check needed; handled by `use-standard-response-codes`. |

**Raw-count reconciliation:** `4,178 - 5,119 = -941 = +3,179` (multi-file Swagger emission: `4,178 - 999`) `+ 3` (`deploymentStacks` explicit `400` without `@error`) `- 4,123` (broader all-ARM + `missingErrorResponse` TypeSpec linter coverage beyond `996` file-independent LRO overlap) `+ 0` (unresolved).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Require `Azure.ResourceManager.CommonTypes.ErrorResponse` on ARM operation `@error` responses (LRO and non-LRO) | Covered | Covers 57 / 58 `LroErrorContent` projects (`4,669` custom-error diagnostics across 143 projects) and unit tests in `use-standard-error.test.ts`. |
| Require every ARM operation to define at least one `@error` response | Covered | Reports `450` `missingErrorResponse` diagnostics across ARM projects. |
| Explicit non-`@error` `4xx` error responses on LRO operations (e.g., `deploymentStacks` `400`) | Delegated to `use-standard-response-codes` | `3` Swagger occurrences in `deploymentStacks`; explicit `4xx` responses are disallowed by `use-standard-response-codes`. |

## NOTES

- **Inputs:** Report-only rewrite reusing verified 490-project observations at `Azure/typespec-azure` `main` @ `216ccf8e69c96faa956791399edc4fe648bd70d9` (`core` @ `c2b1bf62972de761df5aefe4337d611dc5e25c34`, rule unchanged since PR [#5451](https://github.com/Azure/typespec-azure/pull/5451)), shared Swagger baseline `swagger-arm-20261117-6eeeaa99` (`msyyc/azure-rest-api-specs` `evidence/shared-swagger-baseline` @ `2c35e1f6a7139768b03234983ad201d8fefa4d0b`, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`), `--baseline-policy frozen-reference`.
- **Counting evidence:** [evidence-details.md](evidence-details.md), [coverage.md](runs/run-1/coverage.md), [coverage.json](runs/run-1/coverage.json), [manifest.json](runs/run-1/manifest.json). Companion `DefaultErrorResponseSchema` report lives on `evidence/default-error-response-schema`.
- **Validation:** Rule implementation and unit tests (`use-standard-error.test.ts`) merged in [Azure/typespec-azure#5451](https://github.com/Azure/typespec-azure/pull/5451); 490/490 frozen ARM projects compiled with 0 failures in [manifest.json](runs/run-1/manifest.json).
