# UnSupportedPatchProperties migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/no-unsafe-patch-body-properties` is assessed against Swagger linter rule [`UnSupportedPatchProperties`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/un-supported-patch-properties.md) as part of the 4-member ARM PATCH consolidation in [Azure/typespec-azure#5294](https://github.com/Azure/typespec-azure/pull/5294). See the [group migration report](../../migration.md).

## 2. Coverage

Assessed across all **487 / 487** frozen ARM projects (`0` failed or unassessed; profile: `production`). Per-member TypeSpec linter raw diagnostic attribution is unassessed separately from the consolidated 4-rule run (`1,429` combined TypeSpec diagnostics across `133` projects).

| Count | Swagger linter | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics | 110 | Unassessed (per-member; 1,429 group total) |

**Analysis:** **Assessed coverage:** `UnSupportedPatchProperties` fires **110** raw Swagger linter observations across **45** projects; `no-unsafe-patch-body-properties` reports findings in **40 / 45** of those projects (**5** Swagger-only projects). Covers reserved immutable root fields and generic lifecycle immutability (`138` `immutable` diagnostics); all 5 Swagger-only projects involve Read/Create-only properties excluded from effective PATCH input (`provisioningState` and `ConfidentialLedger` `location`). See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Full signed raw-count reconciliation across all four consolidated PATCH rules (`2,289 - 1,429 = +860`) is maintained in the [group migration report](../../migration.md#3-why-diagnostic-counts-differ) and [evidence-details.md](../../evidence-details.md).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Core `UnSupportedPatchProperties` semantics within consolidated PATCH rule | Covered (see group report for exact boundaries) | Covers reserved immutable root fields and generic lifecycle immutability (`138` `immutable` diagnostics); all 5 Swagger-only projects involve Read/Create-only properties excluded from effective PATCH input (`provisioningState` and `ConfidentialLedger` `location`). Full behavior matrix in [group report](../../migration.md#4-function-level-coverage) and [evidence-details.md](../../evidence-details.md). |

## NOTES

- **Inputs:** Shared with [group migration report](../../migration.md#notes) (PR [#5294](https://github.com/Azure/typespec-azure/pull/5294), 487 frozen ARM projects, specs `2cd3c5dd6d00`).
- **Counting evidence:** [summary.json](../../runs/20261204-consolidated-4-rules/summary.json), [coverage.md](../../runs/20261204-consolidated-4-rules/coverage.md), [differences.md](../../runs/20261204-consolidated-4-rules/differences.md).
