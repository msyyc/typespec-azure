# Supporting Evidence: `OperationsApiResponseSchema` + `OperationsApiSchemaUsesCommonTypes` -> `@azure-tools/typespec-azure-resource-manager/use-standard-operations-response`

## 1. Assessed Revision and Pinned Baseline

- **Candidate repository:** `Azure/typespec-azure`
- **Candidate branch / commit:** `migrate/use-standard-operations-response` @ `d38fce3a4eba573615eaa2e78bb739c588a8f1f7`
- **Core submodule commit:** `c2b1bf62972de761df5aefe4337d611dc5e25c34`
- **Shared Swagger baseline ID:** `swagger-arm-20261117-6eeeaa99`
- **Baseline metadata commit:** `msyyc/azure-rest-api-specs` (`evidence/shared-swagger-baseline`) @ `2c35e1f6a7139768b03234983ad201d8fefa4d0b`
- **Frozen specs source commit:** `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc` (490 ARM projects, 0 compile/validation failures)
- **Baseline reuse policy:** `--baseline-policy frozen-reference`
- **Upstream Swagger validator reference:** `Azure/azure-openapi-validator@405e6f094fa8280e05af23327845f6202a8edc65`
  - `OperationsApiResponseSchema`: `packages/rulesets/src/spectral/functions/operations-api-schema.ts`, `docs/operations-api-response-schema.md`
  - `OperationsApiSchemaUsesCommonTypes`: `packages/rulesets/src/spectral/az-arm.ts` (L1071-L1085), `docs/operations-api-schema-uses-common-types.md`
- **Run artifacts:** [manifest.json](runs/run-2/manifest.json), [coverage.json](runs/run-2/coverage.json), [coverage.md](runs/run-2/coverage.md), [baseline.json](runs/run-2/baseline.json)

## 2. Exact Reconciliation of All 126 Raw Swagger Diagnostics vs 86 TypeSpec Diagnostics

| Category | Projects | Raw Swagger diagnostics | TypeSpec diagnostics | Raw difference (Swagger - TypeSpec) | Cause & disposition |
| --- | ---: | ---: | ---: | ---: | --- |
| Tenant `GET /providers/{provider}/operations` failing `OperationsApiSchemaUsesCommonTypes` only | 50 | 50 | 50 | 0 | Exact 1:1 match (tenant operations endpoints using custom/non-common-types models whose shape passes `OperationsApiResponseSchema`). |
| Tenant `GET /providers/{provider}/operations` failing BOTH `OperationsApiResponseSchema` and `OperationsApiSchemaUsesCommonTypes` | 36 | 72 | 36 | +36 | Same tenant operations endpoint violates both Swagger rules (`schema` and `schema.$ref`); merged TypeSpec rule reports one diagnostic per operation. |
| Non-tenant scoped path in `SiteRecovery` (`GET /subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.RecoveryServices/operations`) | 1 | 2 | 0 | +2 | Confirmed Swagger false positive from unanchored regex `/\/providers\/\w+\.\w+\/operations$/i`. Not ported; tenant-level anchor `/^\/providers\/[^/]+\/operations$/i` intentionally excludes scoped paths. |
| Non-tenant scoped path in `KubernetesConfiguration` (`GET /subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/{clusterRp}/{clusterResourceName}/{clusterName}/providers/Microsoft.KubernetesConfiguration/operations`) | 1 (also in tenant set above) | 2 | 0 | +2 | Confirmed Swagger false positive from the same unanchored regex. Note: `KubernetesConfiguration` also has a tenant `GET /providers/Microsoft.KubernetesConfiguration/operations` endpoint counted in the first row (`3` raw Swagger total vs `1` TypeSpec). |
| **Total** | **87 Swagger / 86 TypeSpec** | **126** | **86** | **+40** | **0 unexplained findings; 0 TypeSpec false positives (`nativeExcess = 0`).** |

## 3. Non-Tenant Swagger False Positives (Confirmed)

1. `specification/recoveryservicessiterecovery/resource-manager/Microsoft.RecoveryServices/SiteRecovery`
   - `OperationsApiResponseSchema`: `['paths', '/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.RecoveryServices/operations', 'get', 'responses', '200', 'schema']`
   - `OperationsApiSchemaUsesCommonTypes`: `['paths', '/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.RecoveryServices/operations', 'get', 'responses', '200', 'schema', '$ref']`
2. `specification/kubernetesconfiguration/resource-manager/Microsoft.KubernetesConfiguration/operations`
   - `OperationsApiResponseSchema`: `['paths', '/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/{clusterRp}/{clusterResourceName}/{clusterName}/providers/Microsoft.KubernetesConfiguration/operations', 'get', 'responses', '200', 'schema']`
   - `OperationsApiSchemaUsesCommonTypes`: `['paths', '/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/{clusterRp}/{clusterResourceName}/{clusterName}/providers/Microsoft.KubernetesConfiguration/operations', 'get', 'responses', '200', 'schema', '$ref']`

## 4. Discriminating Unit Tests (`packages/typespec-azure-resource-manager/test/rules/use-standard-operations-response.test.ts`)

- Standard `interface Operations extends Azure.ResourceManager.Operations {}` -> valid.
- `Azure.ResourceManager.Legacy.Operations<ArmResponse<CommonTypes.OperationListResult>>` -> valid.
- Transparent alias, explicit `@body` wrapper with HTTP headers, and direct `CommonTypes.OperationListResult | ErrorResponse` return -> valid.
- Custom model with matching `value`/`name`/`isDataAction`/`display` shape (discriminates `OperationsApiSchemaUsesCommonTypes` without `OperationsApiResponseSchema`) -> 1 diagnostic.
- Custom model missing `isDataAction`/`display` (matches doc `Incorrect` example; triggers both Swagger rules) -> 1 diagnostic.
- Copies (`model Copy is CommonTypes.OperationListResult`), spreads (`{ ...CommonTypes.OperationListResult }`), and same-named `OperationListResult` in user namespace -> 1 diagnostic each.
- Missing `200` response (`NoContentResponse`), empty `200` body, mixed `200` union (`OperationListResult | CustomResult`), and `200..299` `HttpStatusCodeRange` with custom body -> 1 diagnostic each.
- Case-insensitive `/Providers/Microsoft.Contoso.Sub/Operations` and `@sharedRoute` on `/providers/Microsoft.Contoso/operations` -> checked accurately.
- Non-GET verbs (`@post`) and non-tenant / differently shaped paths (`/subscriptions/.../resourceGroups/.../providers/Microsoft.Contoso/operations`, `/providers/Microsoft.Contoso/locations/{location}/operations`, `/providers/Microsoft.Contoso/operations/{operationId}`, `/providers/Microsoft.Contoso/operations/status`, `/providers/Microsoft.Contoso/otherOperations`, `/operations`) -> valid.

## 5. Reproduction Command

```powershell
node --import tsx/esm test\harness\native-coverage.ts `
  --candidate-repo <candidate-repo> `
  --specs-repo <specs-repo> `
  --tgz-dir <tgz-dir> `
  --validator-rule OperationsApiResponseSchema `
  --validator-rule OperationsApiSchemaUsesCommonTypes `
  --tsp-rule @azure-tools/typespec-azure-resource-manager/use-standard-operations-response `
  --scope source `
  --baseline-run <baseline-run> `
  --baseline-policy frozen-reference `
  --output <run-output> `
  --concurrency 4
```
