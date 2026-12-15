# AvoidAnonymousParameter member assessment

## 1. Scope

Member rule [AvoidAnonymousParameter](https://github.com/Azure/azure-openapi-validator/blob/main/docs/anonymous-body-parameter.md) mapped to `@azure-tools/typespec-azure-core/no-unnamed-types` (shared M:1 group with [AvoidAnonymousTypes](../AvoidAnonymousTypes/migration.md); see [main report](../../migration.md)). Original migration linter PR: [Azure/typespec-azure#5522](https://github.com/Azure/typespec-azure/pull/5522).

## 2. Coverage

Assessed across **490 / 490 frozen ARM projects** (`0` failures) against shared Swagger baseline `swagger-arm-20261117-6eeeaa99` on canonical `main` (`216ccf8e69`).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |              5 |               0 |

`TypeSpec linter` above counts `no-unnamed-types` diagnostics on request-body parameters (`0` in the 490-project corpus); the other `46` `no-unnamed-types` findings (`5` dictionary responses + `33` model-property anonymous models + `8` anonymous unions) belong to response/property contexts rather than `AvoidAnonymousParameter`.

**Assessed coverage:** All 490/490 projects were evaluated. All **5** Swagger `AvoidAnonymousParameter` findings occur in 5 projects (`DataFactory`, `DeveloperHub`, `HDInsight`, `MachineLearningServices`, `OffAzure`), and **all 5 are `Record<unknown>` / `Record<string>` request body parameters** (`{"type": "object", "additionalProperties": ...}`), not inline `{ ... }` anonymous models.

**Analysis:** `no-unnamed-types` covers inline `{ ... }` anonymous request-body parameters (verified by canonical tests in `no-unnamed-types.test.ts` and PR #5522) while intentionally delegating `Record<T>` parameters to `@azure-tools/typespec-azure-resource-manager/arm-no-record` — which actively flags (and is suppressed on) all 5 affected projects (`60`, `4`, `10`, `37`, and `23` suppressed `arm-no-record` findings respectively). See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

| Difference (with evidence)                                                                                                  | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis                                                                                                                                                                                                              |
| --------------------------------------------------------------------------------------------------------------------------- | ------------------: | --------------------------------------: | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [5 `Record<T>` request body parameters (`DataFactory`, `DeveloperHub`, `HDInsight`, `MachineLearningServices`, `OffAzure`)](../../runs/batch-20261215/coverage.json) |                   5 |                                       0 | All 5 emitted schemas are `{"type":"object","additionalProperties":...}` from `Record<unknown>` or `Record<string>` body parameters. Covered by `arm-no-record` (explicitly suppressed in all 5 projects) rather than duplicated in `no-unnamed-types`. |

**Raw-count reconciliation:** **`5 - 0 = +5`** (100% explained by `Record<T>` ownership in `arm-no-record`). **Zero unexplained residual.**

## 4. Function-level coverage

| Behavior                                                                         | Result                                                    | analysis                                                                                                                                                                                             |
| -------------------------------------------------------------------------------- | --------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Inline anonymous `{ ... }` request-body parameter (`@body` / `@bodyRoot` / template arg) | Covered (`no-unnamed-types` `operation` + `modelProperty`) | Verified by canonical tests in `packages/typespec-azure-core/test/rules/no-unnamed-types.test.ts` (PR #5522).                                                                                        |
| `Record<T>` request-body parameter (`additionalProperties`)                      | Owned by `arm-no-record` (explicitly suppressed)          | All 5 corpus hits are `Record<T>` body parameters; `arm-no-record` rejects `Record<T>` on operation parameters without duplicating warnings in `no-unnamed-types`.                                   |

## NOTES

- **Inputs:** Shared batch run at canonical `main` `216ccf8e69`, core `c2b1bf6297`, specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`). See [main report](../../migration.md).
