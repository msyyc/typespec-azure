# LroErrorContent migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/use-standard-error` is assessed against Swagger linter [`LroErrorContent`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/lro-error-content.md). Original migration linter PR: [Azure/typespec-azure#5451](https://github.com/Azure/typespec-azure/pull/5451).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed with zero compilation failures or exclusions against pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99`. Reported diagnostics compare Swagger `LroErrorContent` (`4,178` raw across `120` projects) against all `use-standard-error` diagnostics (`5,119` configured + `0` suppressed = `5,119` across `137` projects; `0` failures; rule is disabled by default in `resource-manager.ts`).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |          4,178 |           5,119 |

**Assessed coverage:** `use-standard-error` checks all non-`HEAD` ARM operations (not just LROs) for `@error`-marked responses using `Azure.ResourceManager.CommonTypes.ErrorResponse`. **Exact operation-level correspondence between the `4,178` LRO Swagger observations and the `5,119` all-operation TypeSpec diagnostics remains unassessed.** Source inspection identifies **five** concrete semantic gaps relative to `LroErrorContent`, including inherited library operations (`Legacy.Operations`, tracked in [Azure/typespec-azure#6446](https://github.com/Azure/typespec-azure/issues/6446)).

**Analysis:** Unlike `LroErrorContent` (which enforces common-types **v2+** `ErrorResponse` on all `4xx`/`5xx`/`default` responses of LROs), `use-standard-error` enforces `CommonTypes.ErrorResponse` (any version) on `@error`-marked responses across all non-`HEAD` project-owned operations, delegating common-types version enforcement to `arm-common-types-version` and leaving `HEAD`, unmarked `4xx`/`5xx` responses, and inherited library operations uncovered (`#6446`). Refresh with an operation-level join after `#6446` is resolved. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Both columns use the section 2 unprojected all-operation TypeSpec total (`5,119`) versus LRO-only Swagger total (`4,178`). Exact per-cause partitioning between LRO and non-LRO diagnostics remains unassessed.

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [Multi-file LRO Swagger duplication + common-types v1 / unmarked `4xx`-`5xx` / inherited library operations (`#6446`)](evidence-details.md) | 4,178 | 996 | `use-standard-error` misses: (1) common-types v2+ check (delegated to `arm-common-types-version`); (2) `HEAD` exemption; (3) inherited library operations (tracked in [Azure/typespec-azure#6446](https://github.com/Azure/typespec-azure/issues/6446)); and (4) unmarked `4xx`/`5xx` responses alongside a marked `@error` default (`use-standard-error.test.ts:350`; delegated `use-standard-response-codes` is disabled by default). Exact LRO-only overlap count is unassessed. **Coverage status:** partial (gaps documented; `#6446` open). **Proposed action:** fix `#6446` and rerun operation-level LRO join. |
| [Non-LRO operations, `missingErrorResponse` (`450`), and stricter standard-model identity across all ARM operations](evidence-details.md) | 0 | 4,123 | `use-standard-error` checks all non-`HEAD` operations (LRO and synchronous) and requires exact `CommonTypes.ErrorResponse` model identity, producing `5,119 - 996 = 4,123` additional TypeSpec diagnostics beyond matched counts. **Coverage status:** broader all-operation TypeSpec scope. **Proposed action:** retain all-operation rule scope. |

**Raw-count reconciliation:** **`4,178 - 5,119 = (4,178 - 996) + (0 - 4,123) = +3,182 - 4,123 = -941`** (note: exact LRO-vs-non-LRO operation-level partition is **unassessed** and will be re-measured after `#6446` is resolved; [evidence-details.md](evidence-details.md)).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Marked `@error` response payloads on non-`HEAD` project-owned LROs must use `CommonTypes.ErrorResponse` | Covered (`use-standard-error`) | Verified in `use-standard-error.ts:44-66` and `use-standard-error.test.ts`. |
| Common-types **v2+** version requirement (`v[2-9]` / `v[1-9]\d+`) | Delegated (`arm-common-types-version`) | `use-standard-error.ts:77-82` accepts any version of `Azure.ResourceManager.CommonTypes.ErrorResponse`. |
| Inherited library operations with custom errors (`Legacy.Operations<..., CustomError>`) | Missing — open issue ([Azure/typespec-azure#6446](https://github.com/Azure/typespec-azure/issues/6446)) | Library `locationContext` drops diagnostics on `target: operation`. |
| Unmarked `4xx`/`5xx` error responses & `HEAD` operations | Missing Swagger scope | Explicitly skipped by `use-standard-error.ts:39, 44-46` (`use-standard-error.test.ts:350`); `use-standard-response-codes` is disabled (`false`) in `resource-manager.ts:121`. |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `216ccf8e69` (identical on `origin/main` `c626402264`; core `c2b1bf6297`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`).
- **Counting evidence:** [evidence-details.md](evidence-details.md), [`runs/run-1/coverage.json`](runs/run-1/coverage.json), [`runs/run-1/coverage.md`](runs/run-1/coverage.md), [`runs/run-1/manifest.json`](runs/run-1/manifest.json).
- **Validation:** 490/490 projects assessed; rule enabled in ARM `all` and disabled (`false`) in `@azure-tools/typespec-azure-rulesets/resource-manager`.
- **Follow-ups:** [Azure/typespec-azure#6446](https://github.com/Azure/typespec-azure/issues/6446); refresh with operation-level LRO join after the linked issue is resolved.
