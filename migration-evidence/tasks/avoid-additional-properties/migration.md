# AvoidAdditionalProperties migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/arm-no-record` is assessed against Swagger linter [`AvoidAdditionalProperties`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/avoid-additional-properties.md).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed with zero compilation failures or exclusions against pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99`. Reported diagnostics are individual occurrences within the unprojected source comparison scope, with exhaustive pre-suppression capture across all 490 programs (`0` configured + `1,755` suppressed = `1,755`; `0` unmatched configured findings).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |          1,535 |           1,755 |

**Assessed coverage:** **266 / 275 (96.7%)** Swagger project overlap (`9` Swagger-only projects; `13` TypeSpec-only projects; `202 / 490` equal at `0`). Source inspection confirms **all 9 Swagger-only projects** (`21` raw findings) and part of the `+102` file-independent Swagger excess in `DataFactory` (`+61`) and `MachineLearningServices` (`+41`) are caused by genuine dictionary-shape blind spots in `arm-no-record.ts`.

**Analysis:** `arm-no-record.ts:33` currently checks only `type.kind === "Model" && type.name === "Record"` on `baseModel`/`sourceModel`/`modelProperty`/`unionVariant`, missing `...Record<T>` spreads (`model.indexer`), inline `Record<T> | null` unions, and `Record<T>[]` arrays while falsely flagging ordinary user models named `Custom.Record`. These defects are tracked in [Azure/typespec-azure#6441](https://github.com/Azure/typespec-azure/issues/6441); this report should be refreshed after `#6441` is resolved. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Both columns use the section 2 source scope and exhaustive pre-suppression policy.

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [Dictionary shapes missed by `arm-no-record`: `...Record<T>`, `Record<T> \| null`, `Record<T>[]` (`9` Swagger-only projects + `DataFactory`/`MachineLearningServices` excess)](evidence-details.md#detailed-causal-notes-and-witnesses) | 123 | 0 | `arm-no-record.ts` misses `...Record<T>` (`model.indexer`, e.g., `AzureDataTransfer/models.tsp:868`, `PolicyInsightsApi/models.tsp:634`), inline `Record<string> \| null` (`KubernetesConfiguration/extensions/models.tsp:160, 167`, where an authored `#suppress` never fired), and `Record<T>[]` arrays (`21` findings across `9` Swagger-only projects + `DataFactory` `+61` / `MachineLearningServices` `+41` file-independent excess). **Coverage status:** missing TypeSpec check. **Proposed action:** tracked in [Azure/typespec-azure#6441](https://github.com/Azure/typespec-azure/issues/6441). |
| [Multi-file Swagger duplication vs. broader TypeSpec source scope & `Custom.Record` FP (`13` TypeSpec-only + overlapping projects)](evidence-details.md#top-project-differences) | 1,412 | 1,755 | Net `-343`: unemitted/other-version source declarations, `tags`/`delegatedResources`/`userAssignedIdentities` properties outside library `Foundations.ArmTagsProperty`, and name-based `Custom.Record` false positives (also fixed in [Azure/typespec-azure#6441](https://github.com/Azure/typespec-azure/issues/6441)). **Coverage status:** mixed (source scope + `Custom.Record` FP). **Proposed action:** refresh after `#6441` is resolved. |

**Raw-count reconciliation:** **`1,535 - 1,755 = (123 - 0) + (1,412 - 1,755) = +123 - 343 = -220`** (`0` unexplained arithmetic residual; exact per-project split within `DataFactory`/`MachineLearningServices` will be re-measured after `#6441` is resolved; [evidence-details.md](evidence-details.md)).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Direct `Record<T>` properties, `extends Record<T>`, `is Record<T>`, named union variants, and return types | Covered (`arm-no-record`) | Matches `266 / 275` violating ARM projects (`arm-no-record.ts:24-47`); preserves `Foundations.ArmTagsProperty` exemption. |
| Models spreading `...Record<T>`, inline `Record<T> \| null` unions, and `Record<T>[]` arrays | Missing — open issue ([Azure/typespec-azure#6441](https://github.com/Azure/typespec-azure/issues/6441)) | Confirmed across `9` Swagger-only projects (`AzureDataTransfer`, `PolicyInsightsApi`, `KubernetesConfiguration/extensions`, etc.). |
| Ordinary user models named `Record` without a string indexer (`Custom.Record`) | False positive — open issue ([Azure/typespec-azure#6441](https://github.com/Azure/typespec-azure/issues/6441)) | `arm-no-record.ts:33` checks `type.name === "Record"` instead of `program.checker.isStdType(type, "Record")`. |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `216ccf8e69` (identical on `origin/main` `c626402264`; core `c2b1bf6297`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`).
- **Counting evidence:** [evidence-details.md](evidence-details.md), [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json), [`runs/batch-20261215/manifest.json`](runs/batch-20261215/manifest.json).
- **Validation:** 490/490 projects assessed with exhaustive pre-suppression reconciliation (`0` unmatched); rule enabled by default in `@azure-tools/typespec-azure-rulesets/resource-manager`.
- **Follow-ups:** [Azure/typespec-azure#6441](https://github.com/Azure/typespec-azure/issues/6441); refresh this report after the linked issue is resolved.
