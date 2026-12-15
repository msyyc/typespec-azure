# LroLocationHeader migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/lro-location-header` is assessed against Swagger linter [LroLocationHeader](https://github.com/Azure/azure-openapi-validator/blob/main/docs/lro-location-header.md).

## 2. Coverage

The frozen ARM comparison assessed **490 / 490 projects** with **zero compilation failures or exclusions**, reusing the pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99`.

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |            235 |             168 |

TypeSpec comprises **2 configured + 166 captured suppressed** diagnostics across **48 projects**, with exact pre-suppression multiset reconciliation (`0` unmatched).

**Assessed coverage:** All 490/490 projects were evaluated. **47 / 47 (100%)** Swagger-affected projects have corresponding TypeSpec `lro-location-header` diagnostics (`0` Swagger-only projects), plus **1** TypeSpec-only project (`Microsoft.Kusto/Kusto`). **483 / 490** projects have exact equal raw counts.

**Analysis:** Project coverage is 100% (47/47) with zero Swagger-only projects. Every single Swagger-higher excess (`+78`) comes from a single multi-file service (`Microsoft.Network/Network/Network`: `91` raw Swagger findings across 10 files / only `12` unique JSON paths vs `13` TypeSpec findings). The 1 TypeSpec-only project (`Kusto`) is a `@sharedRoute` operation emitted under `x-ms-paths`, which Swagger's `$.paths[*][*]` selector misses. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

| Difference (with evidence)                                                                                                  | Swagger diagnostics (raw / paths) | TypeSpec diagnostics for the same check | analysis                                                                                                                                                                                                              |
| --------------------------------------------------------------------------------------------------------------------------- | --------------------------------: | --------------------------------------: | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [`Network`: multi-file Swagger duplication of 12 paths across 10 files](evidence-details.md#detailed-causal-notes-and-witnesses) |                           91 / 12 |                                      13 | The entire corpus Swagger-higher excess (`+78`) is `Microsoft.Network/Network/Network`, where 12 unique JSON paths are validated across 10 Swagger files (`expressRoute.json` 14, `networkGateway.json` 13, `virtualWan.json` 12, etc.) vs 13 TypeSpec source operations. |
| [`Kusto` TypeSpec-only: `@sharedRoute` emitted under `x-ms-paths`](evidence-details.md#detailed-causal-notes-and-witnesses) |                             0 / 0 |                                       1 | `Kusto/routes.tsp:90` (`getLocation`, `@route("...?operationResultResponseType=Location")`) emits under `x-ms-paths`, which Swagger's `$.paths[*][*]` selector fails to inspect. TypeSpec correctly catches it.       |
| [5 projects with multi-version / unemitted source operations (`NetApp`, `AppService`, `Search`, `Compute`, `DataBoxEdge`)](evidence-details.md#top-project-differences) |                           27 / 27 |                                      37 | Unprojected TypeSpec source includes older/removed API-version or non-latest operations returning `202` without `Location` (`-10` across 5 projects: `NetApp` -3, `AppService` -2, `Search` -2, `Compute` -2, `DataBoxEdge` -1). |
| [All other 483 projects (exact equal counts)](evidence-details.md#quantitative-summary-suppression-inclusive)               |                         117 / 117 |                                     117 | Exact 1:1 count match on 483 / 490 projects (including 41 overlapping projects with identical counts).                                                                                                                |

**Raw-count reconciliation:** **`235 - 168 = (91 - 13) + (0 - 1) + (27 - 37) + (117 - 117) = +78 - 1 - 10 + 0 = +67`**. Swagger-higher excess is **78** (100% Network), TypeSpec-higher excess is **11** (6 projects), and **483 / 490** projects have equal raw counts. Zero unexplained residual at project-partition level.

## 4. Function-level coverage

| Behavior                                                                      | Result                                  | analysis                                                                                                                                                                                       |
| ----------------------------------------------------------------------------- | --------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Any operation returning HTTP `202` without case-insensitive `Location` header | Covered (`lro-location-header`)         | Inspects every HTTP operation's `202` responses for a case-insensitive `Location` header ([source](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/lro-location-header.ts)). |
| `@sharedRoute` operations emitted under `x-ms-paths`                          | Covered in TypeSpec (missed by Swagger) | Witnessed in `Microsoft.Kusto/Kusto/routes.tsp:90`. Swagger's selector inspects `$.paths` only.                                                                                                |
| Case-insensitive `Location` header matching (`location`, `Location`)          | Covered                                 | Both linters perform case-insensitive header-name comparison.                                                                                                                                  |
| Suppression handling                                                          | Covered                                 | 166 suppressed + 2 configured findings captured across all 490 programs with zero unmatched configured findings.                                                                               |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `main` at `216ccf8e69` (core `c2b1bf6297`, Azure `0.74.0`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`). Evidence-only backfill run.
- **Validation:** 490/490 projects assessed with zero compile failures and exact pre-suppression multiset reconciliation. Full evidence: [evidence-details.md](evidence-details.md) and [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json).
