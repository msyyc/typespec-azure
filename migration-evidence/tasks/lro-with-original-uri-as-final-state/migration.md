# LroWithOriginalUriAsFinalState migration

## 1. Scope

The TypeSpec diagnostic `@azure-tools/typespec-azure-core/no-operation-at-original-uri` (alongside `@azure-tools/typespec-azure-core/invalid-final-state`) is assessed against Swagger linter [`LroWithOriginalUriAsFinalState`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/lro-with-original-uri-as-final-state.md).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed with zero compilation failures or exclusions against pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99`. Reported diagnostics are individual occurrences within the unprojected source comparison scope, with exhaustive pre-suppression capture across all 490 programs (`0` configured + `1` suppressed = `1`; `0` unmatched configured findings).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |              0 |               1 |

**Assessed coverage:** All **490 / 490** projects were evaluated (`489 / 490` equal at `0`; `0` Swagger-only; `1` TypeSpec-only). Because Swagger has `0` positive corpus hits, recall and semantic boundaries are verified directly by source inspection (`packages/typespec-azure-core/src/lro-helpers.ts:478-491`, `state/final-state.ts:39-48`) and 4 executed synthetic controls in section 4.

**Analysis:** Explicit `@useFinalStateVia("original-uri")` on `PUT`/`PATCH` without a sibling `GET` is caught by `no-operation-at-original-uri` (`Control 2`), and `@useFinalStateVia("original-uri")` on `DELETE` is rejected upfront by `invalid-final-state` (`Control 3` — correcting the prior report's inaccurate `DELETE` attribution). Three real boundaries remain documented with no code change planned (`0` Swagger hits across 490 ARM specs): implicit/computed `original-uri` resource `PUT`s without `@useFinalStateVia` (`Control 4`), raw `@TypeSpec.OpenAPI.extension` overrides, and `--no-emit` invocations where no enabled `resource-manager` rule calls `getLroMetadata` on `PUT`/`PATCH`. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Both columns use the section 2 source scope and exhaustive pre-suppression policy.

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [Source-only / suppressed explicit `@useFinalStateVia("original-uri")` finding](evidence-details.md#detailed-causal-notes-and-witnesses) | 0 | 1 | `1` TypeSpec-only finding captured via pre-suppression (`0` Swagger hits in the frozen corpus). **Coverage status:** covered for explicit `@useFinalStateVia("original-uri")`. **Proposed action:** retain current check; accept documented implicit-`PUT` and `--no-emit` boundaries with no code change planned. |

**Raw-count reconciliation:** **`0 - 1 = -1`** (`489 / 490` projects equal at `0`; Swagger-higher excess `0`; TypeSpec-higher excess `1`; `0` unresolved residual; [evidence-details.md](evidence-details.md)).

## 4. Function-level coverage

Verified against `packages/typespec-azure-core/src/lro-helpers.ts:478-491, 688, 730, 1074`, `state/final-state.ts:39-48`, and 4 executed synthetic controls on `@azure-tools/typespec-azure-core` (`216ccf8e69`):

| Behavior | Result | analysis |
| --- | --- | --- |
| Explicit `@useFinalStateVia("original-uri")` on `PUT`/`PATCH` with sibling `GET` at the same path | Compliant (`0` warnings) | Control 1 (`@put @pollingOperation(poll) @useFinalStateVia("original-uri")` with sibling `@get`) emits `0` diagnostics. |
| Explicit `@useFinalStateVia("original-uri")` on `PUT`/`PATCH` without sibling `GET` | Covered (`no-operation-at-original-uri`) | Control 2 emits `@azure-tools/typespec-azure-core/no-operation-at-original-uri` (`lro-helpers.ts:482`). |
| Explicit `@useFinalStateVia("original-uri")` on `DELETE` | Rejected upfront (`invalid-final-state`) | Control 3 emits `@azure-tools/typespec-azure-core/invalid-final-state` (`state/final-state.ts:39-48`: `original-uri` is restricted to `PUT`/`PATCH`/`POST`); `no-operation-at-original-uri` itself does not fire on `DELETE`. |
| Implicit/computed `original-uri` on LRO resource `PUT` without `@useFinalStateVia` and without sibling `GET` | Missing Swagger scope (accepted boundary) | Control 4 (`@put @pollingOperation(poll)` without `@useFinalStateVia` and without sibling `@get`) emits `0` diagnostics because `lro-helpers.ts:482` checks `finalStateOverride` only, even though `typespec-autorest` (`openapi.ts:643-654`) can emit `final-state-via: original-uri` on resource PUTs; raw `@extension("x-ms-long-running-operation-options", ...)` is also uncovered, and no enabled `resource-manager` rule invokes `getLroMetadata` on `PUT`/`PATCH` under `--no-emit`. |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `216ccf8e69` (identical on `origin/main` `c626402264`; core `c2b1bf6297`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`).
- **Counting evidence:** [evidence-details.md](evidence-details.md), [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json), [`runs/batch-20261215/manifest.json`](runs/batch-20261215/manifest.json).
- **Validation:** 490/490 projects assessed with exhaustive pre-suppression reconciliation (`0` unmatched); 4 synthetic `@azure-tools/typespec-azure-core` controls executed directly against built package.
