# PostResponseCodes migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/no-empty-post-response` (synchronous ARM `POST 200` missing-body check, alongside `arm-post-operation-response-codes` and `no-response-body`) is assessed against Swagger linter [`PostResponseCodes`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/post-response-codes.md). Original migration linter PR: [Azure/typespec-azure#5638](https://github.com/Azure/typespec-azure/pull/5638).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed with zero compilation failures or exclusions against pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99`. Reported diagnostics compare **all** Swagger `PostResponseCodes` checks (`1,187` raw; `726` file-independent, including `540` raw / `387` file-independent `POST 200` without schema) against `no-empty-post-response` (`82` configured + `0` suppressed = `82` across `35` projects; `0` failures).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |          1,187 |              82 |

**Assessed coverage:** `no-empty-post-response` covers **35 / 116** projects with Swagger `200`-without-schema hits (`82` TypeSpec vs. `387` file-independent Swagger `200`-without-schema hits). Source inspection confirms a real coverage blind spot: `no-empty-post-response.ts:17` currently calls deprecated `getArmResources(program)`, skipping all custom, provider-level, and non-resource synchronous `POST 200` operations (tracked in [Azure/typespec-azure#6443](https://github.com/Azure/typespec-azure/issues/6443)). Exact separation between synchronous custom POST `200` misses and LRO POST `200` hits across the `81` Swagger-only projects remains unassessed until `#6443` merges.

**Analysis:** `PostResponseCodes` bundles 7 distinct checks (status-code sets, LRO markers, `200`/`202`/`204` bodies) that TypeSpec intentionally distributes across multiple rules (`arm-post-operation-response-codes` for status-code sets & LRO `200` body, `no-response-body` for `204` empty body, `lro-missing-polling-metadata` for LRO metadata, and `no-empty-post-response` for synchronous `POST 200` body). Fixing `#6443` will close the custom/provider synchronous `POST 200` blind spot; refresh this report after `#6443` is resolved. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Both columns use the section 2 full `PostResponseCodes` scope (`1,187` Swagger vs. `82` `no-empty-post-response`). Grouped Swagger counts show **file-independent paths** (`raw / file-independent`, total `726`).

| Difference (with evidence) | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [Status-code sets, `202`/`204` bodies, and LRO checks owned by other TypeSpec rules](evidence-details.md) | 647 / 339 | 0 | Owned outside `no-empty-post-response`: `arm-post-operation-response-codes` checks registered resource status-code sets & LRO `POST 200` body (`arm-post-response-codes.ts:57-63`); `no-response-body` checks empty `204` bodies (`no-response-body.ts:53`); `lro-missing-polling-metadata` (disabled by default) checks polling metadata. Note `arm-post-operation-response-codes` also relies on `getArmResources` and rejects LRO `204`. **Coverage status:** delegated to sibling rules (custom routes partially uncovered). **Proposed action:** retain rule split; verify custom routes after `#6443`. |
| [`POST 200` missing schema: multi-file duplication + custom/provider POST blind spot (`81` Swagger-only projects)](evidence-details.md) | 540 / 387 | 82 | `153` raw Swagger duplicates (`540 - 387`) plus `+305` file-independent excess combining LRO `POST 200` (owned by `arm-post-operation-response-codes`) and **custom/provider synchronous `POST 200` operations missed by `no-empty-post-response.ts:17`'s `getArmResources` traversal** (acknowledged in `no-empty-post-response.md:64-65`). **Coverage status:** partial — custom/provider synchronous `POST 200` missing. **Proposed action:** tracked in [Azure/typespec-azure#6443](https://github.com/Azure/typespec-azure/issues/6443). |

**Raw-count reconciliation:** **`1,187 - 82 = (647 - 0) + (540 - 82) = +647 + 458 = +1,105`** (file-independent: `726 - 82 = +644`; exact split between LRO `POST 200` and custom sync `POST 200` within the `+305` excess is unassessed pending `#6443`; [evidence-details.md](evidence-details.md)).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Synchronous ARM resource `POST 200` must have a non-void body | Covered (`no-empty-post-response`) | Covers registered `getArmResources` POST actions (`82` findings across `35` projects; `no-empty-post-response.test.ts`). |
| Synchronous custom/provider/non-resource ARM `POST 200` must have a non-void body | Missing — open issue ([Azure/typespec-azure#6443](https://github.com/Azure/typespec-azure/issues/6443)) | `no-empty-post-response.ts:17` iterates deprecated `getArmResources(program)` only. |
| `204` response must not have a body | Delegated (`no-response-body`) | Owned by `@azure-tools/typespec-azure-core/no-response-body` (`response204`, `no-response-body.ts:53`), NOT `arm-post-operation-response-codes`. |
| Status-code sets & LRO `POST 200` body | Delegated (`arm-post-operation-response-codes`) | Checked on registered resources in `arm-post-response-codes.ts:57-63` (differs from Swagger by also rejecting LRO `204`). |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `216ccf8e69` (identical on `origin/main` `c626402264`; core `c2b1bf6297`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`).
- **Counting evidence:** [evidence-details.md](evidence-details.md), [`runs/run-1/coverage.json`](runs/run-1/coverage.json), [`runs/run-1/coverage.md`](runs/run-1/coverage.md), [`runs/run-1/manifest.json`](runs/run-1/manifest.json).
- **Validation:** 490/490 projects assessed; rule enabled in ARM `all` and disabled (`false`) in `@azure-tools/typespec-azure-rulesets/resource-manager`.
- **Follow-ups:** [Azure/typespec-azure#6443](https://github.com/Azure/typespec-azure/issues/6443); refresh this report after the linked issue is resolved.
