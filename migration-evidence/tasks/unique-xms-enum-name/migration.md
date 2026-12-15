# UniqueXmsEnumName migration

## 1. Scope

The TypeSpec library diagnostic `@azure-tools/typespec-client-generator-core/duplicate-client-name` (a `$lib.diagnostics` error in TCGC, not a `$linter.rules` rule) is assessed against Swagger linter [UniqueXmsEnumName](https://github.com/Azure/azure-openapi-validator/blob/main/docs/unique-xms-enum-name.md).

## 2. Coverage

The frozen ARM comparison assessed **490 / 490 projects** with **zero compilation failures or exclusions**, reusing the pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99`.

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |              0 |               0 |

TypeSpec comprises **0 configured + 0 captured suppressed** diagnostics (`duplicate-client-name` has `severity: "error"` and cannot be suppressed via `#suppress`). For the 464 projects whose `main.tsp` imports `@azure-tools/typespec-client-generator-core`, validation ran directly during `compile()`; for the 26 projects whose `main.tsp` does not import TCGC, the harness invoked TCGC's non-mutating `$onValidate(program)` (`validate.js`) on the compiled program.

**Assessed coverage:** All 490/490 projects were evaluated with **0 Swagger and 0 TypeSpec diagnostics (`490/490` equal at 0)**. Because zero corpus violations exist on either side, production recall cannot be established from corpus overlap alone; semantic coverage is evaluated from source inspection and injected-package positive/compliant controls.

**Analysis:** Within a single TypeSpec namespace, the TypeSpec compiler structurally prevents duplicate enum/union declaration names, and TCGC's `duplicate-client-name` catches duplicate `@clientName` collisions. However, two distinct enums with the same name in **different sub-namespaces** (or without TCGC imported during ARM Swagger-only validation) remain a nuance to keep in mind. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

| Difference (with evidence)                                                                                           | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis                                                                                                                                                     |
| -------------------------------------------------------------------------------------------------------------------- | ------------------: | --------------------------------------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [No corpus count differences across 490/490 projects](evidence-details.md#quantitative-summary-suppression-inclusive) |                   0 |                                       0 | Both Swagger `UniqueXmsEnumName` and TypeSpec `duplicate-client-name` report `0` findings across all 490 frozen ARM projects. No corpus count gap to reconcile. |

**Raw-count reconciliation:** **`0 - 0 = 0`** (`490 / 490` projects equal at `0`).

## 4. Function-level coverage

| Behavior                                                                      | Result                                   | analysis                                                                                                                                                                                             |
| ----------------------------------------------------------------------------- | ---------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Duplicate enum/union declaration name in the same TypeSpec namespace          | Compiler-prevented (`duplicate-symbol`)  | TypeSpec compiler rejects duplicate declarations in the same namespace before emission.                                                                                                              |
| Duplicate `@clientName` collisions within a TCGC language scope               | Covered (`duplicate-client-name`, error) | Verified by injected-package worker control (`native-coverage-worker.test.ts`); emits error when two declarations collide under `@clientName` ([source](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-client-generator-core/src/validations/types.ts)). |
| Projects that do not import `@azure-tools/typespec-client-generator-core`     | Conditional / scope limit                | In normal `tsp compile main.tsp`, TCGC `$onValidate` only runs if the spec (or `client.tsp`) imports TCGC. During this evaluation, all 26 non-TCGC projects were explicitly probed via TCGC `validate.js` and produced `0` errors. |
| Same enum name in two distinct namespaces emitting colliding `x-ms-enum.name` | Partial / policy boundary                | Swagger `UniqueXmsEnumName` checks case-insensitive `x-ms-enum.name` collisions across the composed `$.definitions` with differing member lists; TCGC validates within client/namespace scopes rather than OpenAPI v2 `x-ms-enum.name`. |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `main` at `216ccf8e69` (core `c2b1bf6297`, Azure `0.74.0`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`). Evidence-only backfill run.
- **Target kind & provenance:** `@azure-tools/typespec-client-generator-core/duplicate-client-name` is a `$lib.diagnostics` error (`severity: "error"`), not a `$linter.rules` rule. Evaluated via `compile` on 464 projects and `explicit-onValidate` (`validate.js`) on 26 projects. Separate `client.tsp` entrypoints were not compiled separately in this `main.tsp` ARM corpus pass.
- **Validation:** 490/490 projects assessed; injected-package positive (`compile`) and non-TCGC (`explicit-onValidate`) controls passed in `native-coverage-worker.test.ts`. Full evidence: [evidence-details.md](evidence-details.md) and [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json).
