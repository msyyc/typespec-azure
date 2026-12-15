# ParametersInPointGet + ValidQueryParametersForPointOperations migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/no-query-in-point-op` is assessed against Swagger linter rules:

- [`ParametersInPointGet`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/parameters-in-point-get.md) — [member report](members/ParametersInPointGet/migration.md)
- [`ValidQueryParametersForPointOperations`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/valid-query-parameters-for-point-operations.md) (`stagingOnly: true` in Swagger Spectral ruleset) — [member report](members/ValidQueryParametersForPointOperations/migration.md)

Original migration linter PR: [Azure/typespec-azure#5273](https://github.com/Azure/typespec-azure/pull/5273).

## 2. Coverage

Assessed across all **490 / 490** frozen ARM TypeSpec projects in the shared Swagger baseline (`swagger-arm-20261117-6eeeaa99`; `0` failed or unassessed projects; `0` diagnostics under default project configuration because the rule is enabled in ARM `all` and disabled in `@azure-tools/typespec-azure-rulesets/resource-manager`).
Reported diagnostics are individual occurrences in source mode with authored suppressions retained; exhaustive pre-suppression capture across all 490 projects was not run in this report-only refresh (no `#suppress` impact is expected because the rule is disabled by default).
Because `ValidQueryParametersForPointOperations` is `stagingOnly: true` and not evaluated in the production Swagger baseline, the scorecard scopes TypeSpec linter diagnostics to `Point operation 'get'` (`418` of `877` unfiltered diagnostics), excluding `459` `put`/`patch`/`delete` diagnostics (`delete`: 372, `put`: 68, `patch`: 19) whose Swagger linter counterpart is unassessed in production.

| Count | Swagger linter | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics | 551 | 418 |

**Analysis:** **Assessed coverage:** For `ParametersInPointGet`, `@azure-tools/typespec-azure-resource-manager/no-query-in-point-op` matches all **42 / 42** Swagger-firing ARM projects (`0` Swagger-only projects, `0` GET-only TypeSpec-only projects) across all 490 projects. Raw Swagger linter counts (`551`) exceed scoped GET TypeSpec linter counts (`418`) by `+133` because multi-file Swagger emission repeats the `161` file-independent Swagger occurrences `+390` times (mostly `Network`: `359` raw vs. `25` file-independent, `+334`), while TypeSpec reports `210` unique `(sourceFile, line, column, message)` locations (`-49` vs. `161` file-independent Swagger) plus `208` repeated-location diagnostics from shared parameter/template instantiations (`418 - 210`). Coverage of `ValidQueryParametersForPointOperations` (`put`/`patch`/`delete`, `459` TypeSpec linter diagnostics) is **unassessed** against production Swagger because that rule is `stagingOnly`. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Grouped Swagger counts below use file-independent `(project, rule, JSON path)` keys across all 42 firing projects. Grouping preserves distinct checks and does not assert equivalent defects. Both columns retain the section 2 inclusion and suppression policy.

| Difference (with evidence) | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | analysis |
| --- | --- | ---: | --- |
| Multi-file Swagger emission across projects (primarily `Network`) ([details](evidence-details.md#1-network-multi-file-swagger-emission)) | 551 / 161 | 161 (file-indep baseline) | `551` raw Swagger linter diagnostics collapse to `161` file-independent entries (`+390` multi-file duplicates, led by `Network` `359 -> 25`, `+334`, plus `+56` across `AppService`, `SQL`, `Consumption`, etc.). **Coverage status:** covered. **Proposed action:** none (expected source vs. emitted-file multiplicity). |
| Source vs. emitted granularity and template-instantiation reporting ([details](evidence-details.md#2-duplicate-location-native-get-diagnostics)) | 161 / 161 | 418 | Across the 42 affected projects, `161` file-independent Swagger linter entries correspond to `210` unique TypeSpec `(sourceFile, line, column, message)` locations (`-49`), and shared parameter models/templates emit `208` additional diagnostics at identical source locations across operation instantiations (`418 - 210 = 208`, e.g., `DevTestLabs` `20 -> 40`, `AppService` `13 -> 26`). **Coverage status:** covered (with template-instantiation multiplicity). **Proposed action:** optional future deduplication by `(operation, parameter)` if noisy; no coverage gap. |

**Raw-count reconciliation:** `551 - 418 = +133 = +390` (multi-file Swagger emission: `551 - 161`) `- 49` (file-independent Swagger `161` vs. unique TypeSpec GET locations `210`) `- 208` (TypeSpec repeated-location instantiations: `418 - 210`) `+ 0` (unresolved).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Reject non-`api-version` query parameters on ARM point `GET` operations (`ParametersInPointGet`) | Covered | Matches 42 / 42 Swagger-firing projects (`0` Swagger-only, `0` GET TypeSpec-only) and unit tests in `no-query-in-point-op.test.ts`. |
| Reject non-`api-version` query parameters on ARM point `PUT`, `PATCH`, and `DELETE` operations (`ValidQueryParametersForPointOperations`) | Covered in TypeSpec unit tests; Swagger parity unassessed in production baseline | Reports `459` TypeSpec linter diagnostics (`delete`: 372, `put`: 68, `patch`: 19) across 490 projects; Swagger counterpart is `stagingOnly: true` and not evaluated in `swagger-arm-20261117-6eeeaa99`. |
| Allow `api-version` query parameter and list/collection GET query parameters (`$filter`, `$top`, etc.) | Covered | Verified across 448 GET-compliant ARM projects and unit tests. |

## NOTES

- **Inputs:** Report-only rewrite reusing verified 490-project observations at `Azure/typespec-azure` `main` @ `216ccf8e69c96faa956791399edc4fe648bd70d9` (`core` @ `c2b1bf62972de761df5aefe4337d611dc5e25c34`, rule unchanged since PR [#5273](https://github.com/Azure/typespec-azure/pull/5273)), shared Swagger baseline `swagger-arm-20261117-6eeeaa99` (`msyyc/azure-rest-api-specs` `evidence/shared-swagger-baseline` @ `2c35e1f6a7139768b03234983ad201d8fefa4d0b`, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`), `--baseline-policy frozen-reference`.
- **Counting evidence:** Unfiltered TypeSpec linter total is `877` across `67` projects (`418` `get` in-scope + `459` `put`/`patch`/`delete` excluded because `ValidQueryParametersForPointOperations` is `stagingOnly: true`). Supporting files: [ParametersInPointGet](members/ParametersInPointGet/migration.md), [ValidQueryParametersForPointOperations](members/ValidQueryParametersForPointOperations/migration.md), [evidence-details.md](evidence-details.md), [coverage.md](runs/run-1/coverage.md), [coverage.json](runs/run-1/coverage.json), [manifest.json](runs/run-1/manifest.json).
- **Validation:** Rule implementation and unit tests (`no-query-in-point-op.test.ts`) merged in [Azure/typespec-azure#5273](https://github.com/Azure/typespec-azure/pull/5273); 490/490 frozen ARM projects compiled with 0 failures in [manifest.json](runs/run-1/manifest.json).
