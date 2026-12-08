# SubscriptionsAndResourceGroupCasing migration

## 1. Scope

- **TypeSpec linter:** `@azure-tools/typespec-azure-resource-manager/scope-path-segment-casing`
- **Original Swagger linter:** [`SubscriptionsAndResourceGroupCasing`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/subscriptions-and-resource-group-casing.md)
- **Original migration linter PR:** [Azure/typespec-azure#5681](https://github.com/Azure/typespec-azure/pull/5681)

## 2. Coverage

Assessed across all **490 / 490** ARM TypeSpec projects in the frozen shared Swagger baseline (`swagger-arm-20261117-6eeeaa99`; `0` failed or unassessed projects; `0` diagnostics under default project configuration because the rule is enabled in ARM `all` and disabled in `@azure-tools/typespec-azure-rulesets/resource-manager`).

| Count | Swagger linter | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics | 34 | 49 |

**Analysis:** **Assessed coverage:** **100.0% (7 / 7)** exact project overlap (`0` Swagger-only projects, `0` TypeSpec-only projects) across all 490 ARM projects. Every path flagged by Swagger (`34` unique paths) is flagged by TypeSpec. The `15` additional TypeSpec diagnostics come strictly from per-operation reporting on paths that define multiple HTTP verbs (GET/PUT/DELETE/PATCH on the same `/resourcegroups/` path), whereas Swagger validates each `$.paths` key once. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

| Difference (with evidence) | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | Analysis |
| --- | --- | ---: | --- |
| Per-path (Swagger) vs. per-operation (TypeSpec) reporting on multi-verb paths ([details](evidence-details.md#1-per-path-vs-per-operation-multiplicity)) | 22 / 22 | 37 | Across 4 projects (`resources`: 7 paths -> 15 ops, `-8`; `deploymentScripts`: 4 paths -> 7 ops, `-3`; `deployments`: 8 paths -> 11 ops, `-3`; `SerialConsole`: 3 paths -> 4 ops, `-1`), Swagger reports once per `$.paths` key while TypeSpec reports once per HTTP operation sharing that path. The other 3 projects (`Maintenance` 7, `PolicyInsightsApi` 3, `AlertRulesIncidentsApi` 2) match 1:1. **Coverage status:** covered. **Proposed action:** none (expected source-operation vs. emitted-path granularity). |

**Signed reconciliation (`Swagger - TypeSpec`):** `34 - 49 = -15` = `-15` (per-operation vs. per-path multiplicity across 4 projects: `resources` `-8`, `deploymentScripts` `-3`, `deployments` `-3`, `SerialConsole` `-1`) `+ 0` (unresolved).

## 4. Function-level coverage

| Behavior | Result | Analysis |
| --- | --- | --- |
| Require exact lower-camel-case `subscriptions` and `resourceGroups` path segments | Covered | Matches 7 / 7 violating ARM projects and 483 / 483 compliant ARM projects (`0` false positives). |
| Report each violating HTTP operation with expected segment casing | Covered | Verified across all 49 diagnostics and unit tests in `scope-path-segment-casing.test.ts`. |

## NOTES

- **Assessed revision & baseline:** `Azure/typespec-azure` `main` @ `216ccf8e69c96faa956791399edc4fe648bd70d9` (`core` @ `c2b1bf62972de761df5aefe4337d611dc5e25c34`, merged rule PR [#5681](https://github.com/Azure/typespec-azure/pull/5681)), pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99` (`msyyc/azure-rest-api-specs` `evidence/shared-swagger-baseline` @ `2c35e1f6a7139768b03234983ad201d8fefa4d0b`, specs commit `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`), `--baseline-policy frozen-reference`.
- **Supporting evidence:** [evidence-details.md](evidence-details.md), [coverage.md](runs/run-1/coverage.md), [coverage.json](runs/run-1/coverage.json), [manifest.json](runs/run-1/manifest.json).
