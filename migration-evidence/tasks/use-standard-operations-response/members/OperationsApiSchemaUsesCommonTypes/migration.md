# OperationsApiSchemaUsesCommonTypes migration

## 1. Scope

- **TypeSpec linter:** `@azure-tools/typespec-azure-resource-manager/use-standard-operations-response`
- **Original Swagger linter:** [`OperationsApiSchemaUsesCommonTypes`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/operations-api-schema-uses-common-types.md) ([implementation](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/packages/rulesets/src/spectral/az-arm.ts#L1071-L1085))
- **Group report:** [Group migration report](../../migration.md)

## 2. Coverage

Assessed across all **490 / 490** ARM TypeSpec projects in the frozen shared Swagger baseline (`swagger-arm-20261117-6eeeaa99`; `0` failed or unassessed projects; `0` diagnostics under default project configuration).

| Count | Swagger linter | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics | 88 | 86 |

**Analysis:** **Assessed coverage:** Every in-scope tenant `GET /providers/{provider}/operations` violation reported by `OperationsApiSchemaUsesCommonTypes` (**86 / 86**, 100.0% across 86 projects) is caught by `@azure-tools/typespec-azure-resource-manager/use-standard-operations-response`, with **0** TypeSpec-only false positives across all 490 ARM projects. The 2 remaining Swagger diagnostics are confirmed non-tenant false positives from Swagger's unanchored path regex; see [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics for the same check | Analysis |
| --- | ---: | ---: | --- |
| Non-tenant scoped paths matched by Swagger's unanchored regex ([details](../../evidence-details.md#3-non-tenant-swagger-false-positives-confirmed)) | 2 | 0 | Confirmed Swagger false positives on `/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.RecoveryServices/operations` (`SiteRecovery`) and `/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/{clusterRp}/{clusterResourceName}/{clusterName}/providers/Microsoft.KubernetesConfiguration/operations` (`KubernetesConfiguration`). **Coverage status:** intentionally excluded. **Proposed action:** do not port non-tenant paths. |

**Signed reconciliation (`Swagger - TypeSpec`):** `88 - 86 = +2` (`+2` confirmed non-tenant Swagger false positives; `0` unresolved).

## 4. Function-level coverage

| Behavior | Result | Analysis |
| --- | --- | --- |
| Reject non-common-types `OperationListResult` on `GET /providers/{provider}/operations` (including shape-compatible custom models, copies, spreads, and same-named user models) | Covered | Verified on 86/86 real ARM projects (including 50 projects whose custom models passed `OperationsApiResponseSchema`) and [unit tests](../../evidence-details.md#4-discriminating-unit-tests-packagestypespec-azure-resource-managertestrulesuse-standard-operations-responsetestts). |
| Accept canonical `Azure.ResourceManager.CommonTypes.OperationListResult` (via `Azure.ResourceManager.Operations`, `Legacy.Operations`, aliases, explicit `@body` wrappers, or direct returns) | Covered | Verified across 404 compliant ARM projects (`0` TypeSpec false positives) and unit tests. |
| Reject missing `200` response, empty `200` body, mixed `200` unions, and `HttpStatusCodeRange` containing `200` with custom body | Covered | Verified via discriminating unit tests using `containsStatusCode(response.statusCodes, 200)`. |
| Ignore non-GET verbs and non-tenant scoped paths ending in `/providers/{provider}/operations` | Intentionally excluded | Anchoring to `^/providers/[^/]+/operations$` avoids the 2 confirmed Swagger false positives on resource-group/extension paths. |

## NOTES

- **Assessed revision & baseline:** `migrate/use-standard-operations-response` @ `d38fce3a4eba573615eaa2e78bb739c588a8f1f7`, frozen baseline `swagger-arm-20261117-6eeeaa99` (`6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`), `--baseline-policy frozen-reference`.
- **Supporting artifacts:** [Group report](../../migration.md), [evidence-details.md](../../evidence-details.md), [coverage.md](../../runs/run-2/coverage.md).
