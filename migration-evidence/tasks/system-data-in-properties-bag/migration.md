# SystemDataInPropertiesBag migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/no-reserved-resource-property` (`systemData` check) is assessed against Swagger linter [`SystemDataInPropertiesBag`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/system-data-in-properties-bag.md). Original migration linter PR: [Azure/typespec-azure#5892](https://github.com/Azure/typespec-azure/pull/5892).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed with zero compilation failures or exclusions against pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99`. Reported diagnostics are individual `systemData` occurrences within the unprojected source comparison scope, with exhaustive pre-suppression capture across all 490 programs (`0` configured + `1` suppressed = `1`; `0` unmatched configured findings).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |              0 |               1 |

**Assessed coverage:** All **490 / 490** projects were evaluated (`489 / 490` equal at `0`; `0` Swagger-only projects; `1` TypeSpec-only project: `Microsoft.DataBoxEdge/DataBoxEdge`). Because the Swagger linter has `0` corpus hits, recall is established by the verified `DataBoxEdge` finding (`models.tsp:1448`), unit tests, `8` actual-package controls, and `37` portable controls ([controls.json](controls.json)).

**Analysis:** The TypeSpec linter catches a real `systemData` property inside `DataBoxEdge`'s resource property bag that the Swagger linter misses due to a confirmed bug in `azure-openapi-validator` (`utils.ts:302-305`), while intentionally scoping to immediate and inherited properties of recognized ARM resources. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Both columns use the section 2 source scope and exhaustive pre-suppression policy.

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [`DataBoxEdge` `models.tsp:1448` (`systemData` inside resource `properties` bag)](databoxedge-witness.json) | 0 | 1 | `azure-openapi-validator` `utils.ts:302-305` tests `if (result)` on an empty array `[]` (truthy in JS) and returns early after checking only the first child entry, missing `DataBoxEdge`'s `systemData` property. TypeSpec captures it as `1` suppressed diagnostic. **Coverage status:** confirmed Swagger linter false negative. **Proposed action:** retain TypeSpec linter check. |

**Raw-count reconciliation:** **`0 - 1 = -1`** (`489 / 490` projects equal at `0`; Swagger-higher excess `0`; TypeSpec-higher excess `1`; `0` unresolved residual; [databoxedge-witness.json](databoxedge-witness.json)).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Disallow case-insensitive `systemData` in immediate or inherited ARM resource `properties` bags | Covered | Verified by `DataBoxEdge/models.tsp:1448`, unit tests, `8` actual-package controls, and `37` portable controls ([controls.json](controls.json)). |
| Nested non-root objects/collections, `@encodedName` JSON aliases, and non-resource `properties` bags | Approved narrower scope | Intentionally scoped in PR `#5892` to immediate and inherited authored properties of recognized ARM resources (`getArmResource`). |

## NOTES

- **Inputs:** Merged candidate `Azure/typespec-azure` `216ccf8e69` (rule identical on `origin/main` `38067df8fc`; core `c2b1bf6297`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`).
- **Counting evidence:** [evidence-details.md](evidence-details.md), [controls.json](controls.json), [databoxedge-witness.json](databoxedge-witness.json), [`runs/wave1-20261216/manifest.json`](runs/wave1-20261216/manifest.json).
- **Validation:** 490/490 projects assessed with exhaustive pre-suppression reconciliation (`0` unmatched); rule enabled by default in `@azure-tools/typespec-azure-rulesets/resource-manager`.
