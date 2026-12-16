# PatchBodyParametersSchema migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/no-unsafe-patch-body-properties` (`required`, `default`, `visibility`) is assessed against Swagger linter [`PatchBodyParametersSchema`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/patch-body-parameters-schema.md). Member of [Consolidated ARM PATCH body migration](../../migration.md).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed against production baseline `swagger-arm-20261117-6eeeaa99` with exhaustive pre-suppression capture (`1,422` combined `no-unsafe-patch-body-properties` diagnostics across all mapped members).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |            721 |           1,422 |

**Assessed coverage:** **94 / 97 (96.9%)** project overlap (`3` Swagger-only projects: `AzureResilienceManagement`, `ConfidentialLedger`, `SAPDiscoverySites`).

**Analysis:** The TypeSpec linter catches required and default PATCH properties (including falsy `= false`/`0`/`""` and array defaults missed by Swagger's truthiness check) while excluding `Read`/`Create`-only non-payload properties. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [`Read`/`Create`-only input exclusion (`3` Swagger-only projects)](../../migration.md#3-why-diagnostic-counts-differ) | 4 | 0 | `AzureResilienceManagement` (`2`), `ConfidentialLedger` (`1`), and `SAPDiscoverySites` (`1`) reflect effective-input visibility exclusion and optionality boundaries. **Coverage status:** intentional TypeSpec input policy. **Proposed action:** retain current policy. |
| [Shared-rule diagnostics, falsy/array defaults, and inherited `ResourceUpdateAsync`](../../migration.md#3-why-diagnostic-counts-differ) | 717 | 1,422 | Includes falsy/array defaults missed by Swagger plus shared `missing`/`immutable`/body-shape diagnostics across the consolidated rule. **Coverage status:** covered / stricter TypeSpec checks. **Proposed action:** retain current checks. |

**Raw-count reconciliation:** **`721 - 1,422 = (4 - 0) + (717 - 1,422) = +4 - 705 = -701`** (see combined 3-rule production reconciliation in [umbrella report](../../migration.md#3-why-diagnostic-counts-differ)).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Disallow required properties and default values on PATCH body properties | Covered | Covers authored input including falsy (`= false`, `= 0`, `= ""`) and array defaults plus inherited `ResourceUpdateAsync` interfaces. |
| `x-ms-mutability: ["create"]` on non-payload properties | Reviewed policy difference | `propertiesOf()` filters out `Read`/`Create`-only properties before visibility checks (`0` `visibility` diagnostics). |

## NOTES

- **Inputs:** Shared 490/490 pre-suppression production assessment on `216ccf8e69` / `6eeeaa99` — see [umbrella NOTES](../../migration.md#notes).
