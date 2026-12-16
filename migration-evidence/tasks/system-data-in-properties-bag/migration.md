# SystemDataInPropertiesBag migration

## 1. Scope

- **TypeSpec linter:** `@azure-tools/typespec-azure-resource-manager/no-reserved-resource-property` (`systemData` reserved-property check)
- **Original Swagger linter:** [`SystemDataInPropertiesBag`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/system-data-in-properties-bag.md)
- **Original migration PR:** [Azure/typespec-azure#5892](https://github.com/Azure/typespec-azure/pull/5892) (merged to canonical `main`)

## 2. Coverage

Refreshed on merged canonical `main` (`216ccf8e69`, identical on `origin/main` `38067df8fc`) across **490 / 490 frozen ARM projects** (`0` failures/exclusions) against pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99` with exhaustive pre-suppression capture (`0` configured + `1` suppressed = **`1`**; `0` unmatched configured findings).

| Count | Swagger linter | TypeSpec linter (`systemData`) |
| --- | ---: | ---: |
| Reported diagnostics | 0 | 1 |

**Assessed coverage:** All **490 / 490** projects assessed (`489 / 490` equal at `0`, `0` Swagger-only, `1` TypeSpec-only: `Microsoft.DataBoxEdge/DataBoxEdge`). TypeSpec catches a real `systemData` property inside a resource property bag (`DataBoxEdge/models.tsp:1448`, captured via pre-suppression) that Swagger misses due to a bug in `azure-openapi-validator` (`utils.ts:302-305`).

## 3. Why diagnostic counts differ

| Difference (with evidence) | Swagger | TypeSpec | Analysis |
| --- | ---: | ---: | --- |
| [`DataBoxEdge` `models.tsp:1448` (`systemData` inside resource `properties` bag)](databoxedge-witness.json) | 0 | 1 | **Confirmed Swagger false negative:** `azure-openapi-validator` `utils.ts:302-305` tests `if (result)` on an empty array `[]` (truthy in JS) and returns early after checking only the first child entry, missing `DataBoxEdge`'s `systemData` property. TypeSpec flags it cleanly (`0` configured + `1` suppressed). |

**Raw-count reconciliation:** **`0 - 1 = -1`** (`489 / 490` equal at `0`, `0` unresolved residual).

## 4. Function-level coverage

| Behavior | Result | Analysis |
| --- | --- | --- |
| Disallow case-insensitive `systemData` in immediate or inherited ARM resource `properties` bags | Covered (`no-reserved-resource-property`) | Verified by `DataBoxEdge/models.tsp:1448`, unit tests, `8` actual-package controls, and `37` portable controls ([controls.json](controls.json)). |
| Nested non-root objects/collections, `@encodedName` JSON aliases, and non-resource `properties` bags | **Intentionally out of scope (approved in PR `#5892`)** | Rule intentionally scopes to immediate + inherited authored properties of recognized ARM resources (`getArmResource`). |

## NOTES

- **Inputs:** Merged candidate `Azure/typespec-azure` `216ccf8e69` (rule identical on `origin/main` `38067df8fc`; core `c2b1bf6297`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`).
- **Ruleset status:** Enabled in `@azure-tools/typespec-azure-rulesets/resource-manager` (hence `DataBoxEdge`'s `1` finding is captured as suppressed).
- **Receipts:** [evidence-details.md](evidence-details.md), [controls.json](controls.json), [databoxedge-witness.json](databoxedge-witness.json), [`runs/wave1-20261216/manifest.json`](runs/wave1-20261216/manifest.json).
