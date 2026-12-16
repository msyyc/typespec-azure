# RepeatedPathInfo migration

## 1. Scope

- **TypeSpec linter:** `@azure-tools/typespec-azure-resource-manager/no-repeated-path-info`
- **Original Swagger linter:** [`RepeatedPathInfo`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/repeated-path-info.md)
- **Original migration PR:** [Azure/typespec-azure#5526](https://github.com/Azure/typespec-azure/pull/5526)

## 2. Coverage

Assessed **490 / 490 frozen ARM projects** (`0` failures/exclusions) against pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99` with exhaustive pre-suppression capture (`61` configured + `0` suppressed = **`61`**; `0` unmatched configured findings).

| Count | Swagger linter (raw / file-indep) | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics | 59 / 59 | 61 |

**Assessed coverage:** **23 / 23 (100.0%)** exact project overlap (`0` Swagger-only projects, `1` TypeSpec-only project `DocumentDB`, `488 / 490` exact 1:1 equal counts). Every one of the `59` Swagger findings is matched by TypeSpec; both extra TypeSpec diagnostics come from `@removed(...)` resources absent from latest emitted Swagger.

## 3. Why diagnostic counts differ

| Difference (with evidence) | Swagger | TypeSpec | Analysis |
| --- | ---: | ---: | --- |
| [`@removed(...)` resources in `ConfidentialLedger` (`-1`) and `DocumentDB` (`-1`)](evidence-details.md) | 1 | 3 | Both additional TypeSpec findings are on resources removed before the latest emitted API version: `ConfidentialLedger` `ManagedCCF.tsp:19` / `models.tsp:448` (`appName`, `@visibility(Lifecycle.Read)`) and `DocumentDB` `DataTransferJobGetResults.tsp:18` / `models.tsp:5907` (`jobName`, `@visibility(Lifecycle.Read)`). Because source-mode runs inspect all authored declarations, TypeSpec flags them while latest-version Swagger does not emit them. |

**Raw-count reconciliation:** **`59 - 61 = -2`** (`+0` Swagger-higher excess, `-2` TypeSpec-higher excess, `488 / 490` equal, `0` unresolved residual).

## 4. Function-level coverage

| Behavior | Result | Analysis |
| --- | --- | --- |
| Flag `PUT` body `properties`-bag fields whose wire name matches a path or query parameter | Covered (`no-repeated-path-info`) | Restricts to `verb === "put"`, inspects `body.type`'s `properties` model via `walkJsonProperties` (covering inherited models and `@encodedName("application/json", ...)` wire names), matching `59 / 59` Swagger findings and `no-repeated-path-info.test.ts`. |
| Read-only / `@visibility` properties | **Not excluded (matches Swagger)** | Neither Swagger `body-param-repeated-info.ts` nor TypeSpec `no-repeated-path-info.ts` excludes `readOnly` / `@visibility(Lifecycle.Read)` properties (both `ConfidentialLedger` `appName` and `DocumentDB` `jobName` are flagged). |
| Source-only / `@removed` declarations | Broader source scope in TypeSpec | Expected unprojected source-mode behavior (`2` extra findings). |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `216ccf8e69` (rule identical on `origin/main` `38067df8fc`; core `c2b1bf6297`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`).
- **Ruleset status:** Enabled in ARM `all`; currently disabled (`false`) in `@azure-tools/typespec-azure-rulesets/resource-manager`.
- **Receipts:** [evidence-details.md](evidence-details.md), [`runs/run-1/coverage.json`](runs/run-1/coverage.json), [`runs/run-1/coverage.md`](runs/run-1/coverage.md), [`runs/run-1/manifest.json`](runs/run-1/manifest.json).
