# GetResponseCodes migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/use-standard-response-codes` (`servicePolicies.get`) is assessed against Swagger linter [`GetResponseCodes`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/get-response-codes.md). Member of [use-standard-response-codes migration](../../migration.md).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed against baseline `swagger-arm-20261117-6eeeaa99` with exhaustive pre-suppression capture (`0` suppressed). `GetResponseCodes` reports `96` occurrences; `servicePolicies.get` matches all `96` within the shared `398` `use-standard-response-codes` total.

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |             96 |              96 |

**Assessed coverage:** **96 / 96 (100.0%)** exact coverage across all violating ARM GET operations (`0` Swagger-only projects).

**Analysis:** `servicePolicies.get` matches `GetResponseCodes` 1:1 on the frozen ARM corpus. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [No GET-policy count difference](../../migration.md#3-why-diagnostic-counts-differ) | 0 | 0 | All `96` violating GET operations match 1:1 between `GetResponseCodes` and `servicePolicies.get`. **Coverage status:** covered. **Proposed action:** no code change recommended. |

**Raw-count reconciliation:** **`96 - 96 = 0`** (`0` unresolved residual; see [umbrella report](../../migration.md#3-why-diagnostic-counts-differ)).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| GET operations must include `200` and allow only `{200, 202, default}` | Covered | Exact `96 / 96` coverage in `servicePolicies.get` (`use-standard-response-codes.ts:97-118`). |

## NOTES

- **Inputs:** Shared 490/490 pre-suppression assessment on `216ccf8e69` / `6eeeaa99` — see [umbrella NOTES](../../migration.md#notes).
