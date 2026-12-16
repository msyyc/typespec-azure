# RepeatedPathInfo migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/no-repeated-path-info` is assessed against Swagger linter [`RepeatedPathInfo`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/repeated-path-info.md). Original migration linter PR: [Azure/typespec-azure#5526](https://github.com/Azure/typespec-azure/pull/5526).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed with zero compilation failures or exclusions against pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99`. Reported diagnostics are individual occurrences within the unprojected source comparison scope, with exhaustive pre-suppression capture across all 490 programs (`61` configured + `0` suppressed = `61`; `0` unmatched configured findings).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |             59 |              61 |

**Assessed coverage:** **23 / 23 (100.0%)** exact project overlap (`0` Swagger-only projects; `1` TypeSpec-only project `DocumentDB`; `488 / 490` exact 1:1 equal counts). All `59` Swagger findings are matched by the TypeSpec linter.

**Analysis:** Both additional TypeSpec findings (`-2`) occur on `@removed(...)` resources absent from latest emitted Swagger. Neither the Swagger linter nor the TypeSpec linter excludes `readOnly` / `@visibility(Lifecycle.Read)` properties. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Both columns use the section 2 source scope and exhaustive pre-suppression policy.

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [`@removed(...)` resources in `ConfidentialLedger` (`-1`) and `DocumentDB` (`-1`)](evidence-details.md) | 1 | 3 | Both extra TypeSpec findings are on resources removed before the latest emitted API version: `ConfidentialLedger` (`ManagedCCF.tsp:19`, `models.tsp:448` `appName`) and `DocumentDB` (`DataTransferJobGetResults.tsp:18`, `models.tsp:5907` `jobName`). Both are `@visibility(Lifecycle.Read)` and flagged in source mode while absent from latest Swagger. **Coverage status:** source-scope population difference. **Proposed action:** retain current TypeSpec linter check. |

**Raw-count reconciliation:** **`59 - 61 = (1 - 3) = -2`** (Swagger-higher excess `0`; TypeSpec-higher excess `2`; `488 / 490` equal; `0` unresolved residual; [evidence-details.md](evidence-details.md)).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Flag `PUT` body `properties`-bag fields whose wire name matches a path or query parameter | Covered | Restricts to `verb === "put"`, inspects `body.type`'s `properties` model via `walkJsonProperties` (including inherited models and `@encodedName("application/json", ...)`), matching `59 / 59` Swagger findings and `no-repeated-path-info.test.ts`. |
| Read-only / `@visibility(Lifecycle.Read)` properties | Parity (not excluded) | Neither Swagger `body-param-repeated-info.ts` nor TypeSpec `no-repeated-path-info.ts` excludes `readOnly` / `@visibility` properties (both extra hits are `@visibility(Lifecycle.Read)` and flagged). |
| Source-only / `@removed` declarations | Broader source scope | Expected unprojected source-mode behavior (`2` extra findings). |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `216ccf8e69` (rule identical on `origin/main` `38067df8fc`; core `c2b1bf6297`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`).
- **Counting evidence:** [evidence-details.md](evidence-details.md), [`runs/run-1/coverage.json`](runs/run-1/coverage.json), [`runs/run-1/coverage.md`](runs/run-1/coverage.md), [`runs/run-1/manifest.json`](runs/run-1/manifest.json).
- **Validation:** 490/490 projects assessed with exhaustive pre-suppression reconciliation (`0` unmatched); rule enabled in ARM `all` and currently disabled (`false`) in `@azure-tools/typespec-azure-rulesets/resource-manager`.
