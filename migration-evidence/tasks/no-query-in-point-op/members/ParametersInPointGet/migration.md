# ParametersInPointGet migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/no-query-in-point-op` (`GET`-verb subset) is assessed against Swagger linter [`ParametersInPointGet`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/parameters-in-point-get.md). Member of [ParametersInPointGet migration](../../migration.md).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed against production baseline `swagger-arm-20261117-6eeeaa99` (`551` raw / `161` file-independent Swagger findings across `42` projects vs. `418` `GET` TypeSpec findings across `42` projects, `0` suppressed).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |            551 |             418 |

**Assessed coverage:** **42 / 42 (100.0%)** project overlap; `~208` of the `418` TypeSpec warnings are duplicates from missing template-source filtering ([Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438)).

**Analysis:** Refresh after [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438) merges to confirm exact post-deduplication counts. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

| Difference (with evidence) | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [Multi-file Swagger duplication + TypeSpec template-alias duplicates (`#6438`) + source scope](../../migration.md#3-why-diagnostic-counts-differ) | 551 / 161 | 418 | `+390` multi-file Swagger repetition, `-208` duplicate TypeSpec diagnostics from missing `isTemplateDeclarationOrInstance` guard ([Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438)), and `-49` source-only `GET` operations. **Coverage status:** covered (duplicate bug open). **Proposed action:** refresh after [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438) merges. |

**Raw-count reconciliation:** **`551 - 418 = +390 - 208 - 49 = +133`** (see [umbrella report](../../migration.md#3-why-diagnostic-counts-differ)).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Flag non-`api-version` query parameters on ARM point `GET` operations | Covered (bug `#6438` open) | `42 / 42` project overlap; duplicate firing on templated `GET` aliases tracked in [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438). |

## NOTES

- **Inputs:** Shared 490/490 assessment on `216ccf8e69` / `6eeeaa99` — see [umbrella NOTES](../../migration.md#notes).
