# ImplementPrivateEndpointAPIs migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/private-endpoint-apis-missing` is assessed against Swagger linter rule [`ImplementPrivateEndpointAPIs`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/implement-private-endpoint-apis.md).
Original migration linter PR: [Azure/typespec-azure#5766](https://github.com/Azure/typespec-azure/pull/5766).

## 2. Coverage

Assessed across all **490 / 490** frozen ARM TypeSpec projects in the shared Swagger baseline (`swagger-arm-20261117-6eeeaa99`; `0` failed or unassessed projects; rule enabled in ARM `all` and disabled in `@azure-tools/typespec-azure-rulesets/resource-manager`).
Reported diagnostics are individual source-mode occurrences with exhaustive pre-suppression capture across all 490 compiled programs: **`19` raw Swagger linter diagnostics (`4` file-independent across `4` projects)** versus **`6` TypeSpec linter diagnostics (`6` configured + `0` captured suppressed across `4` projects)**.

| Count | Swagger linter | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics | 19 | 6 |

**Analysis:** **Assessed coverage:** Across all 490 ARM projects, **487 / 490** projects match 1:1 in exact raw count, with **3 / 4** Swagger-firing projects covered (`Network`, plus two 1:1 matching projects), `1` Swagger-only project (`SQL`: `6` raw / `1` file-independent Swagger vs. `0` TypeSpec), and `1` TypeSpec-only project (`AIGateway`: `0` Swagger vs. `1` TypeSpec). `Network`'s `9` raw Swagger observations collapse to `1` file-independent path matching TypeSpec's `1` diagnostic (`+8`). See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Grouped Swagger counts below use file-independent `(project, rule, JSON path)` keys. Both columns retain section 2's inclusion and exhaustive pre-suppression policy.

| Difference (with evidence) | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | analysis |
| --- | --- | ---: | --- |
| Multi-file Swagger emission in `Network` ([details](evidence-details.md#differing-projects)) | 9 / 1 | 1 | `Network` repeats `1` missing private endpoint API path across `9` emitted Swagger files (`+8`); TypeSpec reports `1` diagnostic on the authored source. **Coverage status:** covered. **Proposed action:** none. |
| `SQL` Swagger-only finding ([details](evidence-details.md#differing-projects)) | 6 / 1 | 0 | `SQL` emits `6` raw (`1` file-independent) Swagger findings for a private endpoint path split across multi-file Swagger definitions where complete TypeSpec ARM resource traversal sees the registered private endpoint APIs (`+6`). **Coverage status:** multi-file Swagger split artifact / source-graph difference. **Proposed action:** retain full-program TypeSpec traversal (do not reproduce per-file Swagger blindness). |
| `AIGateway` TypeSpec-only finding ([details](evidence-details.md#differing-projects)) | 0 / 0 | 1 | `AIGateway` declares a private endpoint connection resource in TypeSpec source missing a required private endpoint API endpoint (`-1`). **Coverage status:** stricter TypeSpec source coverage. **Proposed action:** retain check (suppress in spec if back-compat required). |

**Raw-count reconciliation:** `19 - 6 = +13 = (+8 Network multi-file) + (+6 SQL multi-file Swagger split) + (-1 AIGateway TypeSpec-only) + 0` (unresolved). The remaining `4` Swagger and `4` TypeSpec diagnostics match 1-for-1 across the other two overlapping projects (`487 / 490` equal-count projects).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Verify all required private endpoint APIs (connection GET/PUT/DELETE/LIST and group-resource GET/LIST) are implemented when private endpoints are modeled | Covered | Matches `3 / 4` Swagger projects (plus `1` additional TypeSpec finding in `AIGateway`) and unit tests in `private-endpoint-apis-missing.test.ts`. |
| Accept complete private endpoint implementations across split TypeSpec files | Compliant | Avoids `SQL`'s per-file Swagger split false positive; verified across `485` zero-finding ARM projects and unit tests. |

## NOTES

- **Inputs:** Fresh 490-project pre-suppression run at `Azure/typespec-azure` `main` @ `216ccf8e69c96faa956791399edc4fe648bd70d9` (`core` @ `c2b1bf62972de761df5aefe4337d611dc5e25c34`, rule unchanged since PR [#5766](https://github.com/Azure/typespec-azure/pull/5766)), shared Swagger baseline `swagger-arm-20261117-6eeeaa99` (`msyyc/azure-rest-api-specs` `evidence/shared-swagger-baseline` @ `2c35e1f6a7139768b03234983ad201d8fefa4d0b`, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`), `--baseline-policy frozen-reference`.
- **Counting evidence:** [evidence-details.md](evidence-details.md), [coverage.md](runs/run-1/coverage.md), [coverage.json](runs/run-1/coverage.json), [manifest.json](runs/run-1/manifest.json).
- **Validation:** Rule implementation and unit tests (`private-endpoint-apis-missing.test.ts`) merged in PR [#5766](https://github.com/Azure/typespec-azure/pull/5766); 490/490 frozen ARM projects compiled with 0 failures in [manifest.json](runs/run-1/manifest.json).
