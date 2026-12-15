# APIVersionPattern migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/arm-resource-invalid-version-format` is assessed against Swagger linter [APIVersionPattern](https://github.com/Azure/azure-openapi-validator/blob/main/docs/api-version-pattern.md).

## 2. Coverage

The frozen ARM comparison assessed **490 / 490 projects** with **zero compilation failures or exclusions**, reusing the pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99`.

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |              3 |               0 |

TypeSpec comprises **0 configured + 0 captured suppressed** diagnostics across all 490 projects, with exact pre-suppression multiset reconciliation.

**Assessed coverage:** All 490/490 projects were evaluated. The 3 Swagger diagnostics (`Compute`, `ComputeDisk`, `ComputeGallery`) are **100% external `$ref` false positives** triggered by the legacy shared Swagger file `../../common-types/v1/common.json` (`"version": "1.0"` at line 6, columns 15–20), not by the TypeSpec-emitted service specs (`2026-04-01`, `2026-03-02`, and `2026-03-03`, all valid `YYYY-MM-DD`). Zero genuine ARM version-format violations exist in the frozen corpus.

**Analysis:** No genuine corpus violations were missed by TypeSpec. However, source comparison identifies a real regex-strictness difference: Swagger restricts `info.version` to `^(20\d{2})-(0[1-9]|1[0-2])-((0[1-9])|[12][0-9]|3[01])(-(preview))?$`, while TypeSpec permits any 4-digit year, any 2-digit month/day, and arbitrary suffixes such as `-alpha.1` (`/^[\d]{4}-[\d]{2}-[\d]{2}(-[\w]+(\.\d+)?)?$/`). See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

| Difference (with evidence)                                                                                                  | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis                                                                                                                                                                                                           |
| --------------------------------------------------------------------------------------------------------------------------- | ------------------: | --------------------------------------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [Compute RP external `$ref` to legacy `common-types/v1/common.json` (`"version": "1.0"`)](evidence-details.md#detailed-causal-notes-and-witnesses) |                   3 |                                       0 | All 3 Swagger findings (`Compute`, `ComputeDisk`, `ComputeGallery`) report `info.version` at line 6 col 15–20 (5 characters = `"1.0"` in referenced `../../common-types/v1/common.json`), whereas the emitted TypeSpec Swagger files all have valid `2026-04-01`, `2026-03-02`, and `2026-03-03` versions. Confirmed Swagger cross-file reference artifact; no TypeSpec rule defect. |

**Raw-count reconciliation:** **`3 - 0 = +3`** (Swagger-higher excess `3`, TypeSpec-higher excess `0`, `487 / 490` projects equal at `0`). Zero unexplained residual.

## 4. Function-level coverage

| Behavior                                                                       | Result                                          | analysis                                                                                                                                                                                             |
| ------------------------------------------------------------------------------ | ----------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Non-`YYYY-MM-DD` version strings (e.g., `1.0`, `v1`, `2026/01/01`) and numbers | Covered (`arm-resource-invalid-version-format`) | Validates every member of `@versioned` namespace enums against `YYYY-MM-DD[-suffix]` and rejects numeric/undefined members ([source](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/arm-resource-invalid-version-format.ts)). |
| Calendar range bounds (`20xx`, month `01-12`, day `01-31`)                     | Broader in TypeSpec (minor policy gap)          | TypeSpec uses `[\d]{4}-[\d]{2}-[\d]{2}`, which accepts impossible dates like `2026-13-45` or `1999-01-01`; Swagger enforces `20\d{2}`, `01-12`, `01-31`. Consider tightening regex in a follow-up if ARM RPC policy desires it. |
| Suffix policy (`-preview` only vs arbitrary `-suffix[.N]`)                     | Intentional policy difference                   | TypeSpec explicitly documents support for versioned suffixes such as `-alpha.1`, whereas Swagger `APIVersionPattern` allows only `-preview`.                                                         |
| External referenced legacy Swagger `common.json` `info.version`                | Out of TypeSpec source scope (Swagger artifact) | TypeSpec lints authored `@versioned` enums, not hand-written external OpenAPI 2.0 `common.json` files.                                                                                               |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `main` at `216ccf8e69` (core `c2b1bf6297`, Azure `0.74.0`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`). Evidence-only backfill run.
- **Validation:** 490/490 projects assessed with zero compile failures and exact pre-suppression reconciliation. Full witness details: [evidence-details.md](evidence-details.md) and [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json).
