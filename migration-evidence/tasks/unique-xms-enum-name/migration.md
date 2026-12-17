# UniqueXmsEnumName migration

## 1. Scope

The TypeSpec diagnostic `@azure-tools/typespec-client-generator-core/duplicate-client-name` (alongside TypeSpec compiler `duplicate-symbol` validation) is assessed against Swagger linter [`UniqueXmsEnumName`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/unique-xms-enum-name.md).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed with zero compilation failures or exclusions against pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99`. Reported diagnostics are individual occurrences within the unprojected source comparison scope, with exhaustive pre-suppression capture across all 490 programs (`0` configured + `0` suppressed = `0`; `0` unmatched configured findings).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |              0 |               0 |

**Assessed coverage:** All **490 / 490** projects equal `0` on both sides (`0` Swagger-only; `0` TypeSpec-only). Because there are `0` positive corpus observations, recall and semantic boundaries are verified directly by source inspection (`packages/typespec-client-generator-core/src/validations/types.ts`) and 4 executed synthetic controls in section 4.

**Analysis:** The TypeSpec compiler prevents exact duplicate enum declarations within the same namespace, and TCGC `duplicate-client-name` catches exact case-sensitive `@clientName` collisions within a namespace (`Control 3`). However, four concrete semantic boundaries remain relative to Swagger's composed `.toLowerCase()` check—case-different enum names (`Status` vs. `status`), programs without `@clientName`/`@clientLocation`, cross-namespace collisions, and specs not importing TCGC (`26 / 490` projects during normal `main.tsp` builds)—and are accepted as documented boundaries with no code change planned (`0` real corpus occurrences across 490 ARM specs). See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Both columns use the section 2 source scope and exhaustive pre-suppression policy.

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [No count difference across all 490 projects](evidence-details.md) | 0 | 0 | Both sides emit `0` across all `490` frozen ARM projects; semantic boundaries are established by the 4 executed synthetic controls in section 4 rather than corpus overlap. **Coverage status:** partial (compiler + TCGC exact same-namespace collisions covered; case-insensitive / cross-namespace / non-`@clientName` boundaries uncovered). **Proposed action:** accept documented boundaries; no code change planned. |

**Raw-count reconciliation:** **`0 - 0 = 0`** (`490 / 490` projects equal at `0`; `0` unresolved residual; [evidence-details.md](evidence-details.md)).

## 4. Function-level coverage

Verified against `packages/typespec-client-generator-core/src/validations/types.ts` (`validateClientNames`) and 4 executed synthetic controls on `@azure-tools/typespec-client-generator-core` (`216ccf8e69`):

| Behavior | Result | analysis |
| --- | --- | --- |
| Exact duplicate enum declarations in the same namespace | Compiler-prevented (`duplicate-symbol`) | TypeSpec compiler rejects two declarations with the exact same name in the same namespace. |
| Exact case-sensitive duplicate enum client names via `@clientName` in the same namespace | Covered (`duplicate-client-name`) | Control `enum Status { a }` + `@clientName("Status") enum OtherStatus { b }` emits `duplicate-client-name` (`types.ts:272-304`). |
| Case-different same-namespace enum names (`enum Status` vs. `enum status`) with or without `@clientName` | Missing Swagger scope (accepted boundary) | Controls 1 & 2 (`enum Status { a } enum status { b }`, both without `@clientName` and with `@clientName` elsewhere) emit `0` diagnostics because `validateClientNames` skips empty `getDefinedLanguageScopes` (`types.ts:38-41, 180-192`) and uses case-sensitive `DuplicateTracker<string>` (`types.ts:272-304`), whereas Swagger normalizes `x-ms-enum.name.toLowerCase()`. |
| Cross-namespace `x-ms-enum.name` collisions & inline string-literal enum names | Missing Swagger scope (accepted boundary) | Control 4 (`namespace A { @clientName("Color") enum ColorA }` + `namespace B { @clientName("Color") enum ColorB }`) emits `0` diagnostics because `validateClientNamesPerNamespace` (`types.ts:212-270`) checks each namespace in isolation; TCGC `$onValidate` also does not run in normal `tsp compile main.tsp` builds for the `26 / 490` specs not importing TCGC. |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `216ccf8e69` (identical on `origin/main` `c626402264`; core `c2b1bf6297`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`).
- **Counting evidence:** [evidence-details.md](evidence-details.md), [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json), [`runs/batch-20261215/manifest.json`](runs/batch-20261215/manifest.json).
- **Validation:** 490/490 projects assessed with exhaustive pre-suppression reconciliation (`0` unmatched); 4 synthetic TCGC controls executed directly against built package.
