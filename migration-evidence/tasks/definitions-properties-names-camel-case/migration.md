# DefinitionsPropertiesNamesCamelCase migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-core/casing-style` (specifically its `modelProperty` `camelCase` check) is assessed against Swagger linter [DefinitionsPropertiesNamesCamelCase](https://github.com/Azure/azure-openapi-validator/blob/main/docs/definitions-properties-names-camel-case.md).

## 2. Coverage

The frozen ARM comparison assessed **490 / 490 projects** with **zero compilation failures or exclusions**, reusing the pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99`.

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |            614 |           3,192 |

These are individual diagnostic occurrences scoped to the **Property (`modelProperty`) casing family** of `casing-style` (`130` configured + `3,062` captured suppressed = `3,192`). Unfiltered `casing-style` reported **5,000** diagnostics (`206` configured + `4,794` suppressed); **1,808** non-property diagnostics (`1,369` Model, `249` Operation, `133` Interface, `57` Namespace) are excluded from the table because they are outside `DefinitionsPropertiesNamesCamelCase`'s property-name policy and are retained in [evidence-details.md](evidence-details.md).

**Assessed coverage:** All 490/490 projects were evaluated. Under the Property-only scope, **55 / 56 (98.2%)** Swagger-affected projects have corresponding TypeSpec Property casing diagnostics (**56 / 56** unfiltered). **1** project (`Microsoft.CognitiveServices/CognitiveServices`, `26` Swagger diagnostics) is Swagger-only in the Property family, and **114** projects are TypeSpec-only (`169` total Property-family projects).

**Analysis:** Investigating the single Property-family Swagger-only project (`CognitiveServices`) reveals a **genuine semantic gap**: `casing-style` checks only the TypeSpec identifier (`property.name`), so snake_case JSON wire names introduced via `@encodedName("application/json", "policy_target")` on camelCase TypeSpec properties (`policyTarget`) bypass `casing-style` completely. Conversely, TypeSpec flags far more properties (`3,192` vs `614`) because `isCamelCaseNoAcronyms` rejects uppercase acronyms (e.g., `URI`, `ID`, `SKU`) that Swagger's regex (`[A-Z]{1,3}`) permits, and also checks operation parameters and unemitted versions. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Both columns use the suppression-inclusive **Property-family** scope from section 2 (`1,808` non-property `casing-style` diagnostics excluded).

| Difference (with evidence)                                                                                                  | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis                                                                                                                                                                                                                              |
| --------------------------------------------------------------------------------------------------------------------------- | ------------------: | --------------------------------------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [`CognitiveServices`: `@encodedName("application/json", ...)` snake_case wire names](evidence-details.md#detailed-causal-notes-and-witnesses) |                  26 |                                       0 | **Genuine TypeSpec gap:** `models.tsp:846-851` defines camelCase TypeSpec properties (`policyTarget`, `policyTargetKind`) with `@encodedName("application/json", "policy_target")`. `casing-style` ignores `@encodedName` wire names. Recommend evaluating an opt-in or wire-name check for `@encodedName("application/json", ...)`. |
| [`ApplicationInsights/Components`: PascalCase properties across multi-version/shared schemas](evidence-details.md#detailed-causal-notes-and-witnesses) |                  30 |                                      24 | Swagger reports 30 occurrences (`ApplicationId`, `AppId`, `Application_Type`, etc.) vs 24 Property-family TypeSpec diagnostics (`+6`), driven by emitted schema flattening/duplication across definitions.                             |
| [All other 488 projects (stricter acronym rule, parameters, and unemitted versions)](evidence-details.md#top-project-differences) |                 558 |                                   3,168 | TypeSpec's `isCamelCaseNoAcronyms` rejects 2–3-letter uppercase acronyms (`ID`, `URI`, `URL`, `CPU`, etc.) that Swagger's `/[A-Z]{1,3}/` regex accepts, and also checks operation-parameter properties and non-latest versions (net `-2,610`). |

**Raw-count reconciliation (Property-only scope):** **`614 - 3,192 = (26 - 0) + (30 - 24) + (558 - 3,168) = +26 + 6 - 2,610 = -2,578`**. Across all 490 projects in the Property-only scope, Swagger-higher excess is **75**, TypeSpec-higher excess is **2,653**, and **334 / 490** projects have equal counts. Complete per-property allocation of the `-2,610` TypeSpec excess remains unassessed beyond the witnessed acronym/parameter/version causes.

## 4. Function-level coverage

| Behavior                                                                         | Result                                              | analysis                                                                                                                                                                                             |
| -------------------------------------------------------------------------------- | --------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Non-camelCase authored TypeSpec model property names (`PascalCase`, `snake_case`) | Covered (`casing-style` `modelProperty`)            | 55/56 Swagger projects overlapped; 3,192 Property diagnostics captured (130 configured + 3,062 suppressed) ([source](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-core/src/rules/casing-style.ts)). |
| Non-camelCase JSON wire names set via `@encodedName("application/json", ...)`    | **Missing (confirmed gap)**                         | Witnessed in `CognitiveServices/models.tsp:846-851` (`policy_target`, `policy_target_kind`, 26 Swagger hits vs 0 Property TypeSpec hits). `casing-style` checks only `property.name`.               |
| Consecutive 2–3 uppercase letters / acronyms (`validCamelCAS`, `myURL`)          | Intentional policy difference (stricter)            | TypeSpec uses `isCamelCaseNoAcronyms`; Swagger's `camelCase` regex allows `[A-Z]{1,3}` and `-`/`$`.                                                                                                |
| Properties starting with `@` (e.g., `@odata.nextLink`)                           | Excluded in Swagger / not an identifier in TypeSpec | Swagger explicitly skips `@`-prefixed names; TypeSpec identifiers cannot start with `@` without `@encodedName`.                                                                               |
| Non-property naming (`Model`, `Operation`, `Interface`, `Namespace`)             | Outside Swagger scope (excluded: `1,808`) | Retained in unfiltered evidence; excluded from section 2/3 counts.                                                                                                                                 |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `main` at `216ccf8e69` (core `c2b1bf6297`, Azure `0.74.0`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`). Evidence-only backfill run.
- **Mixed-rule accounting:** Unfiltered `casing-style` = `5,000` (`206` configured + `4,794` suppressed). Excluded non-property families = `1,808` (`76` configured + `1,732` suppressed). Scoped Property-only total = `3,192` (`130` configured + `3,062` suppressed).
- **Validation:** 490/490 projects assessed with exact pre-suppression multiset reconciliation. Full evidence: [evidence-details.md](evidence-details.md) and [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json).
