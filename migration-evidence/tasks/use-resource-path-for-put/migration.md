# EvenSegmentedPathForPutOperation migration

## 1. Scope

- **TypeSpec linter:** `@azure-tools/typespec-azure-resource-manager/use-resource-path-for-put`
- **Original Swagger linter:** [`EvenSegmentedPathForPutOperation`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/even-segmented-path-for-put-operation.md)
- **Original migration linter PR:** [Azure/typespec-azure#5550](https://github.com/Azure/typespec-azure/pull/5550)

## 2. Coverage

Assessed across all **490 / 490** ARM TypeSpec projects in the frozen shared Swagger baseline (`swagger-arm-20261117-6eeeaa99`; `0` failed or unassessed projects; `0` diagnostics under default project configuration because the rule is enabled in ARM `all` and disabled in `@azure-tools/typespec-azure-rulesets/resource-manager`).

| Count | Swagger linter | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics | 95 | 93 |

**Analysis:** **Assessed coverage:** **100.0% (23 / 23)** Swagger project overlap (`0` Swagger-only projects), with **22 / 23** projects matching 1:1 in exact raw diagnostic count (`86` Swagger vs. `86` TypeSpec). The sole Swagger-higher project is `Network` (`9` raw Swagger across 9 emitted files for the exact same `1` path -> `1` TypeSpec diagnostic, `+8`). TypeSpec additionally flags `6` PUT paths across `4` native-only projects (`Search` 3, `ManagementGroups` 1, `PostgreSql` 1, `policy` 1) that Swagger's segment-parity regex misses. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

| Difference (with evidence) | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | Analysis |
| --- | --- | ---: | --- |
| Multi-file Swagger emission of 1 PUT path in `Network` ([details](evidence-details.md#1-network-multi-file-swagger-emission)) | 9 / 1 | 1 | Grouped by unique `(project, path)`. `/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Network/connections/{virtualNetworkGatewayConnectionName}/sharedkey` is emitted into 9 separate Swagger files (`9` raw Swagger -> `1` TypeSpec source operation). **Coverage status:** covered. **Proposed action:** none (expected source vs. emitted-file multiplicity). |
| Additional TypeSpec detections in 4 native-only projects ([details](evidence-details.md#2-native-only-projects)) | 0 / 0 | 6 | `Search` (`3`), `ManagementGroups` (`1`, `/{extensionProvider}/{groupId}/{subscriptionId}`), `PostgreSql` (`1`), and `policy` (`1`, `/{policyAssignmentId}`) declare non-resource PUT paths that pass Swagger's raw even-segment-count check or custom scope path handling but violate ARM's `/{resourceType}/{resourceName}` PUT path rule. **Coverage status:** stricter native semantic check. **Proposed action:** retain native check (suppress in specs if back-compat required). |

**Signed reconciliation (`Swagger - TypeSpec`):** `95 - 93 = +2` = `+8` (`Network` 9 emitted files for 1 PUT path) `- 6` (4 native-only projects: `Search` `-3`, `ManagementGroups` `-1`, `PostgreSql` `-1`, `policy` `-1`) `+ 0` (unresolved).

## 4. Function-level coverage

| Behavior | Result | Analysis |
| --- | --- | --- |
| Require ARM PUT paths to end in repeated `/{resourceType}/{resourceName}` pairs (even-segmented resource paths) | Covered | Matches 23 / 23 Swagger projects (22 exact 1:1 counts + 1 deduplicated multi-file `Network` path) and unit tests in `use-resource-path-for-put.test.ts`. |
| Detect odd-segmented or unrooted scope PUT paths missed by simple segment parity | Covered | Catches 6 additional non-resource PUT paths across 4 projects (`Search`, `ManagementGroups`, `PostgreSql`, `policy`). |

## NOTES

- **Assessed revision & baseline:** `Azure/typespec-azure` `main` @ `216ccf8e69c96faa956791399edc4fe648bd70d9` (`core` @ `c2b1bf62972de761df5aefe4337d611dc5e25c34`, merged rule PR [#5550](https://github.com/Azure/typespec-azure/pull/5550)), pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99` (`msyyc/azure-rest-api-specs` `evidence/shared-swagger-baseline` @ `2c35e1f6a7139768b03234983ad201d8fefa4d0b`, specs commit `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`), `--baseline-policy frozen-reference`.
- **Supporting evidence:** [evidence-details.md](evidence-details.md), [coverage.md](runs/run-1/coverage.md), [coverage.json](runs/run-1/coverage.json), [manifest.json](runs/run-1/manifest.json).
