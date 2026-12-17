# ParametersSchemaAsTypeObject migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/use-model-request-body` is assessed against Swagger linter [`ParametersSchemaAsTypeObject`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/parameters-schema-as-type-object.md). Original migration linter PR: [Azure/typespec-azure#5361](https://github.com/Azure/typespec-azure/pull/5361).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed with zero compilation failures or exclusions against pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99`. Reported diagnostics are individual occurrences within the unprojected source comparison scope, with exhaustive pre-suppression capture across all 490 programs (`0` configured + `43` suppressed = `43`; `0` unmatched configured findings).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |             18 |              43 |

**Assessed coverage:** **9 / 9 (100.0%)** Swagger project overlap (`0` Swagger-only projects; `10` TypeSpec-only projects; `471 / 490` equal at `0`). Exact defect-level pairing across the `18` Swagger hits has not been separately enumerated beyond project overlap.

**Analysis:** `use-model-request-body` is stricter than Swagger: it rejects `Record<T>` (indexer models), `unknown`, `bytes`, and `TypeSpec.Http.File` bodies (allowing only `undefined`, `void`, `multipart`, and non-indexer `Model` bodies — correcting the prior report's inaccurate binary/`File` acceptance claim). It also lacks `isTemplateDeclarationOrInstance(operation)`, causing duplicate warnings on concrete aliases of project templates (such as `Automation`: `2` diagnostics at `1` unique location), tracked in [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438). See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Both columns use the section 2 source scope and exhaustive pre-suppression policy.

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [Stricter TypeSpec model-body check (`Record<T>`, `unknown`, `File`/`bytes`) & unemitted source operations (`10` TypeSpec-only + overlapping projects)](evidence-details.md) | 17 | 41 | Swagger (`az-arm.ts:808-819`) permits `type: "object"` dictionaries (`Record<T>`) and schemaless `unknown` (`{}`), whereas `use-model-request-body.ts:25-44` requires `body.bodyKind === "single" && type.kind === "Model" && type.indexer === undefined` (exempting only `undefined`, `void`, and `multipart`). **Coverage status:** stricter TypeSpec policy / source scope. **Proposed action:** retain rule semantics. |
| [Template-alias duplication (`Automation`: `2` TypeSpec hits at `1` unique location)](evidence-details.md) | 1 | 2 | `use-model-request-body.ts:16` has no `isTemplateDeclarationOrInstance(operation)` guard, firing twice on concrete aliases of project templates. **Coverage status:** confirmed TypeSpec linter bug. **Proposed action:** tracked in [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438). |

**Raw-count reconciliation:** **`18 - 43 = (17 - 41) + (1 - 2) = -24 - 1 = -25`** (Swagger-higher excess `0`; TypeSpec-higher excess `25`; `471 / 490` equal; `0` unresolved arithmetic residual; [evidence-details.md](evidence-details.md)).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Require non-indexer `Model` request body (allowing both named and inline anonymous `{ ... }` models) | Covered | `use-model-request-body.ts:43-45` (`type.kind === "Model" && type.indexer === undefined`) and `use-model-request-body.test.ts:152` (inline anonymous model allowed); matches `9 / 9` violating ARM projects. |
| Exempt bodyless (`undefined`), `void`, and `multipart` request bodies; reject `File`, `bytes`, scalars, arrays, `Record<T>`, and `unknown` | Covered (stricter than Swagger) | `use-model-request-body.ts:19-26` and `use-model-request-body.test.ts:235-248` (`it("reports file request bodies", ...)` — binary/`File` payloads are rejected, not accepted; only `multipart` is exempt). |
| Template traversal (`op upload is Upload<bytes>`) | Open issue ([Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438)) | Missing `isTemplateDeclarationOrInstance(operation)` guard double-fires on project-template aliases. |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `216ccf8e69` (identical on `origin/main` `c626402264`; core `c2b1bf6297`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`).
- **Counting evidence:** [evidence-details.md](evidence-details.md), [`runs/run-1/coverage.json`](runs/run-1/coverage.json), [`runs/run-1/coverage.md`](runs/run-1/coverage.md), [`runs/run-1/manifest.json`](runs/run-1/manifest.json).
- **Validation:** 490/490 projects assessed with exhaustive pre-suppression reconciliation (`0` unmatched); rule enabled by default in `@azure-tools/typespec-azure-rulesets/resource-manager`.
- **Follow-ups:** [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438); refresh this report after the linked issue is resolved.
