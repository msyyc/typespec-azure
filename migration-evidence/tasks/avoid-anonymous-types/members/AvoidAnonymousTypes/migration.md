# AvoidAnonymousTypes member assessment

## 1. Scope

Member rule [AvoidAnonymousTypes](https://github.com/Azure/azure-openapi-validator/blob/main/docs/avoid-anonymous-types.md) mapped to `@azure-tools/typespec-azure-core/no-unnamed-types` (shared M:1 group with [AvoidAnonymousParameter](../AvoidAnonymousParameter/migration.md); see [main report](../../migration.md)). Original migration linter PR: [Azure/typespec-azure#5551](https://github.com/Azure/typespec-azure/pull/5551).

## 2. Coverage

Assessed across **490 / 490 frozen ARM projects** (`0` failures) against shared Swagger baseline `swagger-arm-20261117-6eeeaa99` on canonical `main` (`216ccf8e69`).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |             32 |              46 |

TypeSpec comprises **6 configured** (`5` ARM dictionary responses + `1` SDK-only `CustomLocations/client.tsp` anonymous model) + **40 captured suppressed** (`32` anonymous models + `8` anonymous unions across 13 ARM projects).

**Assessed coverage:** All 5 dictionary response contexts (`ApiManagement`, `DeveloperHub`, `HDInsight`, `Network` x2 — `23` raw Swagger occurrences including Network's `20` multi-file duplicates) are directly warned by `no-unnamed-types`; the remaining `9` Swagger dictionary-property occurrences are covered and suppressed under `arm-no-record`. See [main report](../../migration.md) and [policy evidence](../../policy-evidence.md).

## 3. Why diagnostic counts differ

| Difference (with evidence)                                                                                     | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | analysis                                                                                                                                                   |
| -------------------------------------------------------------------------------------------------------------- | ----------------------------------: | --------------------------------------: | ---------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Network dictionary responses (multi-file repetition)](../../policy-evidence.md#network-response-observations) |                              20 / 2 |                                       2 | Two original schemas repeated across nine validator inputs (`+18`).                                                                                        |
| [9 dictionary-valued model properties](../../policy-evidence.md#nested-dictionary-valued-properties)           |                               9 / 9 |                                       0 | Covered and explicitly suppressed under `arm-no-record` (`+9`).                                                                                            |
| [3 ordinary dictionary responses](../../policy-evidence.md#network-response-observations)                      |                               3 / 3 |                                       3 | Exact 1:1 match (`0`).                                                                                                                                     |
| [41 TypeSpec-only inline anonymous models (`33`) & unions (`8`)](../../runs/batch-20261215/coverage.json)      |                               0 / 0 |                                      41 | 40 suppressed inline TypeSpec models/unions (which AutoRest hoists into named definitions) + 1 `client.tsp` model outside ARM Swagger (`-41`).             |

**Raw-count reconciliation:** **`32 - 46 = +18 + 9 + 0 - 41 = -14`**. **Zero unexplained residual.**

## 4. Function-level coverage

| Behavior                                                      | Result                                      | analysis                                                                                                              |
| ------------------------------------------------------------- | ------------------------------------------- | --------------------------------------------------------------------------------------------------------------------- |
| Unnamed `Record<T>` / project-generic responses               | Covered (`no-unnamed-types` `response`)     | 5/5 corpus response contexts warned ([policy evidence](../../policy-evidence.md#assessed-implementation-and-contract)). |
| Inline anonymous property models/unions/enums/scalars         | Covered (`no-unnamed-types` `default`)      | 40 suppressed + 1 `client.tsp` configured findings captured across 14 projects.                                       |
| Dictionary-valued properties inside models                    | Owned by `arm-no-record` (suppressed)       | All 9 corpus declarations suppress `arm-no-record`.                                                                   |

## NOTES

- **Inputs:** Shared batch run at canonical `main` `216ccf8e69`, core `c2b1bf6297`, specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`). See [main report](../../migration.md).
