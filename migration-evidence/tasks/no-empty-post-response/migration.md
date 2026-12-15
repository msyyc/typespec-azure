# PostResponseCodes migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/no-empty-post-response` is assessed against Swagger linter rule [`PostResponseCodes`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/post-response-codes.md).
Original migration linter PR: [Azure/typespec-azure#5638](https://github.com/Azure/typespec-azure/pull/5638).

## 2. Coverage

Assessed across all **490 / 490** frozen ARM TypeSpec projects in the shared Swagger baseline (`swagger-arm-20261117-6eeeaa99`; `0` failed or unassessed projects; `0` diagnostics under default project configuration because the rule is enabled in ARM `all` and disabled in `@azure-tools/typespec-azure-rulesets/resource-manager`).
Reported diagnostics are individual occurrences in source mode with authored suppressions retained; exhaustive pre-suppression capture across all 490 projects was not run in this report-only refresh (no `#suppress` impact is expected because the rule is disabled by default).

| Count | Swagger linter | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics | 1,187 | 82 |

**Analysis:** **Assessed coverage:** `no-empty-post-response` intentionally implements **one targeted slice** of Swagger linter `PostResponseCodes` — requiring a response body on **synchronous POST `200` responses** (`82` diagnostics across `35` projects, `0` TypeSpec-only projects). The remaining `1,105` raw Swagger linter occurrences split into: `647` raw (`375` file-independent) findings from other `PostResponseCodes` sub-checks owned by `arm-post-operation-response-codes` and `lro-missing-polling-metadata`; `153` multi-file Swagger emission duplicates within the `200 without schema` sub-check (`540` raw vs. `387` file-independent); and `305` file-independent LRO POST `200` without-schema occurrences outside this rule's synchronous-POST contract. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Grouped Swagger counts below use file-independent `(project, rule, JSON path)` keys partitioned by Swagger message category (`647 -> 375` for non-`200-schema` sub-checks; `540 -> 387` for `200 without schema`). Grouping preserves distinct checks and does not assert equivalent defects. Both columns retain the section 2 inclusion and suppression policy.

| Difference (with evidence) | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | analysis |
| --- | --- | ---: | --- |
| Other `PostResponseCodes` sub-checks owned by existing ARM rules ([details](evidence-details.md#1-swagger-postresponsecodes-message-breakdown)) | 647 / 375 | 0 | `362` LRO POST response-code sets + `235` LRO POST `202` with schema + `34` sync POST response-code sets + `15` async POST missing `x-ms-long-running-operation: true` + `1` `204` with schema (`375` file-independent + `272` multi-file Swagger duplicates). Owned by `arm-post-operation-response-codes` and `lro-missing-polling-metadata`, not `no-empty-post-response`. **Coverage status:** delegated to existing ARM rules. **Proposed action:** none (preserve rule boundaries). |
| `200 without schema` sub-check: LRO POST `200` outside sync-POST contract and multi-file Swagger emission ([details](evidence-details.md#2-200-without-schema-sub-check-sync-vs-lro-and-multi-file-emission)) | 540 / 387 | 82 | Swagger's `200 return code does not have a schema specified` fires `540` raw times (`387` file-independent + `153` multi-file Swagger duplicates, led by `Network`). `no-empty-post-response` intentionally targets synchronous POST `200` without body (`82` diagnostics across `35` projects, `0` TypeSpec-only), leaving `305` file-independent LRO POST `200` findings outside this rule's contract. **Coverage status:** sync POST `200` covered; LRO POST `200` outside contract. **Proposed action:** retain narrow sync-POST contract; track LRO POST `200` separately under `arm-post-operation-response-codes` if desired. |

**Raw-count reconciliation:** `1,187 - 82 = +1,105 = +647` (other `PostResponseCodes` sub-checks owned by existing ARM rules: `375` file-independent + `272` multi-file duplicates) `+ 153` (multi-file Swagger duplicates within `200 without schema`: `540 - 387`) `+ 305` (file-independent LRO POST `200` without schema outside sync-POST contract: `387 - 82`) `+ 0` (unresolved).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Flag synchronous ARM POST operations with a `200` response that has no body | Covered | Reports `82` diagnostics across `35` ARM projects with `0` TypeSpec-only projects and unit tests in `no-empty-post-response.test.ts`. |
| Allow synchronous POST `204` (no body) and `200` with body; exclude LRO POST operations | Covered | Verified across 455 compliant ARM projects and unit tests. |
| LRO POST `202`/`200`/`204` response-code sets, `202`/`204` body prohibition, and LRO extension checks | Delegated / partial | Owned by `arm-post-operation-response-codes` and `lro-missing-polling-metadata`; not duplicated by `no-empty-post-response`. |

## NOTES

- **Inputs:** Report-only rewrite reusing verified 490-project observations at `Azure/typespec-azure` `main` @ `216ccf8e69c96faa956791399edc4fe648bd70d9` (`core` @ `c2b1bf62972de761df5aefe4337d611dc5e25c34`, rule unchanged since PR [#5638](https://github.com/Azure/typespec-azure/pull/5638)), shared Swagger baseline `swagger-arm-20261117-6eeeaa99` (`msyyc/azure-rest-api-specs` `evidence/shared-swagger-baseline` @ `2c35e1f6a7139768b03234983ad201d8fefa4d0b`, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`), `--baseline-policy frozen-reference`.
- **Counting evidence:** [evidence-details.md](evidence-details.md), [coverage.md](runs/run-1/coverage.md), [coverage.json](runs/run-1/coverage.json), [manifest.json](runs/run-1/manifest.json).
- **Validation:** Rule implementation and unit tests (`no-empty-post-response.test.ts`) merged in [Azure/typespec-azure#5638](https://github.com/Azure/typespec-azure/pull/5638); 490/490 frozen ARM projects compiled with 0 failures in [manifest.json](runs/run-1/manifest.json).
