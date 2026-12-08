# OperationsApiResponseSchema migration

## 1. Scope

- **TypeSpec linter:** `@azure-tools/typespec-azure-resource-manager/use-standard-operations-response`
- **Original Swagger linter:** [`OperationsApiResponseSchema`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/operations-api-response-schema.md) ([implementation](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/packages/rulesets/src/spectral/functions/operations-api-schema.ts))
- **Group report:** [Group migration report](../../migration.md)

## 2. Coverage

Assessed across all **490 / 490** ARM TypeSpec projects in the frozen shared Swagger baseline (`swagger-arm-20261117-6eeeaa99`; `0` failed or unassessed projects; `0` diagnostics under default project configuration).

| Count | Swagger linter | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics | 38 | 36 (attributed to this member's tenant projects; 86 total across the merged rule) |

**Analysis:** **Assessed coverage:** Every in-scope tenant `GET /providers/{provider}/operations` violation reported by `OperationsApiResponseSchema` (**36 / 36**, 100.0% across 36 projects) is caught by `@azure-tools/typespec-azure-resource-manager/use-standard-operations-response`. Because the TypeSpec linter enforces the canonical `Azure.ResourceManager.CommonTypes.OperationListResult` model directly (which guarantees the required `value[]` item shape), any custom model failing `OperationsApiResponseSchema` is necessarily rejected. The remaining 2 Swagger diagnostics are confirmed non-tenant false positives from Swagger's unanchored path regex; see [Why diagnostic counts differ](#3-why-diagnostic-counts-differ). Because the merged TypeSpec rule also covers `OperationsApiSchemaUsesCommonTypes`, the 50 additional TypeSpec diagnostics on shape-valid custom models are attributed to the companion member, not TypeSpec false positives.

## 3. Why diagnostic counts differ

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics for the same check | Analysis |
| --- | ---: | ---: | --- |
| Non-tenant scoped paths matched by Swagger's unanchored regex ([details](../../evidence-details.md#3-non-tenant-swagger-false-positives-confirmed)) | 2 | 0 | Confirmed Swagger false positives on `/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.RecoveryServices/operations` (`SiteRecovery`) and `/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/{clusterRp}/{clusterResourceName}/{clusterName}/providers/Microsoft.KubernetesConfiguration/operations` (`KubernetesConfiguration`). **Coverage status:** intentionally excluded. **Proposed action:** do not port non-tenant paths. |

**Signed reconciliation (`Swagger - TypeSpec` for this member's tenant check):** `38 - 36 = +2` (`+2` confirmed non-tenant Swagger false positives; `0` unresolved).

## 4. Function-level coverage

| Behavior | Result | Analysis |
| --- | --- | --- |
| Reject custom `GET /providers/{provider}/operations` 200 response missing `name`, `isDataAction`, or `display` fields | Covered | Enforced strictly by requiring `Azure.ResourceManager.CommonTypes.OperationListResult`; verified on 36/36 real ARM projects and [unit tests](../../evidence-details.md#4-discriminating-unit-tests-packagestypespec-azure-resource-managertestrulesuse-standard-operations-responsetestts). |
| Accept canonical `Azure.ResourceManager.Operations` / `CommonTypes.OperationListResult` | Covered | Verified across 404 compliant ARM projects (`0` TypeSpec false positives) and unit tests. |
| Ignore non-tenant scoped paths ending in `/providers/{provider}/operations` | Intentionally excluded | Swagger's unanchored regex falsely matched 2 resource-group/extension paths; TypeSpec anchors to `^/providers/[^/]+/operations$`. |

## NOTES

- **Assessed revision & baseline:** `migrate/use-standard-operations-response` @ `d38fce3a4eba573615eaa2e78bb739c588a8f1f7`, frozen baseline `swagger-arm-20261117-6eeeaa99` (`6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`), `--baseline-policy frozen-reference`.
- **Supporting artifacts:** [Group report](../../migration.md), [evidence-details.md](../../evidence-details.md), [coverage.md](../../runs/run-2/coverage.md).
