# LroWithOriginalUriAsFinalState migration

## 1. Scope

The TypeSpec library diagnostic `@azure-tools/typespec-azure-core/no-operation-at-original-uri` (a `$lib.diagnostics` warning emitted by `getLroMetadata`, not a `$linter.rules` rule) is assessed against Swagger linter [LroWithOriginalUriAsFinalState](https://github.com/Azure/azure-openapi-validator/blob/main/docs/lro-with-original-url-as-final-state.md).

## 2. Coverage

The frozen ARM comparison assessed **490 / 490 projects** with **zero compilation failures or exclusions**, reusing the pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99`.

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |              0 |               1 |

TypeSpec comprises **0 configured + 1 captured suppressed** diagnostic across **1 project** (`Microsoft.Security/Security/AlertsAPI`). Because `no-operation-at-original-uri` is emitted inside `Azure.Core.getLroMetadata(program, op)` (and is not called by `azure-core`'s `$onValidate`), the coverage worker invoked `getLroMetadata` over every non-template operation in each compiled program while checking actual compiler suppression handling.

**Assessed coverage:** All 490/490 projects were evaluated (**489 / 490** equal at `0`). Zero projects trigger `LroWithOriginalUriAsFinalState` in the frozen Swagger baseline; the single TypeSpec finding (`AlertsAPI/routes.tsp:55`, `simulate`) is a **`@post`** operation with `@useFinalStateVia("original-uri")` and no sibling `GET` (explicitly suppressed in source).

**Analysis:** The `-1` count difference is 100% explained by HTTP verb scope: Swagger `LroWithOriginalUriAsFinalState` checks only `[put, patch, delete]` (delegating `post` to `LroPostMustNotUseOriginalUriAsFinalState`), whereas TypeSpec's `no-operation-at-original-uri` checks all verbs including `@post`. Note one important activation nuance: in normal TypeSpec usage, `no-operation-at-original-uri` fires only when something calls `getLroMetadata` (e.g., `@azure-tools/typespec-autorest` during emit, or ARM LRO linter rules). See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

| Difference (with evidence)                                                                                                  | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis                                                                                                                                                                                                                 |
| --------------------------------------------------------------------------------------------------------------------------- | ------------------: | --------------------------------------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [`Security/AlertsAPI`: `@post` with `@useFinalStateVia("original-uri")` and no sibling `GET`](evidence-details.md#detailed-causal-notes-and-witnesses) |                   0 |                                       1 | `AlertsAPI/routes.tsp:50-55` (`simulate`) is a `@post` operation explicitly suppressing `no-operation-at-original-uri` and `invalid-final-state`. Swagger's `LroWithOriginalUriAsFinalState` selector matches only `[put, patch, delete]`, so it does not flag `@post`. Broader TypeSpec check; no defect. |

**Raw-count reconciliation:** **`0 - 1 = -1`** (Swagger-higher excess `0`, TypeSpec-higher excess `1`, `489 / 490` projects equal at `0`). **Zero unexplained residual.**

## 4. Function-level coverage

| Behavior                                                                                     | Result                                     | analysis                                                                                                                                                                                             |
| -------------------------------------------------------------------------------------------- | ------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Explicit `@useFinalStateVia("original-uri")` on `PUT`/`PATCH`/`DELETE` without sibling `GET` | Covered (`no-operation-at-original-uri`)   | Verified by canonical `azure-core` tests and injected-package worker control (`native-coverage-worker.test.ts`, both unsuppressed and `#suppress`-ed) ([source](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-core/src/lro-helpers.ts)). |
| Explicit `@useFinalStateVia("original-uri")` on `POST` without sibling `GET`                 | Covered in TypeSpec (broader than Swagger) | Witnessed in `Security/AlertsAPI/routes.tsp:55` (suppressed). Swagger handles `POST` separately under `LroPostMustNotUseOriginalUriAsFinalState`.                                                  |
| Implicit computed `original-uri` final state (without `@useFinalStateVia("original-uri")`)   | Intentional narrowing                      | `lro-helpers.ts` checks `finalStateOverride === FinalStateValue.originalUri` so only explicit opt-in triggers the warning; natural computed resource-PUT `original-uri` is exempt.                   |
| Execution timing (library diagnostic vs `$onValidate` / `$linter.rules`)                     | Activation boundary                        | Fires only when `getLroMetadata` is invoked (during AutoRest emission or ARM LRO lint rules), not under bare `tsp compile --no-emit` with lint disabled.                                             |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `main` at `216ccf8e69` (core `c2b1bf6297`, Azure `0.74.0`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`). Evidence-only backfill run.
- **Target kind & provenance:** `@azure-tools/typespec-azure-core/no-operation-at-original-uri` is a `$lib.diagnostics` warning (`severity: "warning"`), evaluated via `explicit-getLroMetadata` over all non-template operations across all 490 programs.
- **Validation:** 490/490 projects assessed; injected-package unsuppressed + `#suppress`-ed controls passed in `native-coverage-worker.test.ts`. Full evidence: [evidence-details.md](evidence-details.md) and [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json).
