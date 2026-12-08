# RepeatedPathInfo migration

## 1. Scope

- **TypeSpec linter:** `@azure-tools/typespec-azure-resource-manager/no-repeated-path-info`
- **Original Swagger linter:** [`RepeatedPathInfo`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/repeated-path-info.md)
- **Original migration linter PR:** [Azure/typespec-azure#5526](https://github.com/Azure/typespec-azure/pull/5526)

## 2. Coverage

Assessed across all **490 / 490** ARM TypeSpec projects in the frozen shared Swagger baseline (`swagger-arm-20261117-6eeeaa99`; `0` failed or unassessed projects; `0` diagnostics under default project configuration because the rule is enabled in ARM `all` and disabled in `@azure-tools/typespec-azure-rulesets/resource-manager`).

| Count | Swagger linter | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics | 59 | 61 |

**Analysis:** **Assessed coverage:** **100.0% (23 / 23)** Swagger project overlap (`0` Swagger-only projects) with **22 / 23** projects matching 1:1 in exact raw diagnostic count (`59` Swagger vs. `59` matching TypeSpec). The only difference is **2** additional TypeSpec diagnostics (`ConfidentialLedger` `appName` and `DocumentDB` `jobName`), where TypeSpec catches path-parameter repetition in request body models that Swagger does not flag. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

| Difference (with evidence) | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | Analysis |
| --- | --- | ---: | --- |
| Additional TypeSpec detections (`ConfidentialLedger` `appName`, `DocumentDB` `jobName`) ([details](evidence-details.md#1-additional-typespec-detections)) | 0 / 0 | 2 | `ConfidentialLedger` (`models.tsp:449`, `appName`) and `DocumentDB` (`models.tsp:5908`, `jobName`) declare request-body properties repeating a path parameter name on operations not matched by Swagger's `RepeatedPathInfo` path/body heuristic. **Coverage status:** stricter native semantic coverage. **Proposed action:** none (retain native check; suppress in specs if back-compat required). |

**Signed reconciliation (`Swagger - TypeSpec`):** `59 - 61 = -2` = `-1` (`ConfidentialLedger` `appName`) `- 1` (`DocumentDB` `jobName`) `+ 0` (unresolved).

## 4. Function-level coverage

| Behavior | Result | Analysis |
| --- | --- | --- |
| Detect request body properties repeating path parameter names (e.g., `subscriptionId`, `resourceGroupName`, resource name parameters) | Covered | Matches 59 / 59 Swagger findings across 23 / 23 projects (22 exact 1:1 project matches) plus 2 additional native detections. |
| Exclude read-only / visibility-excluded properties and non-repeating body schemas | Covered | Verified across 466 compliant ARM projects and unit tests in `no-repeated-path-info.test.ts`. |

## NOTES

- **Assessed revision & baseline:** `Azure/typespec-azure` `main` @ `216ccf8e69c96faa956791399edc4fe648bd70d9` (`core` @ `c2b1bf62972de761df5aefe4337d611dc5e25c34`, merged rule PR [#5526](https://github.com/Azure/typespec-azure/pull/5526)), pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99` (`msyyc/azure-rest-api-specs` `evidence/shared-swagger-baseline` @ `2c35e1f6a7139768b03234983ad201d8fefa4d0b`, specs commit `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`), `--baseline-policy frozen-reference`.
- **Supporting evidence:** [evidence-details.md](evidence-details.md), [coverage.md](runs/run-1/coverage.md), [coverage.json](runs/run-1/coverage.json), [manifest.json](runs/run-1/manifest.json).
