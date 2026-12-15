# ParametersSchemaAsTypeObject migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/use-model-request-body` is assessed against Swagger linter rule [`ParametersSchemaAsTypeObject`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/parameters-schema-as-type-object.md).
Original migration linter PR: [Azure/typespec-azure#5361](https://github.com/Azure/typespec-azure/pull/5361).

## 2. Coverage

Assessed across all **490 / 490** frozen ARM TypeSpec projects in the shared Swagger baseline (`swagger-arm-20261117-6eeeaa99`; `0` failed or unassessed projects; rule **enabled by default** in `@azure-tools/typespec-azure-rulesets/resource-manager`).
Reported diagnostics are individual source-mode occurrences with **exhaustive pre-suppression capture across all 490 compiled programs**: **`43` TypeSpec linter diagnostics (`0` configured + `43` captured suppressed across `15` projects)** versus **`18` raw Swagger linter diagnostics (`18` file-independent across `9` projects)**.

| Count | Swagger linter | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics | 18 | 43 |

**Analysis:** **Assessed coverage:** `@azure-tools/typespec-azure-resource-manager/use-model-request-body` covers **100.0% (9 / 9)** of Swagger-firing ARM projects (`0` Swagger-only projects, **481 / 490** exact equal-count projects). All `43` TypeSpec findings are explicitly `#suppress`ed in the frozen specs commit (confirming active enforcement in `resource-manager`). TypeSpec reports `25` additional diagnostics (`6` TypeSpec-only projects contributing `22` findings + `3` overlapping projects contributing `3` findings) because it enforces plain-model request bodies at the TypeSpec semantic level (catching `Record<T>`/dictionary, scalar, union, or array request bodies and older-version/client declarations that Swagger's `type: object` check allows or omits). See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Both columns retain section 2's inclusion and exhaustive pre-suppression policy (`0` configured + `43` captured suppressed TypeSpec diagnostics). No Swagger grouping is needed because all `18` Swagger occurrences are file-independent (`18 / 18`).

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| Six TypeSpec-only projects with non-plain-model request bodies (`OffAzure`, `DataFactory`, `Network`, `DeveloperHub`, `ResourceConnector`, `deployments`) ([details](evidence-details.md#differing-projects)) | 0 | 22 | TypeSpec flags non-plain-model request bodies (such as `Record<unknown>` dictionaries, arrays, scalars, or unprojected source operations) that emit `type: object` or are absent from latest-version Swagger (`-22`: `OffAzure` `-12`, `DataFactory` `-5`, `Network` `-2`, `DeveloperHub` `-1`, `ResourceConnector` `-1`, `deployments` `-1`). **Coverage status:** stricter TypeSpec semantic check. **Proposed action:** retain check (existing APIs already suppressed in specs). |
| Three overlapping projects with one extra TypeSpec finding each (`Automation`, `HDInsight`, `MachineLearningServices`) ([details](evidence-details.md#differing-projects)) | 6 | 9 | All `6` Swagger findings are matched, plus `1` additional TypeSpec finding in each project (`-3`) from stricter plain-model / source-scope checks. **Coverage status:** covered with stricter TypeSpec policy. **Proposed action:** none. |

**Raw-count reconciliation:** `18 - 43 = -25 = (-22 6 TypeSpec-only projects) + (-3 3 overlapping TypeSpec-higher projects) + 0` (unresolved). The remaining `12` Swagger and `12` TypeSpec diagnostics match 1-for-1 across 6 other firing projects (`481 / 490` equal-count projects).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Require ARM HTTP request bodies to use plain named models (rejecting scalars, arrays, `Record<T>`, and non-model unions) | Covered | Matches **9 / 9** Swagger-firing projects plus `25` stricter TypeSpec findings (all `43` captured pre-suppression) and unit tests in `use-model-request-body.test.ts`. |
| Accept plain model request bodies, bodyless operations, and binary/file payloads where permitted | Compliant | Verified across `475` zero-finding ARM projects and unit tests. |
| Default activation and authored `#suppress` directives | Covered | Enabled in `resource-manager`; all `43` findings are captured pre-suppression and honored in configured runs. |

## NOTES

- **Inputs:** Fresh 490-project pre-suppression run at `Azure/typespec-azure` `main` @ `216ccf8e69c96faa956791399edc4fe648bd70d9` (`core` @ `c2b1bf62972de761df5aefe4337d611dc5e25c34`, rule unchanged since PR [#5361](https://github.com/Azure/typespec-azure/pull/5361)), shared Swagger baseline `swagger-arm-20261117-6eeeaa99` (`msyyc/azure-rest-api-specs` `evidence/shared-swagger-baseline` @ `2c35e1f6a7139768b03234983ad201d8fefa4d0b`, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`), `--baseline-policy frozen-reference`, `target-only` + pre-suppression observer.
- **Counting evidence:** [evidence-details.md](evidence-details.md), [coverage.md](runs/run-1/coverage.md), [coverage.json](runs/run-1/coverage.json), [manifest.json](runs/run-1/manifest.json).
- **Validation:** Rule implementation and unit tests (`use-model-request-body.test.ts`) merged in PR [#5361](https://github.com/Azure/typespec-azure/pull/5361); 490/490 frozen ARM projects compiled with 0 failures in [manifest.json](runs/run-1/manifest.json).
