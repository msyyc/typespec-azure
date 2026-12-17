# AvoidAnonymousParameter and AvoidAnonymousTypes migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-core/no-unnamed-types` (alongside `@azure-tools/typespec-azure-resource-manager/arm-no-record` for ARM `Record<T>` parameters and properties) is assessed against Swagger linters [`AvoidAnonymousParameter`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/avoid-anonymous-parameter.md) and [`AvoidAnonymousTypes`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/avoid-anonymous-types.md). Original migration linter PRs: [Azure/typespec-azure#5522](https://github.com/Azure/typespec-azure/pull/5522) and [Azure/typespec-azure#5551](https://github.com/Azure/typespec-azure/pull/5551).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed with zero compilation failures or exclusions against pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99`. Reported diagnostics are combined individual occurrences across both mapped Swagger linters (`5` `AvoidAnonymousParameter` + `32` `AvoidAnonymousTypes` = `37`) versus `@azure-tools/typespec-azure-core/no-unnamed-types` (`0` configured + `46` suppressed = `46`; exhaustive pre-suppression capture across all 490 programs with `0` unmatched configured findings).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |             37 |              46 |

**Assessed coverage:** `no-unnamed-types` covers inline anonymous `{ ... }` models/unions/responses directly, while **all `5 / 5` `AvoidAnonymousParameter` hits and `9` dictionary-property `AvoidAnonymousTypes` hits in ARM are `Record<T>` shapes delegated to `@azure-tools/typespec-azure-resource-manager/arm-no-record`** (which currently has open dictionary-shape gaps for `...Record<T>`, `Record<T> | null`, and `Record<T>[]` tracked in [Azure/typespec-azure#6441](https://github.com/Azure/typespec-azure/issues/6441)). Both Swagger rules also live in `az-common.ts` (Data Plane), where `arm-no-record` is not enabled and Data Plane `Record<string>` parameters/properties remain uncovered. Per-member notes: [AvoidAnonymousParameter](members/AvoidAnonymousParameter/migration.md) and [AvoidAnonymousTypes](members/AvoidAnonymousTypes/migration.md).

**Analysis:** In ARM specs, `no-unnamed-types` + `arm-no-record` cover inline anonymous models and `Record<T>` dictionaries once `#6441` lands, while Data Plane `Record<string>` parameters/properties and untested `allOf` inline-object branches remain documented boundaries. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Both columns use the section 2 two-member scope (`37` Swagger vs. `46` `no-unnamed-types` alone) and exhaustive pre-suppression policy.

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [`Record<T>` parameters (`5` `AvoidAnonymousParameter`) & dictionary properties (`9` `AvoidAnonymousTypes`) delegated to `arm-no-record`](members/AvoidAnonymousParameter/migration.md) | 14 | 0 | `no-unnamed-types` does not flag `Record<T>` parameters or properties (`Record` has `name === "Record"`); in ARM, `arm-no-record` owns `Record<T>` (with open shape gaps tracked in [Azure/typespec-azure#6441](https://github.com/Azure/typespec-azure/issues/6441)). **Coverage status:** delegated to `arm-no-record` in ARM; missing in Data Plane (`az-common.ts`). **Proposed action:** refresh after `#6441` is resolved. |
| [Inline anonymous models/unions/responses matched + broader TypeSpec source scope (`no-unnamed-types`)](members/AvoidAnonymousTypes/migration.md) | 23 | 46 | Net `-23`: `no-unnamed-types` covers inline anonymous `{ ... }` models/enums/scalars, template-argument bodies, and concrete response `Record<T>` instances, plus additional unemitted/client source declarations. **Coverage status:** covered / broader source scope. **Proposed action:** retain current checks. |

**Raw-count reconciliation:** **`37 - 46 = (14 - 0) + (23 - 46) = +14 - 23 = -9`** (`0` unresolved arithmetic residual; [evidence-details.md](evidence-details.md)).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Inline anonymous `{ ... }` models, enums, scalars, unnamed unions, and concrete response `Record<T>` | Covered (`no-unnamed-types`) | `no-unnamed-types.ts:72-99, 128-136, 191-211` ([AvoidAnonymousTypes](members/AvoidAnonymousTypes/migration.md)). |
| ARM `Record<T>` request body parameters and model properties | Delegated to `arm-no-record` (issue `#6441` open) | `arm-no-record` covers direct `Record<T>` in ARM; spread/nullable/array dictionary gaps tracked in [Azure/typespec-azure#6441](https://github.com/Azure/typespec-azure/issues/6441) ([AvoidAnonymousParameter](members/AvoidAnonymousParameter/migration.md)). |
| Data Plane `Record<string>` parameters/properties (`az-common.ts`) & inline `allOf` objects | Uncovered in Data Plane / untested | `arm-no-record` is ARM-only and `bad-record-type` checks only `Record<unknown>`; inline `allOf` object branch lacks a dedicated unit test. |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `216ccf8e69` (identical on `origin/main` `c626402264`; core `c2b1bf6297`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`).
- **Counting evidence:** [AvoidAnonymousParameter](members/AvoidAnonymousParameter/migration.md), [AvoidAnonymousTypes](members/AvoidAnonymousTypes/migration.md), [evidence-details.md](evidence-details.md), [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json), [`runs/batch-20261215/manifest.json`](runs/batch-20261215/manifest.json).
- **Validation:** 490/490 projects assessed with exhaustive pre-suppression reconciliation (`0` unmatched); `no-unnamed-types` enabled by default in `@azure-tools/typespec-azure-rulesets/resource-manager`.
- **Follow-ups:** [Azure/typespec-azure#6441](https://github.com/Azure/typespec-azure/issues/6441); refresh this report after the linked issue is resolved.
