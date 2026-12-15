# XmsPageableForListCalls migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/list-response-envelope` is assessed against Swagger linter rule [`XmsPageableForListCalls`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/xms-pageable-for-list-calls.md).
Original migration linter PR: [Azure/typespec-azure#5379](https://github.com/Azure/typespec-azure/pull/5379) (consolidated in [Azure/typespec-azure#6044](https://github.com/Azure/typespec-azure/pull/6044)). See the [group migration report](../../migration.md).

## 2. Coverage

Assessed across all **490 / 490** frozen ARM projects (`swagger-arm-20261117-6eeeaa99`; `0` failed or unassessed).

| Count | Swagger linter | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics | 461 | Unassessed separately (612 consolidated group total) |

**Analysis:** **Assessed coverage:** `XmsPageableForListCalls` reports **461** raw (`276` file-independent) Swagger linter occurrences across **77** projects. Consolidated TypeSpec rule reports 280 missing-`@list` diagnostics (standalone `list-operation-missing-pageable` was retired in #6044). See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Full signed raw-count reconciliation (`900 - 612 = +288`) across all three consolidated members is maintained in the [group migration report](../../migration.md#3-why-diagnostic-counts-differ) and [evidence-details.md](../../evidence-details.md).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| `XmsPageableForListCalls` checks within `list-response-envelope` | Covered (with 3 group-level Swagger-only edge projects) | Consolidated TypeSpec rule reports 280 missing-`@list` diagnostics (standalone `list-operation-missing-pageable` was retired in #6044). Full matrix in [group report](../../migration.md#4-function-level-coverage). |

## NOTES

- **Inputs:** Shared with [group migration report](../../migration.md#notes) (`216ccf8e69c96faa956791399edc4fe648bd70d9`, `swagger-arm-20261117-6eeeaa99`).
- **Counting evidence:** [coverage.md](../../runs/run-1/coverage.md), [coverage.json](../../runs/run-1/coverage.json), [evidence-details.md](../../evidence-details.md).
