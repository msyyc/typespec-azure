# XmsClientName migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-client-generator-core/no-unnecessary-client-name` is assessed against Swagger linter rule [`XmsClientName`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/packages/rulesets/src/spectral/functions/Extensions/xms-client-name.ts).
Original migration linter PR: [Azure/typespec-azure#6261](https://github.com/Azure/typespec-azure/pull/6261).
Rule name and package ownership (`@azure-tools/typespec-client-generator-core`) follow [Azure/typespec-azure#6207](https://github.com/Azure/typespec-azure/issues/6207). To match the original `XmsClientName` validator without expanding scope, the rule checks **model properties and operation parameters (`ModelProperty`) only** (matching `XmsClientName`'s parameter and schema-property scope in `azure-openapi-validator`) and makes zero changes to TCGC core files.

## 2. Coverage

Assessed across all **490 / 490** ARM TypeSpec projects in the pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99` (`Azure/azure-rest-api-specs` commit `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`, `scope: source`, `--baseline-policy frozen-reference`) on exact PR head `434fd2822b87f148c8d4dd351e976739b0c9688a` (`run-07`, sealed `EXIT=0`), with **0 unassessed projects** and **0 default-activation warnings** (the rule is opt-in across `client-sdk`, `data-plane`, and `resource-manager` presets).

Reported diagnostics are individual findings for the original Swagger check and the explicitly activated native TCGC rule. Authored source suppressions are preserved by the native worker; no suppression exclusion occurred in the 490-project run.

| Count | Swagger linter | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics | 0 | 1 |

**Assessed coverage:** All 490 ARM projects were assessed on `434fd2822b87f148c8d4dd351e976739b0c9688a` without compile or worker failures. The Swagger validator `XmsClientName` reports `0` diagnostics on AutoRest-emitted OpenAPI v2 because `@azure-tools/typespec-autorest` omits `x-ms-client-name` whenever the resolved client name matches the wire/source name. The native TCGC rule `no-unnecessary-client-name` reports **1** diagnostic across **1** ARM project (`specification/dns/resource-manager/Microsoft.Network/Dns/back-compatible.tsp:6` — `@@clientName(RecordSetProperties.ARecords, "ARecords");`), verified as a genuine redundant property `@clientName` (**0** false positives across all 490 ARM projects). Data-plane and non-ARM SDK-only specs are outside the frozen ARM Swagger baseline and are covered by native unit tests.

See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ) and [evidence-details.md](./evidence-details.md).

## 3. Why diagnostic counts differ

Diagnostics are compared at the project/source-target level over the 490-project ARM corpus (`scope: source`, explicit activation of `@azure-tools/typespec-client-generator-core/no-unnecessary-client-name`).

| Difference (with evidence) | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | analysis |
| --- | --- | --- | --- |
| AutoRest emitter omits redundant `x-ms-client-name` when `@clientName` matches the property name ([evidence-details.md](./evidence-details.md#real-spec-audit)) | 0 / 0 | 1 | **Intentional native advantage.** `specification/dns/resource-manager/Microsoft.Network/Dns/back-compatible.tsp:6` has `@@clientName(RecordSetProperties.ARecords, "ARecords");`, which AutoRest strips during OpenAPI v2 emission so Swagger sees 0 violations, while the native rule catches the redundant decorator directly in TypeSpec. Keep opt-in in recommended presets. |

**Raw-count reconciliation:** `0 - 1 = -1` (`0` validator excess, `1` native excess across 1 native-only project; `0` unexplained residual). See [runs/run-07/coverage.md](./runs/run-07/coverage.md) and [evidence-details.md](./evidence-details.md).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Model property or operation parameter (`@path`, `@query`, `@header`) `@clientName` / `@@clientName` matching `property.name` (case-sensitive) | Covered | Verified by `no-unnecessary-client-name.test.ts` (14/14 tests) and the 490-project ARM run (`Dns/back-compatible.tsp:6`). Targets the decorator node directly. |
| Real renames and case-only renames (e.g., `@clientName("Foo")` on `foo`) | Allowed (compliant) | Case-sensitive comparison preserves both real renames and case-only renames per `#6207`. |
| `@clientName(exact("foo"))` on `foo` | Allowed (compliant) | Preserves `exact()` marker so emitter casing suppression is unaffected. |
| Language-scoped and unscoped `@clientName` restores over competing renames | Allowed (compliant) | Conservatively retains scoped overrides when another rename exists on the property, and retains unscoped overrides when a competing unscoped/negated rename exists. |
| Properties renamed across API versions (`@renamedFrom`) and decorators copied to differently named ARM `@key` path parameters | Allowed (compliant) | Conservatively retains `@renamedFrom` properties and skips decorators copied from a differently named property (eliminated the `StackHCI` ARM `@key("updateRunName")` false positive). |
| Shared decorator nodes across cloned/spread properties (`Base` / `Derived`) | Covered (with 1 remaining edge-case comment) | Aggregates node safety in `exit()` across visited properties; 1 remaining Checkpoint B comment (`4852226393`) notes decorator-only `@alternateType` template instantiations are not visited by the compiler walker. |
| Non-property targets (models, operations, interfaces, namespaces, enums, unions) | Out of scope (intentional) | Matches `XmsClientName`'s parameter and schema-property scope without expanding to unrelated declarations. |
| Raw `@extension("x-ms-client-name", ...)` in OpenAPI v2 | Covered by existing rule | Already flagged by `@azure-tools/typespec-azure-core/no-openapi` and `@azure-tools/typespec-azure-core/no-openapi-client-extensions`. |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure#6261` head `434fd2822b87f148c8d4dd351e976739b0c9688a` (base `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`); pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99` (`7eebd1aed4f40d8305c29be3ecbf6b4ee4585db2f4b3b1b4fe5c800fac7583d8`, metadata branch `msyyc/azure-rest-api-specs@evidence/shared-swagger-baseline` commit `2c35e1f6a7139768b03234983ad201d8fefa4d0b`, frozen specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`, preserved at `msyyc/azure-rest-api-specs@evidence/shared-swagger-baseline-20261117-source`). Full provenance in [evidence-details.md](./evidence-details.md).
- **Counting evidence:** [runs/run-07/coverage.md](./runs/run-07/coverage.md), [runs/run-07/coverage.json](./runs/run-07/coverage.json), and [runs/run-07/manifest.json](./runs/run-07/manifest.json).
- **Validation:** On `434fd2822b87f148c8d4dd351e976739b0c9688a`: TCGC unit suite `117/117` files (`2250 passed, 2 skipped, 0 failed`), including `14/14` tests in `test/rules/no-unnecessary-client-name.test.ts`; rulesets suite `31/31` passed; `oxlint`, `prettier --check`, `regen-docs`, `chronus verify`, and all GitHub CI checks on `#6261` (including `Azure REST API Specs`) passed.
- **Follow-ups:** PR [Azure/typespec-azure#6261](https://github.com/Azure/typespec-azure/pull/6261) passed Checkpoint A (`6254782586`, 0 comments) and Checkpoint B local readiness review; Checkpoint B Copilot review (`6254862614`) left 1 unresolved edge-case comment (`4852226393`) at the 3/3 repair-cycle cap. Companion suppression PRs are not needed (`Azure REST API Specs` CI passed; rule is opt-in `false` across all presets).
