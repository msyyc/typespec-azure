# ParametersInPost migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/no-query-in-post` is assessed against Swagger linter rule [`ParametersInPost`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/parameters-in-post.md).
Original migration linter PR: [Azure/typespec-azure#5281](https://github.com/Azure/typespec-azure/pull/5281).

## 2. Coverage

Assessed across all **490 / 490** frozen ARM TypeSpec projects in the shared Swagger baseline (`swagger-arm-20261117-6eeeaa99`; `0` failed or unassessed projects; rule **enabled by default** in `@azure-tools/typespec-azure-rulesets/resource-manager`).
Reported diagnostics are individual source-mode occurrences with **exhaustive pre-suppression capture across all 490 compiled programs**: **`476` TypeSpec linter diagnostics (`0` configured + `476` captured suppressed)** versus **`726` raw Swagger linter diagnostics (`174` file-independent)**.

| Count | Swagger linter | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics | 726 | 476 |

**Analysis:** **Assessed coverage:** `@azure-tools/typespec-azure-resource-manager/no-query-in-post` achieves **100.0% (34 / 34) exact project overlap** (`0` Swagger-only projects, `0` TypeSpec-only projects) across all 490 ARM projects, with **488 / 490** projects matching **1:1 in exact raw diagnostic count** (`438` Swagger vs. `438` TypeSpec across the 32 equal-count firing projects). All `476` TypeSpec findings are explicitly `#suppress`ed in the frozen specs commit (proving active enforcement in `resource-manager`). Only **2** projects differ in raw count: `Network` (`286` raw Swagger across multi-file emission vs. `34` TypeSpec, `+252`) and `HybridConnectivity` (`2` Swagger vs. `4` TypeSpec, `-2`). See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Grouped Swagger counts below use file-independent `(project, rule, JSON path)` keys. Both columns retain section 2's inclusion and exhaustive pre-suppression policy (`0` configured + `476` captured suppressed TypeSpec diagnostics).

| Difference (with evidence) | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | analysis |
| --- | --- | ---: | --- |
| Multi-file Swagger emission in `Network` ([details](evidence-details.md#differing-projects)) | 286 / 25 | 34 | `Network` repeats its `25` file-independent POST query-parameter paths across multiple emitted Swagger files (`286` raw vs. `34` TypeSpec source diagnostics, `+252`). **Coverage status:** covered. **Proposed action:** none (expected emitted-file multiplicity). |
| Per-instantiation reporting in `HybridConnectivity` ([details](evidence-details.md#differing-projects)) | 2 / 2 | 4 | `HybridConnectivity` has `2` unique `(sourceFile, line, column, message)` locations reported across `4` POST operation instantiations (`-2`). **Coverage status:** covered. **Proposed action:** none. |

**Raw-count reconciliation:** `726 - 476 = +250 = (+252 Network multi-file) + (-2 HybridConnectivity instantiation multiplicity) + 0` (unresolved). The other `438` Swagger and `438` TypeSpec diagnostics match 1-for-1 across 32 firing projects (`488 / 490` equal-count projects).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Reject non-`api-version` query parameters on ARM `POST` operations | Covered | Matches **34 / 34** Swagger-firing projects (`32` exact 1:1 raw counts + `Network` and `HybridConnectivity`) and unit tests in `no-query-in-post.test.ts`. |
| Allow `api-version` query parameter and POST body parameters | Compliant | Verified across `456` compliant ARM projects and unit tests. |
| Default activation and authored `#suppress` directives | Covered | Enabled in `resource-manager`; all `476` findings are captured pre-suppression and honored in configured runs. |

## NOTES

- **Inputs:** Fresh 490-project pre-suppression run at `Azure/typespec-azure` `main` @ `216ccf8e69c96faa956791399edc4fe648bd70d9` (`core` @ `c2b1bf62972de761df5aefe4337d611dc5e25c34`, rule unchanged since PR [#5281](https://github.com/Azure/typespec-azure/pull/5281)), shared Swagger baseline `swagger-arm-20261117-6eeeaa99` (`msyyc/azure-rest-api-specs` `evidence/shared-swagger-baseline` @ `2c35e1f6a7139768b03234983ad201d8fefa4d0b`, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`), `--baseline-policy frozen-reference`, `target-only` + pre-suppression observer.
- **Counting evidence:** [evidence-details.md](evidence-details.md), [coverage.md](runs/run-1/coverage.md), [coverage.json](runs/run-1/coverage.json), [manifest.json](runs/run-1/manifest.json).
- **Validation:** Rule implementation and unit tests (`no-query-in-post.test.ts`) merged in PR [#5281](https://github.com/Azure/typespec-azure/pull/5281); 490/490 frozen ARM projects compiled with 0 failures in [manifest.json](runs/run-1/manifest.json).
