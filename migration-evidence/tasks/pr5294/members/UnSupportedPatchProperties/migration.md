# UnSupportedPatchProperties migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/no-unsafe-patch-body-properties` (`immutable`) is assessed against Swagger linter [`UnSupportedPatchProperties`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/un-supported-patch-properties.md). Member of [Consolidated ARM PATCH body migration](../../migration.md).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed against production baseline `swagger-arm-20261117-6eeeaa99` with exhaustive pre-suppression capture (`1,422` combined `no-unsafe-patch-body-properties` diagnostics across all mapped members).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |            106 |           1,422 |

**Assessed coverage:** **39 / 44 (88.6%)** project overlap (`5` Swagger-only projects: `DynatraceObservability`, `Elastic`, `Help`, `SecurityConnectorsDevOpsAPI`, `ServiceGroups`).

**Analysis:** All `5` Swagger-only projects stem from `Read`/`Create`-only `properties.provisioningState` or `location` excluded from effective PATCH input by TypeSpec's payload-visibility policy. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [`Read`/`Create`-only effective input (`5` Swagger-only projects)](../../migration.md#3-why-diagnostic-counts-differ) | 8 | 0 | `DynatraceObservability` (`1`), `Elastic` (`1`), `Help` (`1`), `SecurityConnectorsDevOpsAPI` (`4`), and `ServiceGroups` (`1`) are `Read`/`Create`-only fields excluded from effective PATCH payloads. **Coverage status:** intentional TypeSpec input policy. **Proposed action:** retain current policy. |
| [Generic lifecycle immutability & shared consolidated-rule diagnostics](../../migration.md#3-why-diagnostic-counts-differ) | 98 | 1,422 | TypeSpec additionally enforces generic non-`Update` resource lifecycle immutability beyond the reserved-field list plus shared consolidated checks. **Coverage status:** covered / stricter TypeSpec checks. **Proposed action:** retain current checks. |

**Raw-count reconciliation:** **`106 - 1,422 = (8 - 0) + (98 - 1,422) = +8 - 1,324 = -1,316`** (see combined 3-rule production reconciliation in [umbrella report](../../migration.md#3-why-diagnostic-counts-differ)).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Disallow writable reserved root fields (`id`, `name`, `type`, `location`, `systemData`, `provisioningState`) in PATCH payloads | Covered | Covers reserved ARM fields plus generic `@visibility`-based resource immutability. |
| `Read`/`Create`-only properties absent from effective PATCH payload | Reviewed policy difference | Intentionally excluded by TypeSpec payload-visibility policy (`5` Swagger-only projects). |

## NOTES

- **Inputs:** Shared 490/490 pre-suppression production assessment on `216ccf8e69` / `6eeeaa99` — see [umbrella NOTES](../../migration.md#notes).
