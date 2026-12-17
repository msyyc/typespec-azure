# ParametersInPointGet migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/no-query-in-point-op` is assessed against Swagger linters [`ParametersInPointGet`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/parameters-in-point-get.md) and [`ValidQueryParametersForPointOperations`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/valid-query-parameters-for-point-operations.md). Original migration linter PR: [Azure/typespec-azure#5273](https://github.com/Azure/typespec-azure/pull/5273).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed with zero compilation failures or exclusions against pinned shared production Swagger baseline `swagger-arm-20261117-6eeeaa99`. Reported diagnostics in the table below cover production `ParametersInPointGet` (`551` raw; `161` file-independent across `42` projects) versus the `GET`-verb subset of `no-query-in-point-op` (`418` configured + `0` suppressed = `418` across `42` projects; `459` additional `PUT`/`PATCH`/`DELETE` diagnostics are outside `ParametersInPointGet`'s `GET`-only scope). `ValidQueryParametersForPointOperations` is `stagingOnly` and is unassessed on `6eeeaa99` because no staging supplement exists for this baseline ([member note](members/ValidQueryParametersForPointOperations/migration.md)).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |            551 |             418 |

**Assessed coverage:** **42 / 42 (100.0%)** project overlap on `ParametersInPointGet` (`0` Swagger-only; `0` TypeSpec-only). However, **~208 of the `418` `GET` TypeSpec diagnostics are confirmed duplicate warnings** caused by a missing `isTemplateDeclarationOrInstance(operation)` guard in `no-query-in-point-op.ts:24` (tracked in [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438)). Per-member notes: [ParametersInPointGet](members/ParametersInPointGet/migration.md) and [ValidQueryParametersForPointOperations](members/ValidQueryParametersForPointOperations/migration.md).

**Analysis:** Every templated point operation (such as `ArmResourceRead` in `WorkbooksApi/Workbook.tsp:64-73`) currently fires **twice** on the exact same `parameter.property` location—once on the concrete alias and once on the instantiated template source—inflating `~210` unique `GET` findings to `418`. A minor case-sensitivity divergence (`toLowerCase() === "api-version"` vs. Swagger's case-sensitive check) also exists. This report should be refreshed once [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438) merges. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Both columns use the section 2 production `ParametersInPointGet` (`GET`-only) scope (`551` Swagger vs. `418` TypeSpec). Grouped Swagger counts show **file-independent paths** (`raw / file-independent`).

| Difference (with evidence) | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [Multi-file Swagger duplication (`SQL`, `Network`, etc.)](evidence-details.md) | 390 / 0 | 0 | `551 - 161 = +390` raw Swagger occurrences are repeated across multiple emitted Swagger files for the same path. **Coverage status:** covered. **Proposed action:** no code change recommended. |
| [Duplicate TypeSpec diagnostics from missing `isTemplateDeclarationOrInstance` guard (`~38` projects, e.g. `WorkbooksApi/Workbook.tsp:64-73`)](evidence-details.md) | 0 / 0 | 208 | `no-query-in-point-op.ts:24` has no template guard while targeting project-owned `parameter.property`, firing twice on every templated point `GET` (`1` Swagger hit -> `2` TypeSpec hits at `1` unique location). **Coverage status:** confirmed TypeSpec linter bug. **Proposed action:** tracked in [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438). |
| [Matched `GET` findings + unemitted/source-only `GET` operations (`161` file-independent Swagger vs. `~210` unique TypeSpec)](evidence-details.md) | 161 / 161 | 210 | Net `-49`: `161` file-independent Swagger findings matched across all `42 / 42` projects plus `~49` source-only/multi-version/client `GET` operations (exact post-fix deduplicated count to be re-measured after `#6438` is resolved). **Coverage status:** covered / source scope. **Proposed action:** refresh after `#6438` is resolved. |

**Raw-count reconciliation:** **`551 - 418 = +390 - 208 - 49 = +133`** (file-independent: `161 - 418 = -257`; exact unique-vs-duplicate split will be re-verified after `#6438` is resolved; [evidence-details.md](evidence-details.md)).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Flag query parameters other than `api-version` on ARM point `GET` operations (`ParametersInPointGet`) | Covered (with duplicate bug `#6438`) | Matches `42 / 42` violating ARM projects (`no-query-in-point-op.ts:24-49`); duplicate template-alias diagnostics tracked in [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438). |
| Case sensitivity of `api-version` parameter name | Minor divergence | TypeSpec compares `parameter.options.name.toLowerCase() === "api-version"` (case-insensitive), whereas Swagger checks `!== "api-version"` (case-sensitive). |
| `PUT`/`PATCH`/`DELETE` point operations (`ValidQueryParametersForPointOperations`, `stagingOnly`) | Unassessed on `6eeeaa99` | Rule emits `459` non-`GET` diagnostics (`~half` duplicated by `#6438`), but no `stagingOnly` supplement exists for `6eeeaa99` ([member note](members/ValidQueryParametersForPointOperations/migration.md)). |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `216ccf8e69` (identical on `origin/main` `c626402264`; core `c2b1bf6297`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`).
- **Counting evidence:** [ParametersInPointGet](members/ParametersInPointGet/migration.md), [ValidQueryParametersForPointOperations](members/ValidQueryParametersForPointOperations/migration.md), [evidence-details.md](evidence-details.md), [`runs/run-1/coverage.json`](runs/run-1/coverage.json), [`runs/run-1/manifest.json`](runs/run-1/manifest.json).
- **Validation:** 490/490 projects assessed; rule enabled in ARM `all` and disabled (`false`) in `@azure-tools/typespec-azure-rulesets/resource-manager`.
- **Follow-ups:** [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438); refresh this report after the linked issue is resolved.
