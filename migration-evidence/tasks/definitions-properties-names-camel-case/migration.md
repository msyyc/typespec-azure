# DefinitionsPropertiesNamesCamelCase migration

## 1. Scope

The **Property-scope (`ModelProperty`)** branch of `@azure-tools/typespec-azure-core/casing-style` (`The names of Property types must use camelCase`) is assessed against Swagger linter [DefinitionsPropertiesNamesCamelCase](https://github.com/Azure/azure-openapi-validator/blob/main/docs/definitions-properties-names-camel-case.md).

## 2. Coverage

The frozen ARM comparison assessed **490 / 490 projects** with **zero compilation failures or exclusions** against the pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99` with exhaustive pre-suppression capture (`0` unmatched configured findings).

| Count (Property scope) | Swagger linter | TypeSpec linter (`Property` only) |
| --- | ---: | ---: |
| Reported diagnostics | 614 | 3,192 |

Unfiltered `casing-style` emits **5,000** pre-suppression diagnostics (`0` configured + `5,000` suppressed): **3,192** on `ModelProperty` (assessed here across **169 projects**) and **1,808** on unrelated non-property targets (`Model`, `Operation`, `Interface`, `Enum`, `Namespace`, excluded from comparison).

**Assessed coverage:** **55 / 56 (98.2%)** Swagger project overlap (`1` Swagger-only project: `Microsoft.CognitiveServices/CognitiveServices`; `114` TypeSpec-only projects; `334 / 490` projects equal at `0`). Every Property-scope Swagger-higher excess (`+75` across exactly **3 projects**) is fully attributed below.

## 3. Why diagnostic counts differ

All rows use **Property-scope** counts (`614` Swagger vs. `3,192` TypeSpec).

| Difference (with evidence) | Swagger | TypeSpec (`Property`) | Net (`SW - TS`) | Analysis |
| --- | ---: | ---: | ---: | --- |
| [Leading-underscore properties in `DocumentDB`](evidence-details.md#property-scope-swagger-higher-projects) | 73 | 30 | +43 | **Semantic regex divergence:** `62 / 73` Swagger hits are leading-underscore properties (`_etag`, `_rid`, `_ts`, `_count`), which TypeSpec's `isCamelCaseNoAcronyms` (`/[^a-zA-Z0-9]?[a-z].../`) permits while Swagger's `camelCaseReg` rejects. Offset by `19` TS-only acronym hits (`62 - 19 = +43`). |
| [`@encodedName` JSON wire-name overrides (`CognitiveServices`, `Components`)](evidence-details.md#property-scope-swagger-higher-projects) | 56 | 24 | +32 | **Intentional TypeSpec-first policy:** `CognitiveServices` (`26` vs. `0`, `models.tsp:846-851` `snake_case`) and `ApplicationInsights/Components` (`30` vs. `24`, `models.tsp:317-357` `PascalCase`, 6 properties) use camelCase TypeSpec identifiers with `@encodedName("application/json", ...)`. `casing-style.test.ts:288` intentionally checks TypeSpec identifiers, not wire names (consistent with PR `#5663`/`#5361` & `#6442`). |
| [Stricter acronym rejection, `@`-prefixed names, and broader source scope (`153` TS-higher projects)](evidence-details.md#top-property-scope-typespec-higher-projects) | 485 | 3,138 | -2,653 | Driven by: (1) TypeSpec rejecting 2–3 letter uppercase acronyms Swagger allows (`ApiManagement`: `437` vs. `1`, e.g., `publicIPAddresses`, `privateIPAddresses`); (2) TypeSpec flagging `@`-prefixed properties Swagger's `/^[^@].+$/` selector skips (`PolicyInsightsApi`: `315` vs. `0`, e.g., `` `@odata.count` ``); and (3) unemitted/other-version source declarations. |

**Raw-count reconciliation:** **`614 - 3,192 = +43 + 32 - 2,653 = -2,578`** (`+75` Swagger-higher excess across `3` projects; `-2,653` TypeSpec-higher excess across `153` projects; `334 / 490` equal; `0` unresolved residual).

## 4. Function-level coverage

| Behavior | Result | Analysis |
| --- | --- | --- |
| Non-camelCase authored `ModelProperty` identifiers (PascalCase, `snake_case`, long acronyms) | Covered (`casing-style`) | Matches `55 / 56` violating ARM projects; stricter than Swagger on 2–3 letter acronyms (`IP`, `ID`, `URL`). |
| `@encodedName("application/json", ...)` wire-name casing | Intentional TypeSpec-first policy | `casing-style` checks authored identifiers, not JSON wire names (`casing-style.test.ts:288`; accounts for `CognitiveServices` `+26` and `Components` `+6`). |
| Leading-underscore (`_foo`) and bare `_` property names | **Known regex divergence** | `isCamelCaseNoAcronyms` permits one leading non-alphanumeric character (`^[^a-zA-Z0-9]?`) and `casing-style.ts:80` exempts `_`; Swagger `camelCaseReg` rejects both (accounts for `62` hits in `DocumentDB`). |
| `@`-prefixed (`@odata.*`) and 1-character property names | Stricter in TypeSpec | Swagger's JSONPath `/^[^@].+$/` skips `@`-prefixed and 1-char names; TypeSpec checks `@`-prefixed names (`315` hits in `PolicyInsightsApi`). |
| Data Plane specs (`DefinitionsPropertiesNamesCamelCase` applies to ARM + Data Plane) | ARM-only assessed here | Corpus assessment covers ARM (`490/490`); `casing-style` lives in `@azure-tools/typespec-azure-core` and applies to Data Plane specs as well (not corpus-measured here). |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `216ccf8e69` (rule identical on `origin/main` `38067df8fc`; core `c2b1bf6297`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`).
- **Ruleset status:** Enabled in `@azure-tools/typespec-azure-rulesets/resource-manager` and `@azure-tools/typespec-azure-core/all`.
- **Receipts:** [evidence-details.md](evidence-details.md), [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json), [`runs/batch-20261215/manifest.json`](runs/batch-20261215/manifest.json).
