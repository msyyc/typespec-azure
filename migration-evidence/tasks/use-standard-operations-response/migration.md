# OperationsApiResponseSchema + OperationsApiSchemaUsesCommonTypes migration

## 1. Scope

- **TypeSpec linter:** `@azure-tools/typespec-azure-resource-manager/use-standard-operations-response` (approved in [Azure/typespec-azure#6207](https://github.com/Azure/typespec-azure/issues/6207))
- **Original Swagger linters:**
  - [`OperationsApiResponseSchema`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/operations-api-response-schema.md) ([implementation](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/packages/rulesets/src/spectral/functions/operations-api-schema.ts)) — [member report](members/OperationsApiResponseSchema/migration.md)
  - [`OperationsApiSchemaUsesCommonTypes`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/operations-api-schema-uses-common-types.md) ([implementation](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/packages/rulesets/src/spectral/az-arm.ts#L1071-L1085)) — [member report](members/OperationsApiSchemaUsesCommonTypes/migration.md)

## 2. Coverage

Assessed across all **490 / 490** ARM TypeSpec projects in the frozen shared Swagger baseline (`swagger-arm-20261117-6eeeaa99`; `0` failed or unassessed projects; `0` diagnostics under default project configuration because the rule is enabled in ARM `all` and disabled in `@azure-tools/typespec-azure-rulesets/resource-manager`).

| Count | Swagger linter | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics | 126 | 86 |

**Analysis:** **Assessed coverage:** Across all 490 real ARM projects, `@azure-tools/typespec-azure-resource-manager/use-standard-operations-response` matches **100.0%** of valid tenant-level `GET /providers/{provider}/operations` findings for both members (**36 / 36** for `OperationsApiResponseSchema` and **86 / 86** for `OperationsApiSchemaUsesCommonTypes`), with **0** TypeSpec false positives (`nativeExcess = 0`). The raw Swagger total (`126` = `38` + `88`) exceeds the TypeSpec total (`86`) by `40` strictly because `36` tenant endpoints trigger both Swagger rules simultaneously (`+36`) and `2` non-tenant scoped paths trigger both Swagger rules via Swagger's unanchored path regex (`+4`). See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

| Difference (with evidence) | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | Analysis |
| --- | --- | ---: | --- |
| Cross-validator overlap on the same tenant `GET /providers/{provider}/operations` endpoint ([details](evidence-details.md#2-exact-reconciliation-of-all-126-raw-swagger-diagnostics-vs-86-typespec-diagnostics)) | 72 / 36 | 36 | Grouped by unique `(project, path)`. In 36 projects, a custom response model missing required fields fails both `OperationsApiResponseSchema` (`schema`) and `OperationsApiSchemaUsesCommonTypes` (`schema.$ref`). The merged TypeSpec rule reports one diagnostic per operation. **Coverage status:** covered. **Proposed action:** none (expected many-to-one consolidation). |
| Non-tenant scoped paths matched by Swagger's unanchored regex ([details](evidence-details.md#3-non-tenant-swagger-false-positives-confirmed)) | 4 / 2 | 0 | Grouped by unique `(project, path)`. `SiteRecovery` (`2` raw -> `0` TypeSpec) and `KubernetesConfiguration` (`2` scoped raw -> `0` TypeSpec; its separate tenant path is matched 1:1) match `/\/providers\/\w+\.\w+\/operations$/i` despite being scoped under `/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/...`. **Coverage status:** intentionally excluded Swagger false positives. **Proposed action:** do not port non-tenant paths. |

**Signed reconciliation (`Swagger - TypeSpec`):** `126 - 86 = +40` = `+36` (two Swagger rules firing on the same 36 tenant endpoints) `+ 4` (both Swagger rules firing on 2 non-tenant scoped paths) `+ 0` (unresolved).

## 4. Function-level coverage

| Behavior | Result | Analysis |
| --- | --- | --- |
| Require canonical `Azure.ResourceManager.CommonTypes.OperationListResult` on `GET /providers/{provider}/operations` (covers both `OperationsApiSchemaUsesCommonTypes` and `OperationsApiResponseSchema`) | Covered | Verified across 86/86 violating tenant ARM projects (36 failing both rules + 50 failing common-types only) and [discriminating unit tests](evidence-details.md#4-discriminating-unit-tests-packagestypespec-azure-resource-managertestrulesuse-standard-operations-responsetestts). |
| Accept standard `Azure.ResourceManager.Operations`, `Legacy.Operations<ArmResponse<CommonTypes.OperationListResult>>`, aliases, explicit `@body` wrappers, and direct returns | Covered | Verified across 404 compliant ARM projects (`0` TypeSpec false positives) and unit tests. |
| Report inherited `Legacy.Operations` diagnostics on the user's `interface Operations` | Covered | Resolves library-defined `list` operation to the user project's interface target via `getLocationContext`. |
| Handle `200` status code literals, `HttpStatusCodeRange` containing `200`, unions, missing `200`, empty bodies, `@sharedRoute`, and case-insensitive paths | Covered | Verified via focused unit tests using `containsStatusCode(response.statusCodes, 200)`. |
| Exclude non-GET verbs and non-tenant scoped `/subscriptions/.../providers/{provider}/operations` paths | Intentionally excluded | Anchors to `^/providers/[^/]+/operations$`, avoiding the 2 confirmed Swagger false positives. |

## NOTES

- **Assessed revision & baseline:** `migrate/use-standard-operations-response` @ `d38fce3a4eba573615eaa2e78bb739c588a8f1f7` (`core` @ `c2b1bf62972de761df5aefe4337d611dc5e25c34`), pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99` (`msyyc/azure-rest-api-specs` `evidence/shared-swagger-baseline` @ `2c35e1f6a7139768b03234983ad201d8fefa4d0b`, specs commit `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`), `--baseline-policy frozen-reference`.
- **Member notes & supporting evidence:** [OperationsApiResponseSchema](members/OperationsApiResponseSchema/migration.md), [OperationsApiSchemaUsesCommonTypes](members/OperationsApiSchemaUsesCommonTypes/migration.md), [evidence-details.md](evidence-details.md), [coverage.md](runs/run-2/coverage.md), [coverage.json](runs/run-2/coverage.json), [manifest.json](runs/run-2/manifest.json).
