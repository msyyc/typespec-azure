# PatchPropertiesCorrespondToPutProperties migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/no-unsafe-patch-body-properties` is assessed against Swagger linter rule [`PatchPropertiesCorrespondToPutProperties`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/patch-properties-correspond-to-put-properties.md) as part of the 4-member ARM PATCH consolidation in [Azure/typespec-azure#5294](https://github.com/Azure/typespec-azure/pull/5294). See the [group migration report](../../migration.md).

## 2. Coverage

Assessed across all **487 / 487** frozen ARM projects (`0` failed or unassessed; profile: `staging (arm-staging-spectral)`). Per-member TypeSpec linter raw diagnostic attribution is unassessed separately from the consolidated 4-rule run (`1,429` combined TypeSpec diagnostics across `133` projects).

| Count | Swagger linter | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics | 1,314 | Unassessed (per-member; 1,429 group total) |

**Analysis:** **Assessed coverage:** `PatchPropertiesCorrespondToPutProperties` fires **1,314** raw Swagger linter observations across **335** projects; `no-unsafe-patch-body-properties` reports findings in **111 / 335** of those projects (**224** Swagger-only projects). Covers genuine PATCH body-shape (`missingBody`, `nonObjectBody`, `emptyBody`) and type-compatibility (`incompatibleType`) violations absorbed from #5481 while intentionally rejecting `1,132` `_.isEqual` metadata/readOnly false positives across 224 Swagger-only projects; 29 format/bounds constraint records remain deferred. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Full signed raw-count reconciliation across all four consolidated PATCH rules (`2,289 - 1,429 = +860`) is maintained in the [group migration report](../../migration.md#3-why-diagnostic-counts-differ) and [evidence-details.md](../../evidence-details.md).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Core `PatchPropertiesCorrespondToPutProperties` semantics within consolidated PATCH rule | Covered (see group report for exact boundaries) | Covers genuine PATCH body-shape (`missingBody`, `nonObjectBody`, `emptyBody`) and type-compatibility (`incompatibleType`) violations absorbed from #5481 while intentionally rejecting `1,132` `_.isEqual` metadata/readOnly false positives across 224 Swagger-only projects; 29 format/bounds constraint records remain deferred. Full behavior matrix in [group report](../../migration.md#4-function-level-coverage) and [evidence-details.md](../../evidence-details.md). |

## NOTES

- **Inputs:** Shared with [group migration report](../../migration.md#notes) (PR [#5294](https://github.com/Azure/typespec-azure/pull/5294), 487 frozen ARM projects, specs `2cd3c5dd6d00`).
- **Counting evidence:** [summary.json](../../runs/20261204-consolidated-4-rules/summary.json), [coverage.md](../../runs/20261204-consolidated-4-rules/coverage.md), [differences.md](../../runs/20261204-consolidated-4-rules/differences.md).
