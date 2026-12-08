# ParametersInPointGet + ValidQueryParametersForPointOperations migration

## 1. Scope

- **TypeSpec linter:** `@azure-tools/typespec-azure-resource-manager/no-query-in-point-op`
- **Original Swagger linters:**
  - [`ParametersInPointGet`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/parameters-in-point-get.md) — [member report](members/ParametersInPointGet/migration.md)
  - [`ValidQueryParametersForPointOperations`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/valid-query-parameters-for-point-operations.md) (`stagingOnly: true` in Swagger Spectral ruleset) — [member report](members/ValidQueryParametersForPointOperations/migration.md)
- **Original migration linter PR:** [Azure/typespec-azure#5273](https://github.com/Azure/typespec-azure/pull/5273)

## 2. Coverage

Assessed across all **490 / 490** ARM TypeSpec projects in the frozen shared Swagger baseline (`swagger-arm-20261117-6eeeaa99`; `0` failed or unassessed projects; `0` diagnostics under default project configuration because the rule is enabled in ARM `all` and disabled in `@azure-tools/typespec-azure-rulesets/resource-manager`).
Because `ValidQueryParametersForPointOperations` is `stagingOnly: true` and not evaluated in the production Swagger baseline, the scorecard below scopes TypeSpec diagnostics to `Point operation 'get'` (`418` of `877` unfiltered native diagnostics), excluding `459` `put`/`patch`/`delete` diagnostics (`delete`: 372, `put`: 68, `patch`: 19) whose Swagger counterpart is unassessed in production.

| Count | Swagger linter | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics | 551 | 418 |

**Analysis:** **Assessed coverage:** For `ParametersInPointGet`, `@azure-tools/typespec-azure-resource-manager/no-query-in-point-op` achieves **100.0% (42 / 42)** exact project overlap (`0` Swagger-only projects, `0` GET-only TypeSpec-only projects) across all 490 ARM projects. Raw Swagger (`551`) exceeds scoped GET TypeSpec (`418`) by `+133` because `Network` emits the same `26` unique GET query-parameter violations across multiple Swagger files (`+390` multi-file Swagger duplicates), partially offset by extra native GET diagnostics where the same source parameter property is reported per template/operation instantiation (`210` unique `(file, line, col, message)` locations vs. `418` raw GET diagnostics). Coverage of `ValidQueryParametersForPointOperations` (`put`/`patch`/`delete`, `459` native diagnostics) is **unassessed** against production Swagger because that rule is `stagingOnly`. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

| Difference (with evidence) | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | Analysis |
| --- | --- | ---: | --- |
| Multi-file Swagger emission in `Network` ([details](evidence-details.md#1-network-multi-file-swagger-emission)) | 359 / 26 | 52 | Grouped by unique `(project, path, verb, message)`. `Network` emits its `26` unique point-GET query parameter violations across multiple Swagger files (`+390` multi-file duplicates). **Coverage status:** covered. **Proposed action:** none (expected source vs. emitted-file multiplicity). |
| Per-operation / template-instantiation reporting on shared query parameter properties ([details](evidence-details.md#2-duplicate-location-native-get-diagnostics)) | 218 / 218 | 418 | Across the 42 affected projects, `218` unique Swagger file-independent violations correspond to `210` unique TypeSpec `(sourceFile, line, column, message)` locations (difference `-49`), while TypeSpec emits `208` additional raw diagnostics at identical source locations when shared parameter models/templates are visited across multiple operation instantiations (e.g., `DevTestLabs` `20` -> `40`, `AppService` `13` -> `26`). **Coverage status:** covered (with duplicate-location multiplicity). **Proposed action:** optional future deduplication by `(operation, parameter)` if noisy for authors; no coverage gap. |

**Signed reconciliation (`Swagger - TypeSpec`):** `551 - 418 = +133` = `+390` (`Network` multi-file Swagger emission: `551 - 218`) `-49` (file-independent Swagger `218` vs. unique TypeSpec GET `210`) `- 208` (TypeSpec duplicate-location instantiations: `418 - 210`) `+ 0` (unresolved).

## 4. Function-level coverage

| Behavior | Result | Analysis |
| --- | --- | --- |
| Reject non-`api-version` query parameters on ARM point `GET` operations (`ParametersInPointGet`) | Covered | Matches 42 / 42 Swagger projects (`0` Swagger-only, `0` GET TypeSpec-only) and unit tests in `no-query-in-point-op.test.ts`. |
| Reject non-`api-version` query parameters on ARM point `PUT`, `PATCH`, and `DELETE` operations (`ValidQueryParametersForPointOperations`) | Verified in native unit tests; Swagger parity unassessed in production baseline | Fires `459` native diagnostics (`delete`: 372, `put`: 68, `patch`: 19) across the 490 projects; Swagger counterpart is `stagingOnly: true` and not present in production baseline `swagger-arm-20261117-6eeeaa99`. |
| Allow `api-version` query parameter and list/collection GET query parameters (`$filter`, `$top`, etc.) | Covered | Verified across 448 GET-compliant ARM projects and unit tests. |

## NOTES

- **Assessed revision & baseline:** `Azure/typespec-azure` `main` @ `216ccf8e69c96faa956791399edc4fe648bd70d9` (`core` @ `c2b1bf62972de761df5aefe4337d611dc5e25c34`, merged rule PR [#5273](https://github.com/Azure/typespec-azure/pull/5273)), pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99` (`msyyc/azure-rest-api-specs` `evidence/shared-swagger-baseline` @ `2c35e1f6a7139768b03234983ad201d8fefa4d0b`, specs commit `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`), `--baseline-policy frozen-reference`.
- **Unfiltered native total:** `877` diagnostics across `67` projects (`418` `get` in-scope + `459` `put`/`patch`/`delete` excluded from production scorecard because `ValidQueryParametersForPointOperations` is `stagingOnly: true`).
- **Supporting evidence:** [ParametersInPointGet](members/ParametersInPointGet/migration.md), [ValidQueryParametersForPointOperations](members/ValidQueryParametersForPointOperations/migration.md), [evidence-details.md](evidence-details.md), [coverage.md](runs/run-1/coverage.md), [coverage.json](runs/run-1/coverage.json), [manifest.json](runs/run-1/manifest.json).
