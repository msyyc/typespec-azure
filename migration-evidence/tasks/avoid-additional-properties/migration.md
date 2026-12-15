# AvoidAdditionalProperties migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/arm-no-record` is assessed against Swagger linter [AvoidAdditionalProperties](https://github.com/Azure/azure-openapi-validator/blob/main/docs/avoid-additional-properties.md).

## 2. Coverage

The frozen ARM comparison assessed **490 / 490 projects** with **zero compilation failures or exclusions**, reusing the pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99`.

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |          1,535 |           1,755 |

TypeSpec comprises **0 configured + 1,755 captured suppressed** diagnostics (`1,747` property/parameter `default` messages + `8` model `is Record` messages) with exact multiset reconciliation (`0` unmatched).

**Assessed coverage:** All 490/490 projects were evaluated. Out of **275** Swagger-affected projects, **266 (96.7%)** have corresponding captured `arm-no-record` diagnostics in TypeSpec. **9** projects are Swagger-only (`21` raw Swagger diagnostics) and **97** projects are TypeSpec-only.

**Analysis:** Project overlap is high (266/275), but investigating all 9 Swagger-only projects reveals **two genuine semantic gaps** in `arm-no-record`: (1) models spreading `...Record<T>` (which populates `model.indexer` without setting `baseModel`/`sourceModel`), and (2) nullable/union properties such as `Record<string> | null` (which bypass `modelProperty`'s direct `prop.type.name === "Record"` check). Conversely, TypeSpec flags more projects overall (363 vs 275) because it does not exempt `tags` / `userAssignedIdentities` / `delegatedResources` and inspects all declared API versions. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

| Difference (with evidence)                                                                                                  | Swagger diagnostics (raw / paths) | TypeSpec diagnostics for the same check | analysis                                                                                                                                                                                                                              |
| --------------------------------------------------------------------------------------------------------------------------- | --------------------------------: | --------------------------------------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Multi-file Swagger reference multiplicity (`SQL`, `Network`, `DataFactory`, `MachineLearningServices`)](evidence-details.md#detailed-causal-notes-and-witnesses) |                         634 / 221 |                                     150 | `SQL` (341 raw / 11 paths vs 26 TypeSpec, `+315`) and `Network` (94 raw / 11 paths vs 27 TypeSpec, `+67`) repeat shared definitions across many Swagger files; `DataFactory` (`+61`) and `MachineLearningServices` (`+41`) also combine multi-version/spread differences. |
| [9 Swagger-only projects: `...Record<T>` spreads and `Record<T> \| null` unions](evidence-details.md#detailed-causal-notes-and-witnesses) |                           21 / 21 |                                       0 | **Genuine TypeSpec gaps:** `AzureDataTransfer`, `PolicyInsightsApi`, `ResourceGraph` (3 projects), and `resourceValidator` use `...Record<unknown>` (`model.indexer` not checked by `arm-no-record`); `KubernetesConfiguration/extensions` uses `Record<string> \| null` (even with an authored `#suppress` that never fired). Recommend extending `arm-no-record` to inspect `model.indexer` and union variants of `ModelProperty`. |
| [Remaining 477 projects (262 overlap + 97 TypeSpec-only + 118 zero/zero)](evidence-details.md#top-project-differences)      |                         880 / 879 |                                   1,605 | TypeSpec flags `tags`, `userAssignedIdentities`, and `delegatedResources` `Record<T>` properties that Swagger explicitly exempts, plus older/unemitted API versions and shared `common/main.tsp` declarations (net `-725`).            |

**Raw-count reconciliation:** **`1,535 - 1,755 = (634 - 150) + (21 - 0) + (880 - 1,605) = +484 + 21 - 725 = -220`**. Across all 490 projects, sum of Swagger-higher excesses is **533**, sum of TypeSpec-higher excesses is **753**, and **265 / 490** projects have equal raw counts. Exact per-declaration defect correspondence across the remaining overlap projects is not fully allocated.

## 4. Function-level coverage

| Behavior                                                                   | Result                                   | analysis                                                                                                                                                                                             |
| -------------------------------------------------------------------------- | ---------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Direct `Record<T>` on model properties, operation parameters, return types | Covered (`arm-no-record`)                | Captured 1,747 suppressed occurrences across 363 projects ([source](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/arm-no-record.ts)). |
| Models using `extends Record<T>` or `is Record<T>`                         | Covered (`arm-no-record`)                | Checks `model.baseModel` and `model.sourceModel` (8 captured suppressed `is` findings).                                                                                                              |
| Models spreading `...Record<T>` (populates `model.indexer`)                | **Missing (confirmed gap)**              | `arm-no-record` does not inspect `model.indexer`; missed `InternalMetadataProperties`, `ComponentEventDetails`, `ResourceGraphCommon.ErrorDetails`, etc. Recommend follow-up fix in `arm-no-record.ts`. |
| Nullable / inline-union `Record<T> \| null` properties                    | **Missing (confirmed gap)**              | `prop.type` is an anonymous `Union`, so `checkNoRecord(prop.type, prop)` does not trigger (witness: `KubernetesConfiguration/extensions/models.tsp:160,167`). Recommend inspecting union variants in `arm-no-record.ts`. |
| `tags`, `delegatedResources`, `userAssignedIdentities` exemptions          | Intentional policy difference (stricter) | Swagger explicitly exempts these three property names in its JSONPath selector; TypeSpec flags all `Record<T>` properties uniformly.                                                                 |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `main` at `216ccf8e69` (core `c2b1bf6297`, Azure `0.74.0`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`). Evidence-only backfill run; no rule code changed.
- **Validation:** 490/490 projects assessed with zero compile failures and exact pre-suppression multiset reconciliation. Full project table and receipts: [evidence-details.md](evidence-details.md) and [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json).
