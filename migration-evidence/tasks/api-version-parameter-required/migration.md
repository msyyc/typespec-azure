# ApiVersionParameterRequired migration

## 1. Scope

The TypeSpec linters `@azure-tools/typespec-azure-core/operation-missing-api-version` and `@azure-tools/typespec-azure-resource-manager/use-api-version` are assessed against Swagger linter [`ApiVersionParameterRequired`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/api-version-parameter-required.md).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed with zero compilation failures or exclusions against pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99`. Reported diagnostics are individual occurrences within the unprojected source comparison scope, with exhaustive pre-suppression capture across all 490 programs (`0` configured + `32` suppressed = `32`: `31` from `use-api-version` and `1` from `operation-missing-api-version`; `0` unmatched configured findings).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |              0 |              32 |

**Assessed coverage:** All **490 / 490** projects were evaluated (`484 / 490` equal at `0`; `0` Swagger-only; `6` TypeSpec-only projects: `resources`, `KeyVault`, `SignalRService`, `policy`, `CostManagement`, `Storage`). Because the Swagger linter has `0` positive corpus hits, true-positive recall and boundaries are established directly by 6 executed synthetic controls in section 4.

**Analysis:** Both rules catch missing `api-version` parameters on standard versioned ARM operations, while `32` TypeSpec-only suppressed findings reflect stricter `ApiVersionParameter` enforcement and unemitted `client.tsp`/`back-compatible.tsp` operations. Open implementation issue [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438) tracks missing template guards in `operation-missing-api-version`; `use-api-version`'s `isTemplateInstance` skip (Phase 2) is deferred to avoid CI churn on an enabled rule with zero real corpus gap. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Both columns use the section 2 source scope and exhaustive pre-suppression policy.

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [Client/back-compat and custom operations missing `ApiVersionParameter` (`6` TypeSpec-only projects)](evidence-details.md#detailed-causal-notes-and-witnesses) | 0 | 32 | `use-api-version` emits `31` suppressed warnings across `6` projects (primarily `client.tsp`/`back-compatible.tsp` helper operations or custom operations declaring a plain parameter instead of `CommonTypes.ApiVersionParameter`), and `operation-missing-api-version` emits `1` suppressed warning. **Coverage status:** stricter TypeSpec policy / source scope. **Proposed action:** retain checks; track template-guard cleanup in [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438). |

**Raw-count reconciliation:** **`0 - 32 = -32`** (`484 / 490` projects equal at `0`; Swagger-higher excess `0`; TypeSpec-higher excess `32`; `0` unresolved residual; [evidence-details.md](evidence-details.md)).

## 4. Function-level coverage

Verified against `operation-missing-api-version.ts`, `use-api-version.ts`, and 6 executed synthetic controls (`216ccf8e69`):

| Behavior | Result | analysis |
| --- | --- | --- |
| Missing `api-version` parameter on a versioned ARM operation | Covered | Both `use-api-version` and `operation-missing-api-version` fire on executed missing-parameter controls; spreading `...ApiVersionParameter` passes cleanly (`0` warnings). |
| Non-query `api-version` placement (e.g., `@header("api-version") apiVersion: string`) | Covered by `use-api-version`; partial in `operation-missing-api-version` | Control `@header("api-version") apiVersion: string` fires `use-api-version` (`1` warning) but passes `operation-missing-api-version` (`0` warnings, checks authored `prop.name === "apiVersion"` + `string` without checking `@query` or wire name). |
| Unversioned namespace operations | Bypassed in `operation-missing-api-version` | Executed unversioned control emits `0` warnings because `getVersions(program, op)[1] === undefined`; relies on `@azure-tools/typespec-azure-core/require-versioned`. |
| Template traversal (`operation-missing-api-version` duplicates; `use-api-version` `isTemplateInstance` skip) | Open issue (`#6438`) | `operation-missing-api-version` lacks `isTemplateDeclarationOrInstance` (tracked in [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438)); `use-api-version.ts:19` skips `isTemplateInstance(operation)` (Phase 2 deferred). |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `216ccf8e69` (identical on `origin/main` `c626402264`; core `c2b1bf6297`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`).
- **Counting evidence:** [evidence-details.md](evidence-details.md), [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json), [`runs/batch-20261215/manifest.json`](runs/batch-20261215/manifest.json).
- **Validation:** 490/490 projects assessed with exhaustive pre-suppression reconciliation (`0` unmatched); 6 synthetic controls executed; rules enabled in `@azure-tools/typespec-azure-rulesets/resource-manager`.
- **Follow-ups:** [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438); refresh this report after the linked issue is resolved.
