# TagsAreNotAllowedForProxyResources migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/no-tags-on-proxy-resource` is assessed against Swagger linter rule [`TagsAreNotAllowedForProxyResources`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/tags-are-not-allowed-for-proxy-resources.md) (`stagingOnly: true` in the Swagger Spectral ARM ruleset).
Original migration linter PR: [Azure/typespec-azure#5502](https://github.com/Azure/typespec-azure/pull/5502).

## 2. Coverage

Assessed across all **490 / 490** frozen ARM TypeSpec projects in the shared Swagger baseline (`swagger-arm-20261117-6eeeaa99`; `0` failed or unassessed projects; rule enabled in ARM `all` and disabled in `@azure-tools/typespec-azure-rulesets/resource-manager`).
Reported diagnostics are individual source-mode occurrences with exhaustive pre-suppression capture across all 490 compiled programs: **`61` TypeSpec linter diagnostics (`61` configured + `0` captured suppressed across `12` projects)** versus **`0` production Swagger linter diagnostics** (non-evaluation: `TagsAreNotAllowedForProxyResources` is `stagingOnly: true` and not executed in the production Swagger baseline).

| Count | Swagger linter | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics | 0 | 61 |

**Analysis:** **Assessed coverage:** Production Swagger parity on `swagger-arm-20261117-6eeeaa99` is **unassessed** because `TagsAreNotAllowedForProxyResources` is marked `stagingOnly: true` in `@microsoft.azure/openapi-validator-rulesets` and is **not evaluated** in `swagger-arm-20261117-6eeeaa99` (`0` reflects non-evaluation, not zero violations). Explicitly enabling `no-tags-on-proxy-resource` across all 490 ARM projects reports **`61`** diagnostics across **`12`** projects (`0` suppressed, `478` compliant projects), accurately targeting authored non-tracked ARM resources declaring `tags` without reproducing the Swagger heuristic's historical false positives on tracked update models and arbitrary non-resource models. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Both columns retain section 2's inclusion and exhaustive pre-suppression policy.

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| `stagingOnly: true` Swagger rule not evaluated in production baseline vs. explicit TypeSpec linter activation ([project breakdown](evidence-details.md#firing-projects)) | 0 | 61 | `TagsAreNotAllowedForProxyResources` is not evaluated in production `azARM` Swagger validation. Explicitly enabling `no-tags-on-proxy-resource` flags `61` non-tracked resource `tags` declarations across `12` projects (largest: `Billing` `28`, `CognitiveServices` `13`, `Batch` `7`). **Coverage status:** unit-tested; production Swagger parity unassessed without a `swagger-arm-20261117-6eeeaa99`-bound staging supplement. **Proposed action:** keep disabled by default in `resource-manager` until rollout/suppression approval. |

**Raw-count reconciliation:** `0 - 61 = -61 = -61` (staging-only Swagger rule not evaluated in production baseline vs. explicit TypeSpec activation across 490 ARM projects) `+ 0` (unresolved).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Reject `tags` declared on non-tracked / proxy ARM resource models (envelope or properties bag) | Covered in unit tests; staging corpus parity unassessed on `swagger-arm-20261117-6eeeaa99` | Flags `61` real non-tracked ARM resource `tags` declarations across `12` projects and unit tests in `no-tags-on-proxy-resource.test.ts`. |
| Allow `tags` on `TrackedResource`, tracked update/patch schemas, and arbitrary non-resource models | Compliant | Avoids Swagger's proxy-resource heuristic false positives; verified across `478` compliant ARM projects and unit tests. |

## NOTES

- **Inputs:** Fresh 490-project pre-suppression run at `Azure/typespec-azure` `main` @ `216ccf8e69c96faa956791399edc4fe648bd70d9` (`core` @ `c2b1bf62972de761df5aefe4337d611dc5e25c34`, rule unchanged since PR [#5502](https://github.com/Azure/typespec-azure/pull/5502)), shared Swagger baseline `swagger-arm-20261117-6eeeaa99` (`msyyc/azure-rest-api-specs` `evidence/shared-swagger-baseline` @ `2c35e1f6a7139768b03234983ad201d8fefa4d0b`, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`), `--baseline-policy frozen-reference`.
- **Counting evidence:** [evidence-details.md](evidence-details.md), [coverage.md](runs/run-1/coverage.md), [coverage.json](runs/run-1/coverage.json), [manifest.json](runs/run-1/manifest.json). `TagsAreNotAllowedForProxyResources` has `stagingOnly: true`; no `swagger-arm-20261117-6eeeaa99`-bound staging supplement is published.
- **Validation:** Rule implementation and unit tests (`no-tags-on-proxy-resource.test.ts`) merged in PR [#5502](https://github.com/Azure/typespec-azure/pull/5502); 490/490 frozen ARM projects compiled with 0 failures in [manifest.json](runs/run-1/manifest.json).
