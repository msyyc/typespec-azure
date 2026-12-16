# EvenSegmentedPathForPutOperation migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/use-resource-path-for-put` is assessed against Swagger linter [`EvenSegmentedPathForPutOperation`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/even-segmented-path-for-put-operation.md). Original migration linter PR: [Azure/typespec-azure#5550](https://github.com/Azure/typespec-azure/pull/5550).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed with zero compilation failures or exclusions against pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99`. Reported diagnostics are individual occurrences within the unprojected source comparison scope, with exhaustive pre-suppression capture across all 490 programs (`93` configured + `0` suppressed = `93`; `0` unmatched configured findings).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |             95 |              93 |

**Assessed coverage:** **23 / 23 (100.0%)** exact project overlap (`0` Swagger-only projects; `4` TypeSpec-only projects; `485 / 490` equal counts). All `87` unique file-independent Swagger paths are matched 1:1 by the TypeSpec linter.

**Analysis:** Both linters test the identical regex (`/.*\/providers\/\w+\.\w+(\/\w+\/(default|\{\w+\}))+$/`). The entire net count difference comes from multi-file Swagger duplication in `Network` (`+8`) and `6` unemitted TypeSpec source operations (`client.tsp`, `back-compatible.tsp`, and `@removed`) absent from latest emitted Swagger. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Both columns use the section 2 source scope and exhaustive pre-suppression policy. Grouped Swagger counts show **file-independent paths** (`raw / file-independent`).

| Difference (with evidence) | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [`Network` multi-file Swagger duplication](evidence-details.md) | 9 / 1 | 1 | Swagger duplicates `1` violating `PUT` path across `9` Network Swagger files (`+8` raw excess); file-independent counts match `1` vs. `1`. **Coverage status:** covered. **Proposed action:** no code change recommended. |
| [Unemitted `client.tsp` / `back-compatible.tsp` / `@removed` `PUT` operations (`4` TypeSpec-only projects)](evidence-details.md) | 0 / 0 | 6 | All `6` operations are absent from latest emitted Swagger at `6eeeaa99`: `Search` (`3`: `client.tsp:192, 459, 652`), `policy` (`1`: `client.tsp:46-48`), `ManagementGroups` (`1`: `back-compatible.tsp:162`), and `PostgreSql` (`1`: `routes.tsp:166, 184` + `models.tsp:4286-4287` `@removed(Versions.v2026_10_01)`). **Coverage status:** source-scope population difference. **Proposed action:** retain current TypeSpec linter check. |

**Raw-count reconciliation:** **`95 - 93 = (9 - 1) + (0 - 6) = +8 - 6 = +2`** (file-independent: `87 - 93 = -6`; `485 / 490` equal; `0` unresolved residual; [evidence-details.md](evidence-details.md)).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Enforce `/providers/{ns}(/{type}/{name}\|/{type}/default)+$` on ARM `PUT` paths | Covered | Identical regex to Swagger `az-arm.ts:618-633` (`use-resource-path-for-put.ts:11`), matching `87 / 87` unique Swagger paths and `23 / 23` violating ARM projects. |
| Shared regex boundaries (case-sensitive `default`, single-dot provider namespace `\w+\.\w+`, no hyphens) | Exact parity | Both linters share identical regex boundaries. |
| Source-only (`client.tsp`, `back-compatible.tsp`, `@removed`) `PUT` paths | Broader source scope | Expected unprojected source-mode behavior (`6` findings across `4` projects). |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `216ccf8e69` (rule identical on `origin/main` `38067df8fc`; core `c2b1bf6297`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`).
- **Counting evidence:** [evidence-details.md](evidence-details.md), [`runs/run-1/coverage.json`](runs/run-1/coverage.json), [`runs/run-1/coverage.md`](runs/run-1/coverage.md), [`runs/run-1/manifest.json`](runs/run-1/manifest.json).
- **Validation:** 490/490 projects assessed with exhaustive pre-suppression reconciliation (`0` unmatched); rule enabled in ARM `all` and currently disabled (`false`) in `@azure-tools/typespec-azure-rulesets/resource-manager`.
