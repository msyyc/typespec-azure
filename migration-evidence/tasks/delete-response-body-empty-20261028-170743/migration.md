# DeleteResponseBodyEmpty migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/no-response-body` is assessed against Swagger linter rule [`DeleteResponseBodyEmpty`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/delete-response-body-empty.md).
Original migration linter PR: [Azure/typespec-azure#5866](https://github.com/Azure/typespec-azure/pull/5866).

## 2. Coverage

Assessed across all **490 / 490** frozen ARM TypeSpec projects in the shared Swagger baseline (`swagger-arm-20261117-6eeeaa99`; `0` failed or unassessed projects; rule enabled in both ARM `all` and `@azure-tools/typespec-azure-rulesets/resource-manager`).
Reported diagnostics are individual occurrences with exhaustive pre-suppression capture across all 490 compiled programs. Because `no-response-body` is a shared rule that also enforces empty `202` responses (`260` captured suppressed findings) and non-empty other `2xx` responses (`66` captured suppressed findings), the scorecard scopes TypeSpec linter counts to DELETE `200` (`41`) and `204` empty-body checks (`12`) — **`53` total (`0` configured + `53` captured suppressed)**, excluding `326` non-DELETE `202`/other-`2xx` diagnostics (unfiltered total: `379`).

| Count | Swagger linter | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics | 45 | 53 |

**Analysis:** **Assessed coverage:** Across all 490 ARM projects, `@azure-tools/typespec-azure-resource-manager/no-response-body` covers **100.0% (21 / 21)** of `DeleteResponseBodyEmpty`-firing projects (`0` Swagger-only projects, `0` TypeSpec-only projects), with **486 / 490** projects matching 1:1 in exact raw diagnostic count. All `53` scoped TypeSpec findings are explicitly `#suppress`ed in the frozen specs commit (confirming active enforcement in `resource-manager`). The `-8` raw difference (`45 - 53`) comes strictly from extra source-only client DELETE customizations in `AppService` (`-5`), `policy` (`-1`), `Search` (`-1`), and one non-DELETE `204` body check in `SecurityInsights` (`-1`). See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Both columns retain section 2's inclusion and exhaustive pre-suppression policy (`0` configured + `53` captured suppressed TypeSpec diagnostics; `326` out-of-scope `202`/other-`2xx` diagnostics excluded). No grouping is required because every Swagger occurrence is already file-independent (`45 / 45`).

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| `AppService` `client.tsp` DELETE `204` customization wrappers ([details](runs/run-20261215-presupp/coverage.md)) | 10 | 15 | All `10` Swagger findings (`5` DELETE `200` + `5` DELETE `204` across `CustomDnsSuffixConfiguration.tsp` and `RemotePrivateEndpointConnectionARMResource.tsp`) are matched 1:1; TypeSpec additionally reports `5` `client.tsp` client-customization `204` operations outside emitted service Swagger (`-5`). **Coverage status:** covered. **Proposed action:** none (expected source vs. service-Swagger scope). |
| `policy` and `Search` client-only DELETE `200` customizations ([details](runs/run-20261215-presupp/coverage.md)) | 2 | 4 | Both `policy` (`1 -> 2`, `-1`) and `Search` (`1 -> 2`, `-1`) have one additional client-only DELETE operation in source. **Coverage status:** covered. **Proposed action:** none. |
| `SecurityInsights` additional `204` empty-body check ([details](runs/run-20261215-presupp/coverage.md)) | 2 | 3 | Matches both DELETE `200`/`204` findings (`AutomationRule.tsp`) plus `1` additional `204` body finding (`Incident.tsp:142`, `-1`). **Coverage status:** covered. **Proposed action:** none. |

**Raw-count reconciliation:** `45 - 53 = -8 = (-5 AppService client.tsp) + (-1 policy client DELETE) + (-1 Search client DELETE) + (-1 SecurityInsights Incident.tsp 204) + 0` (unresolved). The remaining `31` Swagger and `31` TypeSpec diagnostics match 1-for-1 across 17 other firing projects (`486 / 490` equal-count projects).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Synchronous DELETE `200` response with a body (explicit `@body`, `@bodyRoot`, or implicit payload) | Covered | Matches all DELETE `200` Swagger findings across 21 / 21 firing projects (`41` captured diagnostics) and unit tests in `no-response-body.test.ts`. |
| Body-bearing `204` response (including alongside a bodyless `200`, reporting both statuses when both violate) | Covered | Verified by `12` captured diagnostics (`AppService`, `SecurityInsights`) and unit tests. |
| Standard empty DELETE defaults and headers-only responses | Compliant | Verified across 469 zero-finding ARM projects and unit tests. |
| Authored `#suppress` directives and default activation | Covered | Enabled in `resource-manager`; all `53` scoped findings are captured pre-suppression and honored in configured runs. |
| Existing `202` and non-DELETE `2xx` checks in `no-response-body` | Preserved (excluded from scorecard) | Produces `326` additional captured suppressed diagnostics (`260` `202` + `66` other `2xx`), outside `DeleteResponseBodyEmpty`. |

## NOTES

- **Inputs:** Fresh 490-project pre-suppression run at `Azure/typespec-azure` `main` @ `216ccf8e69c96faa956791399edc4fe648bd70d9` (`core` @ `c2b1bf62972de761df5aefe4337d611dc5e25c34`, rule unchanged since PR [#5866](https://github.com/Azure/typespec-azure/pull/5866)), shared Swagger baseline `swagger-arm-20261117-6eeeaa99` (`msyyc/azure-rest-api-specs` `evidence/shared-swagger-baseline` @ `2c35e1f6a7139768b03234983ad201d8fefa4d0b`, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`), `--baseline-policy frozen-reference`, `target-only` + pre-suppression observer.
- **Counting evidence:** [coverage.md](runs/run-20261215-presupp/coverage.md), [coverage.json](runs/run-20261215-presupp/coverage.json), [manifest.json](runs/run-20261215-presupp/manifest.json), and historical 487-project investigation [evidence-details.md](evidence-details.md).
- **Validation:** 22 focused rule tests, 657 ARM tests, 8 ruleset tests, 4 compiled doc snippets, 11 injected controls, clean review checkpoints A & B, and CI passed in PR [#5866](https://github.com/Azure/typespec-azure/pull/5866) ([historical validation.json](runs/native-full487-run1/validation.json)); 490/490 projects succeeded with 0 failures in [manifest.json](runs/run-20261215-presupp/manifest.json).
