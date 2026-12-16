# ConsistentPatchProperties migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/no-unsafe-patch-body-properties` (`missing`) is assessed against Swagger linter [`ConsistentPatchProperties`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/consistent-patch-properties.md). Member of [Consolidated ARM PATCH body migration](../../migration.md).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed against production baseline `swagger-arm-20261117-6eeeaa99` with exhaustive pre-suppression capture (`1,422` combined `no-unsafe-patch-body-properties` diagnostics across all mapped members).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |            154 |           1,422 |

**Assessed coverage:** **27 / 27 (100.0%)** exact project overlap (`0` Swagger-only projects).

**Analysis:** The TypeSpec linter matches all `27 / 27` violating ARM projects and reports missing PATCH properties at leaf-property granularity rather than parent-object granularity. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [Leaf-level reporting & shared consolidated-rule diagnostics](../../migration.md#3-why-diagnostic-counts-differ) | 154 | 1,422 | TypeSpec reports per-leaf missing property and includes shared `required`/`default`/`immutable`/body-shape diagnostics from the consolidated rule. **Coverage status:** covered (granularity + shared rule). **Proposed action:** no code change recommended. |

**Raw-count reconciliation:** **`154 - 1,422 = -1,268`** (see combined 3-rule production reconciliation in [umbrella report](../../migration.md#3-why-diagnostic-counts-differ)).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Flag PATCH body properties absent from the resource model / `200`-`201` / sibling GET schema | Covered | `27 / 27` project overlap; leaf-level reporting across nested models, arrays, and records. |

## NOTES

- **Inputs:** Shared 490/490 pre-suppression production assessment on `216ccf8e69` / `6eeeaa99` — see [umbrella NOTES](../../migration.md#notes).
