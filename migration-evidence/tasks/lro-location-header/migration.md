# LroLocationHeader migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/lro-location-header` is assessed against Swagger linter [`LroLocationHeader`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/lro-location-header.md).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed with zero compilation failures or exclusions against pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99`. Reported diagnostics are individual occurrences within the unprojected source comparison scope, with exhaustive pre-suppression capture across all 490 programs (`0` configured + `168` suppressed = `168`; `0` unmatched configured findings).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |            235 |             168 |

**Assessed coverage:** **47 / 47 (100.0%)** Swagger project overlap (`0` Swagger-only projects; `3` TypeSpec-only projects; `440 / 490` equal at `0`). Exact operation-level pairing across the overlapping projects remains unassessed.

**Analysis:** Core `202` `Location`-header semantics match Swagger across all `47 / 47` violating ARM projects, and TypeSpec additionally covers `@sharedRoute` / `x-ms-paths` (`Kusto/routes.tsp:90`). One template-traversal bug (`lro-location-header.ts` lacks `isTemplateDeclarationOrInstance`, causing duplicate warnings on concrete aliases of project-defined `202` templates) is tracked in [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438). See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Both columns use the section 2 source scope and exhaustive pre-suppression policy.

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [Multi-file Swagger duplication (`SQL`, `Network`, etc.)](evidence-details.md#top-project-differences) | 185 | 106 | Swagger repeats single `202` operations across multiple emitted Swagger files (`+79` Swagger-higher excess across multi-file projects). **Coverage status:** covered. **Proposed action:** no code change recommended. |
| [`@sharedRoute` / `x-ms-paths`, unemitted source operations (`Search/client.tsp:650`), and template-alias multiplicity (`5` TypeSpec-higher projects)](evidence-details.md#detailed-causal-notes-and-witnesses) | 50 | 62 | Net `-12`: TypeSpec covers `@sharedRoute` / `x-ms-paths` (`Kusto/routes.tsp:90`) that Swagger's `$.paths[*][*]` selector skips, plus unemitted `client.tsp` operations (`Search/client.tsp:650`) and missing template-guard duplicates on project templates. **Coverage status:** broader scope + open template-guard bug. **Proposed action:** track template-guard fix in [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438). |

**Raw-count reconciliation:** **`235 - 168 = (185 - 106) + (50 - 62) = +79 - 12 = +67`** (`0` unexplained arithmetic residual; exact per-operation join across the 5 TypeSpec-higher projects will be refreshed after `#6438` is resolved; [evidence-details.md](evidence-details.md)).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Require case-insensitive `Location` header on explicit numeric `202` responses | Covered | Matches `47 / 47` violating ARM projects (`lro-location-header.ts:32-47`) and covers `@sharedRoute`/`x-ms-paths` (`Kusto/routes.tsp:90`); note `lro-location-header.test.ts` currently lacks explicit tests for lowercase `location` or multi-variant `202` responses, and `HttpStatusCodeRange` is ignored (`!== 202`). |
| Template traversal (`op start is Start<T>`) | Open issue ([Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438)) | `lro-location-header.ts` lacks `isTemplateDeclarationOrInstance(op)` and double-fires on concrete aliases of project-defined templates. |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `216ccf8e69` (identical on `origin/main` `c626402264`; core `c2b1bf6297`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`).
- **Counting evidence:** [evidence-details.md](evidence-details.md), [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json), [`runs/batch-20261215/manifest.json`](runs/batch-20261215/manifest.json).
- **Validation:** 490/490 projects assessed with exhaustive pre-suppression reconciliation (`0` unmatched); rule enabled by default in `@azure-tools/typespec-azure-rulesets/resource-manager`.
- **Follow-ups:** [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438); refresh this report after the linked issue is resolved.
