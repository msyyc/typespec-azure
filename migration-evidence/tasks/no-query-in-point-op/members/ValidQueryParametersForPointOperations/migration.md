# ValidQueryParametersForPointOperations migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/no-query-in-point-op` (`PUT`/`PATCH`/`DELETE` subset) is assessed against staging-only Swagger linter [`ValidQueryParametersForPointOperations`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/valid-query-parameters-for-point-operations.md). Member of [ParametersInPointGet migration](../../migration.md).

## 2. Coverage

`ValidQueryParametersForPointOperations` is `stagingOnly` and was **not evaluated** on production baseline `swagger-arm-20261117-6eeeaa99` (no staging supplement exists for `6eeeaa99`). On the TypeSpec side, `no-query-in-point-op` emits `459` non-`GET` (`PUT`/`PATCH`/`DELETE`) configured diagnostics across all `490` projects (`~half` duplicated by [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438)).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |              0 |             459 |

**Assessed coverage:** **Unassessed on Swagger side** (`0` indicates `stagingOnly` not evaluated on `6eeeaa99`, not zero violations). Rule behavior for `PUT`/`PATCH`/`DELETE` is established by unit tests (`no-query-in-point-op.test.ts`).

**Analysis:** Staging-only corpus recall requires a staging supplement; template-alias duplication is tracked in [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438). See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [Swagger `stagingOnly` rule not evaluated on production `6eeeaa99` baseline + `#6438` duplicates](../../migration.md#3-why-diagnostic-counts-differ) | 0 | 459 | Swagger `0` reflects absent staging supplement on `6eeeaa99`; TypeSpec `459` includes `PUT`/`PATCH`/`DELETE` findings (~half duplicated by `#6438`). **Coverage status:** unassessed against staging corpus. **Proposed action:** refresh after [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438) merges (and when a `6eeeaa99` staging supplement is available). |

**Raw-count reconciliation:** **`0 - 459 = -459`** (Swagger staging-only not evaluated on `6eeeaa99`).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Flag non-`api-version` query parameters on ARM point `PUT`/`PATCH`/`DELETE` operations | Covered in unit tests (staging corpus unassessed; `#6438` open) | `pointOperationVerbs` includes `put`, `patch`, `delete` (`no-query-in-point-op.ts:4`); duplicate template firing tracked in [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438). |

## NOTES

- **Inputs:** Shared 490/490 assessment on `216ccf8e69` / `6eeeaa99` — see [umbrella NOTES](../../migration.md#notes).
