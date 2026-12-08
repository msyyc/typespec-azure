# PostResponseCodes migration

## 1. Scope

- **TypeSpec linter:** `@azure-tools/typespec-azure-resource-manager/no-empty-post-response`
- **Original Swagger linter:** [`PostResponseCodes`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/post-response-codes.md)
- **Original migration linter PR:** [Azure/typespec-azure#5638](https://github.com/Azure/typespec-azure/pull/5638)

## 2. Coverage

Assessed across all **490 / 490** ARM TypeSpec projects in the frozen shared Swagger baseline (`swagger-arm-20261117-6eeeaa99`; `0` failed or unassessed projects; `0` diagnostics under default project configuration because the rule is enabled in ARM `all` and disabled in `@azure-tools/typespec-azure-rulesets/resource-manager`).

| Count | Swagger linter | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics | 1187 | 82 |

**Analysis:** **Assessed coverage:** `no-empty-post-response` intentionally implements **one targeted slice** of Swagger `PostResponseCodes` — requiring a body on **synchronous POST `200` responses** (`82` diagnostics across `35` projects, `0` TypeSpec-only projects). The other `PostResponseCodes` sub-checks (`647` raw diagnostics covering LRO POST `202`/final response sets, `202` no-body, `204` no-body, sync POST status sets, and missing `x-ms-long-running-operation: true`) are owned by existing ARM rules (`arm-post-operation-response-codes`, `lro-missing-polling-metadata`), and `458` of the `540` Swagger "200 return code does not have a schema specified" diagnostics are either LRO POST `200` without schema or multi-file Swagger emission duplicates (notably `Network` with `458` total Swagger occurrences). See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

| Difference (with evidence) | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | Analysis |
| --- | --- | ---: | --- |
| Other `PostResponseCodes` sub-checks owned by existing ARM rules ([details](evidence-details.md#1-swagger-postresponsecodes-message-breakdown)) | 647 / 647 | 0 | `362` LRO POST response-code sets + `235` LRO POST `202` with schema + `34` sync POST response-code sets + `15` async POST missing `x-ms-long-running-operation: true` + `1` `204` with schema. These checks are owned by `arm-post-operation-response-codes` and `lro-missing-polling-metadata`, not `no-empty-post-response`. **Coverage status:** delegated to existing ARM rules. **Proposed action:** none (preserve rule boundaries). |
| LRO POST `200` without schema and multi-file Swagger emission within Swagger's `200 without schema` sub-check ([details](evidence-details.md#2-200-without-schema-sub-check-sync-vs-lro-and-multi-file-emission)) | 540 / 540 | 82 | Swagger's `200 return code does not have a schema specified` check fires `540` times across both LRO POST `200` and sync POST `200` (and multiplies shared paths across emitted Swagger files, e.g., `Network`). `no-empty-post-response` intentionally targets synchronous POST `200` without body (`82` diagnostics in `35` projects, `0` TypeSpec-only). **Coverage status:** sync POST `200` covered; LRO POST `200` outside this rule's contract (`+458` raw difference). **Proposed action:** retain narrow sync-POST contract; track LRO POST `200` separately under `arm-post-operation-response-codes` if desired. |

**Signed reconciliation (`Swagger - TypeSpec`):** `1187 - 82 = +1105` = `+647` (other `PostResponseCodes` sub-checks owned by existing ARM rules) `+ 458` (`540 - 82`: LRO POST `200` without schema and multi-file Swagger emission) `+ 0` (unresolved).

## 4. Function-level coverage

| Behavior | Result | Analysis |
| --- | --- | --- |
| Flag synchronous ARM POST operations with a `200` response that has no body | Covered | Reports `82` diagnostics across `35` ARM projects with `0` TypeSpec-only projects (`0` false positives) and unit tests in `no-empty-post-response.test.ts`. |
| Allow synchronous POST `204` (no body) and `200` with body; exclude LRO POST operations | Covered | Verified across 455 compliant ARM projects and unit tests. |
| LRO POST `202`/`200`/`204` response-code sets, `202`/`204` body prohibition, and LRO extension checks | Delegated / partial | Owned by `arm-post-operation-response-codes` and `lro-missing-polling-metadata`; not duplicated by `no-empty-post-response`. |

## NOTES

- **Assessed revision & baseline:** `Azure/typespec-azure` `main` @ `216ccf8e69c96faa956791399edc4fe648bd70d9` (`core` @ `c2b1bf62972de761df5aefe4337d611dc5e25c34`, merged rule PR [#5638](https://github.com/Azure/typespec-azure/pull/5638)), pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99` (`msyyc/azure-rest-api-specs` `evidence/shared-swagger-baseline` @ `2c35e1f6a7139768b03234983ad201d8fefa4d0b`, specs commit `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`), `--baseline-policy frozen-reference`.
- **Supporting evidence:** [evidence-details.md](evidence-details.md), [coverage.md](runs/run-1/coverage.md), [coverage.json](runs/run-1/coverage.json), [manifest.json](runs/run-1/manifest.json).
