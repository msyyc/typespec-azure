# XmsClientName migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-client-generator-core/no-unnecessary-client-name` is assessed against Swagger linter rule [`XmsClientName`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/packages/rulesets/src/spectral/functions/Extensions/xms-client-name.ts).
Rule name, package ownership (`@azure-tools/typespec-client-generator-core`), and semantics follow the approved design in [Azure/typespec-azure#6207](https://github.com/Azure/typespec-azure/issues/6207).

## 2. Coverage

Assessed across all **490 / 490** ARM TypeSpec projects in the pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99` (`Azure/azure-rest-api-specs` commit `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`, `scope: source`, `--baseline-policy frozen-reference`), with **0 unassessed projects** and **0 default-activation warnings** (the rule is opt-in across `client-sdk`, `data-plane`, and `resource-manager` presets).

Reported diagnostics are individual findings for the original Swagger check and the explicitly activated native TCGC rule. Authored source suppressions are preserved by the native worker; no suppression exclusion occurred in the 490-project run.

| Count | Swagger linter | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics | 0 | 118 |

**Assessed coverage:** All 490 ARM projects were assessed without compile or worker failures. The Swagger validator `XmsClientName` reports `0` diagnostics on AutoRest-emitted OpenAPI v2 because `@azure-tools/typespec-autorest` omits `x-ms-client-name` whenever the resolved client name equals the wire/source name and does not emit `x-ms-client-name` on operations, models, enums, or unions. The native TCGC rule `no-unnecessary-client-name` reports **118** diagnostics across **28** ARM projects; source inspection of all 118 findings confirmed **118 / 118** genuine redundant `@clientName` / `@@clientName` decorators (1 direct `@clientName` and 117 `@@clientName` augmentations, 0 false positives). Data-plane and non-ARM SDK-only specs are outside the frozen ARM Swagger baseline and are covered by native unit tests.

See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ) and [evidence-details.md](./evidence-details.md).

## 3. Why diagnostic counts differ

Diagnostics are compared at the project/source-target level over the 490-project ARM corpus (`scope: source`, explicit activation of `@azure-tools/typespec-client-generator-core/no-unnecessary-client-name`).

| Difference (with evidence) | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | analysis |
| --- | --- | --- | --- |
| AutoRest emitter omits redundant `x-ms-client-name` and does not emit `x-ms-client-name` on operations/models/enums/unions ([evidence-details.md](./evidence-details.md#real-spec-audit)) | 0 / 0 | 118 | **Intentional native advantage.** All 118 native findings across 28 projects are verified redundant `@clientName` (1) or `@@clientName` (117) decorators in authored TypeSpec (`back-compatible.tsp`, `client.tsp`, `MongoCluster.tsp`). No Swagger-only gap exists; keep opt-in in recommended presets so existing specs are not broken. |

**Raw-count reconciliation:** `0 - 118 = -118` (`0` validator excess, `118` native excess across 28 native-only projects; `0` unexplained residual). See [runs/run-03/coverage.md](./runs/run-03/coverage.md) and [evidence-details.md](./evidence-details.md).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Property or operation parameter `@clientName` matching existing name (exact case-sensitive) | Covered | Verified by unit tests (`no-unnecessary-client-name.test.ts`) and 118 real-spec findings. Targets the `@clientName` / `@@clientName` decorator node directly. |
| Model, operation, interface, namespace, enum, enum member, union, union variant, scalar `@clientName` matching existing name | Covered | Verified across all 9 entity kinds in unit tests and real-spec `@@clientName` / `@clientName` findings. |
| Real renames and case-only renames (e.g., `@clientName("Foo")` on `foo`) | Allowed (compliant) | Case-sensitive comparison preserves both real renames and case-only renames per `#6207`. |
| `@clientName(exact("foo"))` on `foo` | Allowed (compliant) | Preserves `exact()` marker because removing it changes `isExactClientName` and emitter casing behavior. |
| Language-scoped `@clientName` restoring original name over unscoped/broader `@clientName` | Allowed (compliant) | Simulates TCGC `setScopedDecoratorData` / `getScopedDecoratorData` across all mentioned scopes plus an unmentioned sentinel scope; allows restoring overrides in either decorator order and flags only shadowed duplicates. |
| Standalone language-scoped or options-bag `@clientName("foo", "python")` / `#{ scope: "csharp" }` / `"!java"` | Covered | Reported when removing the decorator leaves every language's generated SDK name unchanged. |
| `@friendlyName` (including `{name}` format referencing a `@clientName`-renamed source) and `@client({ name })` interaction | Covered | Mirrors TCGC `getClientFriendlyName` and `createSdkClientType` fallback precedence so removing `@clientName` is checked against the true generated SDK name. |
| Raw `@extension("x-ms-client-name", ...)` in OpenAPI v2 | Covered by existing rule | Non-canonical raw OpenAPI extensions are already flagged by `@azure-tools/typespec-azure-core/no-openapi` and `@azure-tools/typespec-azure-core/no-openapi-client-extensions`. |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` commit `707c37089313fb782fa6ee83db5016fa92f44566 (tested source snapshot 75d8b26f288b82bdb501ec1bc037faaa6684393f)` (core `c2b1bf62972de761df5aefe4337d611dc5e25c34`); pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99` (`7eebd1aed4f40d8305c29be3ecbf6b4ee4585db2f4b3b1b4fe5c800fac7583d8`, metadata branch `msyyc/azure-rest-api-specs@evidence/shared-swagger-baseline` commit `2c35e1f6a7139768b03234983ad201d8fefa4d0b`, frozen specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`, preserved at `msyyc/azure-rest-api-specs@evidence/shared-swagger-baseline-20261117-source`). Full provenance in [evidence-details.md](./evidence-details.md).
- **Counting evidence:** [runs/run-03/coverage.md](./runs/run-03/coverage.md), [runs/run-03/coverage.json](./runs/run-03/coverage.json), and [runs/run-03/manifest.json](./runs/run-03/manifest.json).
- **Validation:** TCGC unit suite `117/117` files (`2256 passed, 2 skipped, 0 failed`), including `20/20` tests in `test/rules/no-unnecessary-client-name.test.ts`; rulesets suite `31/31` passed; `oxlint`, `prettier --check`, `regen-docs`, `chronus verify`, and early + pre-publication independent local reviews passed cleanly.
- **Follow-ups:** Native PR URL and Checkpoint A/B review receipts will be recorded upon publication.
