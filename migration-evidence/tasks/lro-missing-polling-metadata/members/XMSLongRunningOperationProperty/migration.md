# XMSLongRunningOperationProperty migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/lro-missing-polling-metadata` (polling-header check) is assessed against Swagger linter [`XMSLongRunningOperationProperty`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/xms-long-running-operation-property.md). Member of [lro-missing-polling-metadata migration](../../migration.md).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed against baseline `swagger-arm-20261117-6eeeaa99` with exhaustive pre-suppression capture (`0` suppressed). `XMSLongRunningOperationProperty` reports `6` findings across `3` projects (`Advisor` `1`, `Help` `3`, `KeyVault` `2`); `lro-missing-polling-metadata` matches all `6` plus `1` stricter semantic finding (`HorizonDb`).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |              6 |               7 |

**Assessed coverage:** **3 / 3 (100.0%)** project overlap and **6 / 6 (100.0%)** exact defect-level match (`0` Swagger-only; `1` TypeSpec-only: `HorizonDb`).

**Analysis:** Polling-header enforcement matches `XMSLongRunningOperationProperty` 100% and additionally catches legacy extension metadata lacking full polling semantics in `HorizonDb`. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [`HorizonDb` legacy `PUT` LRO headers without `getLroMetadata` polling semantics](../../evidence-details.md#3-native-only-finding-in-horizondb) | 0 | 1 | `HorizonDb` emits `x-ms-long-running-operation: true` via legacy extension (satisfying Swagger) while lacking complete `getLroMetadata` polling semantics. **Coverage status:** stricter TypeSpec semantic check. **Proposed action:** retain check. |

**Raw-count reconciliation:** **`6 - 7 = -1`** (`6` matched 1:1; `-1` stricter `HorizonDb` finding; `0` unresolved residual).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Require LRO polling metadata when `PUT`/`PATCH`/`POST`/`DELETE` `200`/`201`/`202`/`204` declares `Location` or `Azure-AsyncOperation` | Covered | Matches `6 / 6` Swagger observations (`lro-missing-polling-metadata.ts:59-65`) + `1` stricter `HorizonDb` finding. |

## NOTES

- **Inputs:** Shared 490/490 pre-suppression assessment on `216ccf8e69` / `6eeeaa99` — see [umbrella NOTES](../../migration.md#notes).
