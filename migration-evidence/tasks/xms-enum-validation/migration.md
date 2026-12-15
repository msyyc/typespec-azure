# XmsEnumValidation migration

## 1. Scope

The TypeSpec linters `@azure-tools/typespec-azure-core/no-enum` and `@azure-tools/typespec-azure-core/no-closed-literal-union` are assessed against Swagger linter [XmsEnumValidation](https://github.com/Azure/azure-openapi-validator/blob/main/docs/xms-enum-validation.md).

## 2. Coverage

The frozen ARM comparison assessed **490 / 490 projects** with **zero compilation failures or exclusions**, reusing the pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99`.

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |              1 |             551 |

TypeSpec comprises **0 configured + 551 captured suppressed** diagnostics across **105 projects**: **536** from `@azure-tools/typespec-azure-core/no-enum` and **15** from `@azure-tools/typespec-azure-core/no-closed-literal-union`, with exact pre-suppression multiset reconciliation (`0` unmatched).

**Assessed coverage:** All 490/490 projects were evaluated. Although project overlap is **1 / 1 (100%)** (`Microsoft.SecurityInsights/SecurityInsights`), **check-level investigation proves the single Swagger finding is NOT covered by either mapped TypeSpec linter**: the Swagger error is on a **singleton numeric literal** (`Availability.status?: 1` at `models.tsp:13346`, emitted by AutoRest as `{"type": "number", "enum": [1]}` without `x-ms-enum`), whereas the 5 TypeSpec findings in `SecurityInsights` are unrelated `no-enum` declarations at `models.tsp:3656+`.

**Analysis:** Named `enum` and `union` declarations in TypeSpec are automatically emitted by AutoRest with `x-ms-enum` (so Swagger `XmsEnumValidation` never fires on them), while `no-enum` and `no-closed-literal-union` enforce Azure's separate **extensible-enum** design guideline (`551` suppressed findings across `105` projects). The only way a TypeSpec ARM spec triggers Swagger `XmsEnumValidation` is an anonymous/singleton numeric or boolean literal (like `status?: 1`), which AutoRest emits as a singleton JSON Schema `enum` without `x-ms-enum` and neither mapped lint checks. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

| Difference (with evidence)                                                                                                      | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis                                                                                                                                                                                                                               |
| ------------------------------------------------------------------------------------------------------------------------------- | ------------------: | --------------------------------------: | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [`SecurityInsights` `Availability.status?: 1` (singleton numeric literal emitted without `x-ms-enum`)](evidence-details.md#detailed-causal-notes-and-witnesses) |                   1 |                                       0 | **Genuine check-level difference:** AutoRest emits numeric/boolean literal properties (`status?: 1`) as singleton `"enum": [1]` without `x-ms-enum` (TCGC models them as SDK constants). Neither `no-enum` nor `no-closed-literal-union` flags singleton literals. Recommend clarifying with Azure API review whether singleton numeric literals are intentional constants (exempt from `XmsEnumValidation`) or should warn. |
| [105 projects with named `enum` (`536`) or closed literal `union` (`15`) declarations](evidence-details.md#top-project-differences) |                   0 |                                     551 | AutoRest automatically emits `x-ms-enum` for named TypeSpec `enum`s and literal `union`s (so Swagger `XmsEnumValidation` passes with `0`), whereas TypeSpec's `no-enum` (536) and `no-closed-literal-union` (15) enforce the stricter extensible-union policy (all 551 suppressed). |

**Raw-count reconciliation:** **`1 - 551 = (1 - 0) + (0 - 551) = -550`**. Note that `SecurityInsights` has `1` Swagger and `5` unrelated TypeSpec findings (net `-4`), so project-level Swagger-higher excess is `0`, TypeSpec-higher excess is `550`, and `385 / 490` projects are equal at `0`. **Zero unexplained residual.**

## 4. Function-level coverage

| Behavior                                                                          | Result                                               | analysis                                                                                                                                                                                             |
| --------------------------------------------------------------------------------- | ---------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Named TypeSpec `enum` and named literal `union` `x-ms-enum` metadata              | Emitter-enforced by AutoRest                         | `@azure-tools/typespec-autorest` automatically emits `x-ms-enum` for named `enum`s and literal `union`s; Swagger `XmsEnumValidation` reports `0` on them across all 490 projects.                    |
| Discouraging closed `enum` / closed literal `union` in favor of extensible unions | Covered (`no-enum` + `no-closed-literal-union`)      | Enforces Azure's extensible-union guideline (`536` + `15` suppressed findings across 105 projects); stricter than Swagger's `x-ms-enum` presence check.                                              |
| Singleton numeric/boolean literal property (`status?: 1`)                         | **Not covered by mapped linters (emitter behavior)** | Witness: `SecurityInsights/models.tsp:13346` (`Availability.status?: 1`). AutoRest emits `enum: [1]` without `x-ms-enum`; TCGC treats literals as SDK constants. Policy decision needed only if Swagger parity on numeric literals is required. |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `main` at `216ccf8e69` (core `c2b1bf6297`, Azure `0.74.0`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`). Evidence-only backfill run.
- **Validation:** 490/490 projects assessed with zero compile failures and exact pre-suppression multiset reconciliation. Full evidence: [evidence-details.md](evidence-details.md) and [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json).
