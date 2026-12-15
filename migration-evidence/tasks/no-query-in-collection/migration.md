# QueryParametersInCollectionGet migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/no-query-in-collection` is assessed against Swagger linter rule [`QueryParametersInCollectionGet`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/query-parameters-in-collection-get.md) (`stagingOnly: true` in the Swagger Spectral ARM ruleset).
Original migration linter PR: [Azure/typespec-azure#5318](https://github.com/Azure/typespec-azure/pull/5318) (updated in [Azure/typespec-azure#6056](https://github.com/Azure/typespec-azure/pull/6056)).

## 2. Coverage

Assessed across all **490 / 490** frozen ARM TypeSpec projects in the shared Swagger baseline (`swagger-arm-20261117-6eeeaa99`; `0` failed or unassessed projects; rule enabled in ARM `all` and disabled in `@azure-tools/typespec-azure-rulesets/resource-manager`).
Reported diagnostics are individual source-mode occurrences with exhaustive pre-suppression capture across all 490 compiled programs: **`2,221` TypeSpec linter diagnostics (`2,221` configured + `0` captured suppressed across `133` projects)** versus **`0` production Swagger linter diagnostics** (non-evaluation: `QueryParametersInCollectionGet` is `stagingOnly: true` and not executed in the production Swagger baseline).

| Count | Swagger linter | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics | 0 | 2,221 |

**Analysis:** **Assessed coverage:** Production Swagger parity on `swagger-arm-20261117-6eeeaa99` is **unassessed** because `QueryParametersInCollectionGet` is marked `stagingOnly: true` in `@microsoft.azure/openapi-validator-rulesets` and is **not evaluated** in the production ARM Swagger baseline (`0` reflects non-evaluation, not compliance). When explicitly enabled across all 490 ARM projects (including the [#6056](https://github.com/Azure/typespec-azure/pull/6056) update), `no-query-in-collection` reports **`2,221`** diagnostics across **`133`** projects (`0` suppressed, `357` zero-finding projects), predominantly flagging disallowed query parameters such as `$top` (`440`), `$skip` (`185`), `$skipToken` (`111`), and `$expand` (`95`) on collection GET/list operations. Semantic parity is verified by unit tests in `no-query-in-collection.test.ts`. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Both columns retain section 2's inclusion and exhaustive pre-suppression policy. No Swagger grouping is applicable because the Swagger rule was not executed in the production baseline.

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| `stagingOnly: true` Swagger rule not evaluated in production baseline vs. explicit TypeSpec linter activation ([top projects](evidence-details.md#top-firing-projects)) | 0 | 2,221 | `QueryParametersInCollectionGet` is excluded from production `azARM` Swagger validation (`stagingOnly: true`). Explicitly enabling `no-query-in-collection` across 490 ARM projects reports `2,221` diagnostics across `133` projects (largest: `Billing` `270`, `ApiManagement` `233`, `MachineLearningServices` `178`, `SQL` `128`, `PolicyInsightsApi` `126`). **Coverage status:** unit-tested; production Swagger parity unassessed without a `swagger-arm-20261117-6eeeaa99`-bound staging supplement. **Proposed action:** keep disabled by default in `resource-manager` until staging-parity/rollout approval. |

**Raw-count reconciliation:** `0 - 2,221 = -2,221 = -2,221` (staging-only Swagger rule not evaluated in production baseline vs. explicit TypeSpec activation across 490 ARM projects) `+ 0` (unresolved).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Reject disallowed query parameters on ARM collection GET / list operations (allowing `api-version` and `$filter` per updated contract) | Covered in unit tests; staging corpus parity unassessed on `swagger-arm-20261117-6eeeaa99` | Exercises `2,221` real ARM collection GET query parameters across `133` projects and unit tests in `no-query-in-collection.test.ts` (incl. [#6056](https://github.com/Azure/typespec-azure/pull/6056)). |
| Accept `api-version`, allowed OData `$filter`, and non-collection GET operations | Covered | Verified across `357` zero-finding ARM projects and unit tests. |

## NOTES

- **Inputs:** Fresh 490-project pre-suppression run at `Azure/typespec-azure` `main` @ `216ccf8e69c96faa956791399edc4fe648bd70d9` (`core` @ `c2b1bf62972de761df5aefe4337d611dc5e25c34`, includes PR [#5318](https://github.com/Azure/typespec-azure/pull/5318) and [#6056](https://github.com/Azure/typespec-azure/pull/6056)), shared Swagger baseline `swagger-arm-20261117-6eeeaa99` (`msyyc/azure-rest-api-specs` `evidence/shared-swagger-baseline` @ `2c35e1f6a7139768b03234983ad201d8fefa4d0b`, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`), `--baseline-policy frozen-reference`.
- **Counting evidence:** [evidence-details.md](evidence-details.md), [coverage.md](runs/run-1/coverage.md), [coverage.json](runs/run-1/coverage.json), [manifest.json](runs/run-1/manifest.json). `QueryParametersInCollectionGet` has `stagingOnly: true`; no `swagger-arm-20261117-6eeeaa99`-bound staging supplement is published.
- **Validation:** Rule implementation and unit tests (`no-query-in-collection.test.ts`) merged in PR [#5318](https://github.com/Azure/typespec-azure/pull/5318) and updated in PR [#6056](https://github.com/Azure/typespec-azure/pull/6056); 490/490 frozen ARM projects compiled with 0 failures in [manifest.json](runs/run-1/manifest.json).
