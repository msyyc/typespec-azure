# DefinitionsPropertiesNamesCamelCase migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-core/casing-style` (`ModelProperty` camelCase check) is assessed against Swagger linter [`DefinitionsPropertiesNamesCamelCase`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/definitions-properties-names-camel-case.md).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed with zero compilation failures or exclusions against pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99`. Reported diagnostics are individual `ModelProperty` occurrences within the Swagger rule's property-casing policy, including exhaustive pre-suppression capture across all 490 programs (`0` configured + `3,192` suppressed = `3,192`; `0` unmatched configured findings). `1,808` non-property `casing-style` diagnostics (`Model`, `Operation`, `Interface`, `Enum`, `Namespace`) from the `5,000` unfiltered total are excluded as outside this Swagger rule's property-only scope and retained in [evidence-details.md](evidence-details.md).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |            614 |           3,192 |

**Assessed coverage:** **55 / 56 (98.2%)** Swagger project overlap (`1` Swagger-only project: `Microsoft.CognitiveServices/CognitiveServices`; `114` TypeSpec-only projects; `334 / 490` equal at `0`). Every Property-scope Swagger-higher project (`+75` across `3` projects) is attributed to verified source witnesses below; equivalent-defect percentage remains unassessed because the TypeSpec linter applies stricter acronym and `@`-prefix checks across `153` TypeSpec-higher projects.

**Analysis:** The TypeSpec linter catches non-camelCase authored property identifiers across `55 / 56` violating ARM projects while diverging on three documented boundaries: leading-underscore properties (`_etag`, `_rid`, `_ts`, `_count` in `DocumentDB`), `@encodedName("application/json", ...)` wire-name overrides (`CognitiveServices`, `Components`), and stricter acronym/`@`-prefix checks (`ApiManagement`, `PolicyInsightsApi`). See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Both columns use the section 2 Property-only scope and exhaustive pre-suppression policy (`1,808` non-property diagnostics excluded). No grouping is applied; raw counts are shown directly.

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [Leading-underscore properties in `DocumentDB`](evidence-details.md#property-scope-swagger-higher-projects) | 73 | 30 | `62 / 73` Swagger linter hits are leading-underscore properties (`_etag`, `_rid`, `_ts`, `_count`), permitted by `isCamelCaseNoAcronyms` (`^[^a-zA-Z0-9]?`) but rejected by Swagger `camelCaseReg`; offset by `19` TypeSpec-only acronym hits (`62 - 19 = +43`). **Coverage status:** known regex divergence. **Proposed action:** retain or tighten leading-`_` only with reviewer approval. |
| [`@encodedName` JSON wire-name overrides (`CognitiveServices`, `Components`)](evidence-details.md#property-scope-swagger-higher-projects) | 56 | 24 | `CognitiveServices` (`26` vs. `0`, `models.tsp:846-851` `snake_case`) and `ApplicationInsights/Components` (`30` vs. `24`, `models.tsp:317-357` `PascalCase`, `6` properties) use camelCase TypeSpec identifiers with `@encodedName("application/json", ...)`. **Coverage status:** intentional TypeSpec-first identifier policy (`casing-style.test.ts:288`). **Proposed action:** no code change recommended. |
| [Stricter acronym rejection, `@`-prefixed names, and source scope (`153` TypeSpec-higher projects)](evidence-details.md#top-property-scope-typespec-higher-projects) | 485 | 3,138 | Driven by stricter acronym rules (`ApiManagement`: `437` vs. `1`, e.g., `publicIPAddresses`), `@`-prefixed names skipped by Swagger's `/^[^@].+$/` selector (`PolicyInsightsApi`: `315` vs. `0`, e.g., `` `@odata.count` ``), and unemitted/other-version source declarations. **Coverage status:** stricter TypeSpec linter policy / source scope. **Proposed action:** retain current TypeSpec linter checks. |

**Raw-count reconciliation:** **`614 - 3,192 = (73 - 30) + (56 - 24) + (485 - 3,138) = +43 + 32 - 2,653 = -2,578`** (Swagger-higher excess `+75` across `3` projects; TypeSpec-higher excess `2,653` across `153` projects; `334 / 490` equal; `0` unresolved residual; [evidence-details.md](evidence-details.md)).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Non-camelCase authored `ModelProperty` identifiers (PascalCase, `snake_case`, long acronyms) | Covered | Matches `55 / 56` violating ARM projects (`casing-style.ts:66-103`); stricter than Swagger linter on 2–3 letter uppercase acronyms (`IP`, `ID`, `URL`). |
| `@encodedName("application/json", ...)` wire-name casing | Reviewed policy difference | Intentionally validates authored identifiers rather than JSON wire names (`casing-style.test.ts:288`, aligned with PR `#5663`/`#5361` and [Azure/typespec-azure#6442](https://github.com/Azure/typespec-azure/issues/6442)). |
| Leading-underscore (`_foo`) and bare `_` property names | Missing Swagger scope | `isCamelCaseNoAcronyms` permits one leading non-alphanumeric character and `casing-style.ts:80` exempts `_`, whereas Swagger linter flags both (`62` hits in `DocumentDB`). |
| `@`-prefixed (`@odata.*`) and 1-character property names | Stricter in TypeSpec linter | Swagger JSONPath `/^[^@].+$/` skips `@`-prefixed and 1-character names; TypeSpec linter flags `@`-prefixed properties (`315` hits in `PolicyInsightsApi`). |
| Data Plane specs (`DefinitionsPropertiesNamesCamelCase` applies to ARM + Data Plane) | Unassessed in ARM corpus | `@azure-tools/typespec-azure-core/casing-style` applies to Data Plane specs as well, but corpus verification here covers ARM (`490 / 490`) only. |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `216ccf8e69` (rule identical on `origin/main` `38067df8fc`; core `c2b1bf6297`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`).
- **Counting evidence:** Property-scope accounting (`3,192`) and excluded non-property ledger (`1,808`) in [evidence-details.md](evidence-details.md); raw unfiltered receipt in [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json) and [`runs/batch-20261215/manifest.json`](runs/batch-20261215/manifest.json).
- **Validation:** 490/490 projects assessed with exhaustive pre-suppression reconciliation (`0` unmatched); rule enabled in `@azure-tools/typespec-azure-rulesets/resource-manager` and `@azure-tools/typespec-azure-core/all`.
