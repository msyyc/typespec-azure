# ResponseSchemaSpecifiedForSuccessStatusCode migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/no-response-body` (`default` message: non-`204`/`202` response body check) is assessed against Swagger linter [`ResponseSchemaSpecifiedForSuccessStatusCode`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/response-schema-specified-for-success-status-code.md).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed with zero compilation failures or exclusions against pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99`. Reported diagnostics are individual occurrences within the unprojected source comparison scope, with exhaustive pre-suppression capture across all 490 programs (`0` configured + `66` suppressed = `66`; `0` unmatched configured findings). `313` unrelated `204` response-body diagnostics (`response204`, owned by `DeleteResponseBodyEmpty`) are excluded from this count and preserved in [evidence-details.md](evidence-details.md).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |             23 |              66 |

**Assessed coverage:** **9 / 9 (100.0%)** Swagger project overlap and **9 / 9 (100.0%)** exact defect-level match on all unique PUT `200`/`201` observations (`0` Swagger-only projects; `32` TypeSpec-only projects; `451 / 490` equal).

**Analysis:** The TypeSpec linter matches all 9 unique PUT findings while flagging `57` broader non-PUT (`GET`/`PATCH`/`POST`/`DELETE`) bodyless success responses and unemitted source operations. Two known implementation boundaries—`responses.find(...)` inspecting only the first non-`204`/`202` response without a `2xx` filter ([Azure/typespec-azure#6439](https://github.com/Azure/typespec-azure/issues/6439), closed as `not planned`) and blanket `isTemplateInstance(operation)` skipping exposed operations inherited from templated interfaces ([Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438) Phase 2, deferred to avoid specs-CI churn)—cause `0` misses on the 490-project ARM corpus. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Both columns use the section 2 `default`-message scope (`response204` excluded) and exhaustive pre-suppression policy. Grouped Swagger counts show **file-independent PUT paths** (`raw / file-independent`).

| Difference (with evidence) | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [Multi-file Swagger duplication (`Network` `14` -> `1` unique PUT)](evidence-details.md#top-project-differences) | 14 / 1 | 1 | Swagger repeats `1` violating PUT path across `14` Network Swagger files (`+13` raw excess); file-independent counts match `1` vs. `1`. **Coverage status:** covered. **Proposed action:** no code change recommended. |
| [Broader non-PUT (`GET`/`PATCH`/`POST`/`DELETE`) success responses & unemitted source ops (`32` TypeSpec-only + overlapping projects)](evidence-details.md#detailed-causal-notes-and-witnesses) | 9 / 8 | 65 | Swagger checks only `PUT` `200`/`201`, whereas `no-response-body` (`default`) checks non-`204`/`202` bodies across `GET`/`PUT`/`PATCH` and non-`200` `POST`/`DELETE` (`-56` net). **Coverage status:** broader TypeSpec scope. **Proposed action:** retain current rule scope. |

**Raw-count reconciliation:** **`23 - 66 = (14 - 1) + (9 - 65) = +13 - 56 = -43`** (file-independent: `9 - 66 = -57`; `0` unresolved residual; [evidence-details.md](evidence-details.md)).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Require non-empty response body on `PUT` `200`/`201` responses | Covered | Exact `9 / 9` unique PUT defect match (`no-response-body.ts:25-39`); note `no-response-body.test.ts` has minimal unit test coverage for multi-status `PUT 200`/`201`. |
| Multi-response ordering & non-`2xx` first-match (`responses.find(...)`) | Deferred limitation (`#6439` closed) | `no-response-body.ts:29` uses `.find((v) => v.statusCodes !== 204 && v.statusCodes !== 202)` without a `2xx` filter, so an earlier non-empty `200` can hide an empty `201` or an empty error response can warn; `0 / 9` corpus misses, closed as `not planned` in [Azure/typespec-azure#6439](https://github.com/Azure/typespec-azure/issues/6439). |
| Exposed operations inherited from templated interfaces | Deferred limitation (`#6438` Phase 2) | `no-response-body.ts` skips `isTemplateInstance(operation)` (Phase 2 deferred to avoid enabled-rule specs-CI churn; `0 / 9` corpus misses). |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `216ccf8e69` (rule identical on `origin/main` `c626402264`; core `c2b1bf6297`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`).
- **Counting evidence:** [evidence-details.md](evidence-details.md), [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json), [`runs/batch-20261215/manifest.json`](runs/batch-20261215/manifest.json).
- **Validation:** 490/490 projects assessed with exhaustive pre-suppression reconciliation (`0` unmatched); rule enabled by default in `@azure-tools/typespec-azure-rulesets/resource-manager`.
- **Follow-ups:** [Azure/typespec-azure#6439](https://github.com/Azure/typespec-azure/issues/6439) closed as `not planned`; Phase 2 of [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438) deferred.
