# XmsEnumValidation migration

## 1. Scope

The TypeSpec linters `@azure-tools/typespec-azure-core/no-enum` and `@azure-tools/typespec-azure-core/no-closed-literal-union` (alongside `@azure-tools/typespec-autorest` automatic `x-ms-enum` emission) are assessed against Swagger linter [`XmsEnumValidation`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/xms-enum-validation.md).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed with zero compilation failures or exclusions against pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99`. Reported diagnostics are individual occurrences within the unprojected source comparison scope, with exhaustive pre-suppression capture across all 490 programs (`0` configured + `551` suppressed = `551`: `536` from `no-enum` and `15` from `no-closed-literal-union`; `0` unmatched configured findings).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |              1 |             551 |

**Assessed coverage:** Although project overlap appears as `1 / 1` (`Microsoft.SecurityInsights/SecurityInsights`), **defect-level inspection proves `0 / 1 (0%)` recall by the mapped linters**: the single Swagger hit is a singleton numeric literal (`Availability.status?: 1` at `models.tsp:13346`, emitted as `{"type": "number", "enum": [1]}` without `x-ms-enum`), whereas the 5 TypeSpec diagnostics in `SecurityInsights` are unrelated `no-enum` warnings at `models.tsp:3656+`. Named `enum`s, named literal `union`s, and string literals are structurally covered by `@azure-tools/typespec-autorest` (`openapi.ts:1805-1895, 2635`), which automatically emits `x-ms-enum` (`0` Swagger failures across all 490 projects).

**Analysis:** `XmsEnumValidation` is primarily prevented structurally by `@azure-tools/typespec-autorest` rather than by `no-enum`/`no-closed-literal-union` (which enforce Azure's separate extensible-union guideline). Singleton numeric/boolean literals (`openapi.ts:2633, 2637`) and string templates (`openapi.ts:2622`) are emitted as JSON Schema `enum` without `x-ms-enum` because TCGC models them as SDK constants; this emitter behavior is accepted with no code change planned. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Both columns use the section 2 source scope and exhaustive pre-suppression policy.

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [`SecurityInsights` `Availability.status?: 1` (singleton numeric literal without `x-ms-enum`)](evidence-details.md#detailed-causal-notes-and-witnesses) | 1 | 0 | `@azure-tools/typespec-autorest` (`openapi.ts:2633`) emits numeric/boolean singleton literals as `"enum": [1]` without `x-ms-enum` (TCGC models them as SDK constants); neither `no-enum` nor `no-closed-literal-union` checks `x-ms-enum`. **Coverage status:** uncovered emitter constant boundary. **Proposed action:** accept emitter constant behavior; no code change planned. |
| [`105` projects with named `enum` (`536`) or closed literal `union` (`15`) declarations](evidence-details.md#top-project-differences) | 0 | 551 | `@azure-tools/typespec-autorest` automatically emits `x-ms-enum` for named `enum`s and literal `union`s (`0` Swagger findings), while `no-enum` (`536`) and `no-closed-literal-union` (`15`) enforce the stricter extensible-union design guideline (all `551` suppressed). **Coverage status:** stricter TypeSpec design guideline. **Proposed action:** retain existing rules. |

**Raw-count reconciliation:** **`1 - 551 = (1 - 0) + (0 - 551) = -550`** (`385 / 490` projects equal at `0`; Swagger-higher excess `0` net because `SecurityInsights` has `1` Swagger vs. `5` unrelated TypeSpec findings; `0` unresolved residual; [evidence-details.md](evidence-details.md)).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Emit `x-ms-enum` for named `enum`s, named literal `union`s, and string literals | Emitter-enforced (`typespec-autorest`) | `openapi.ts:1805-1848` (`getSchemaForEnum`), `1850-1895` (`getSchemaForUnionEnum`), and `2635` (`case "String"`) emit `x-ms-enum` automatically (`0` Swagger errors across 490 ARM projects). |
| Discourage closed `enum`s and closed literal `union`s in favor of extensible unions | Covered (`no-enum` + `no-closed-literal-union`) | Enforces Azure's extensible-union guideline (`536` + `15` suppressed findings across `105` projects); does not validate `x-ms-enum` presence. |
| Singleton numeric/boolean literals (`status?: 1`) and string templates | Accepted emitter boundary (not covered by linters) | `openapi.ts:2622, 2633, 2637` emit JSON Schema `enum` without `x-ms-enum` (witness: `SecurityInsights/models.tsp:13346`); accepted as intentional SDK constant behavior with no code change planned. |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `216ccf8e69` (identical on `origin/main` `c626402264`; core `c2b1bf6297`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`).
- **Counting evidence:** [evidence-details.md](evidence-details.md), [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json), [`runs/batch-20261215/manifest.json`](runs/batch-20261215/manifest.json).
- **Validation:** 490/490 projects assessed with exhaustive pre-suppression reconciliation (`0` unmatched).
