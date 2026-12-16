# EvenSegmentedPathForPutOperation migration

## 1. Scope

- **TypeSpec linter:** `@azure-tools/typespec-azure-resource-manager/use-resource-path-for-put`
- **Original Swagger linter:** [`EvenSegmentedPathForPutOperation`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/even-segmented-path-for-put-operation.md)
- **Original migration PR:** [Azure/typespec-azure#5550](https://github.com/Azure/typespec-azure/pull/5550)

## 2. Coverage

Assessed **490 / 490 frozen ARM projects** (`0` failures/exclusions) against pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99` with exhaustive pre-suppression capture (`93` configured + `0` suppressed = **`93`**; `0` unmatched configured findings).

| Count | Swagger linter (raw / file-indep) | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics | 95 / 87 | 93 |

**Assessed coverage:** **23 / 23 (100.0%)** exact project overlap (`0` Swagger-only projects, `4` TypeSpec-only projects, `485 / 490` equal counts). All `87` unique Swagger paths are matched by TypeSpec. Both rules test the **identical** regex (`/.*\/providers\/\w+\.\w+(\/\w+\/(default|\{\w+\}))+$/`); all `6` additional TypeSpec diagnostics are verified unemitted source operations (`client.tsp`, `back-compatible.tsp`, or `@removed`).

## 3. Why diagnostic counts differ

| Difference (with evidence) | Swagger raw (file-indep) | TypeSpec | Analysis |
| --- | ---: | ---: | --- |
| [`Network` multi-file Swagger duplication](evidence-details.md) | 9 (`1`) | 1 | Swagger duplicates `1` violating PUT path across `9` Network Swagger files (`+8` raw excess); file-independent counts match **1 vs. 1**. |
| [Unemitted `client.tsp` / `back-compatible.tsp` / `@removed` PUT operations (`4` TS-only projects)](evidence-details.md) | 0 (`0`) | 6 | Both linters use the identical regex; none of these `6` operations exist in latest emitted Swagger at `6eeeaa99`: `Search` (`3`: `client.tsp:192, 459, 652` client-only `@put` overrides), `policy` (`1`: `client.tsp:46-48` `@scope` client-only `createById`), `ManagementGroups` (`1`: `back-compatible.tsp:162` `putSubscriptionCustomized`), and `PostgreSql` (`1`: `routes.tsp:166, 184` + `models.tsp:4286-4287` `@removed(Versions.v2026_10_01) @singleton("Default") DbAgent`). |

**Raw-count reconciliation:** **`95 - 93 = +8 - 6 = +2`** (file-independent: `87 - 93 = -6`; `485 / 490` equal; `0` unresolved residual).

## 4. Function-level coverage

| Behavior | Result | Analysis |
| --- | --- | --- |
| Enforce `/providers/{ns}(/{type}/{name}\|/{type}/default)+$` on ARM `PUT` paths | Covered (`use-resource-path-for-put`) | Uses the exact same regex as Swagger `az-arm.ts:618-633`, matching `87 / 87` unique Swagger paths and `23 / 23` violating ARM projects. |
| Shared regex boundaries (case-sensitive `default`, single-dot provider namespace `\w+\.\w+`, no hyphens) | Exact parity with Swagger | Both rules share identical regex constraints (`use-resource-path-for-put.ts:11` vs. `az-arm.ts:630`). |
| Source-only (`client.tsp` / `back-compatible.tsp` / `@removed`) PUT paths | Broader source scope in TypeSpec | Expected unprojected source-mode behavior (`6` extra findings across `4` projects). |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `216ccf8e69` (rule identical on `origin/main` `38067df8fc`; core `c2b1bf6297`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`).
- **Ruleset status:** Enabled in ARM `all`; currently disabled (`false`) in `@azure-tools/typespec-azure-rulesets/resource-manager`.
- **Receipts:** [evidence-details.md](evidence-details.md), [`runs/run-1/coverage.json`](runs/run-1/coverage.json), [`runs/run-1/coverage.md`](runs/run-1/coverage.md), [`runs/run-1/manifest.json`](runs/run-1/manifest.json).
