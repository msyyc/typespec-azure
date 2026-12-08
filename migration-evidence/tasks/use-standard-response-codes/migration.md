# NoErrorCodeResponses + GetResponseCodes migration

## 1. Scope

- **TypeSpec linter:** `@azure-tools/typespec-azure-resource-manager/use-standard-response-codes`
- **Original Swagger linters:**
  - [`NoErrorCodeResponses`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/no-error-code-responses.md) — [member report](members/NoErrorCodeResponses/migration.md)
  - [`GetResponseCodes`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/get-response-codes.md) — [member report](members/GetResponseCodes/migration.md)
- **Original migration linter PR:** [Azure/typespec-azure#5556](https://github.com/Azure/typespec-azure/pull/5556)

## 2. Coverage

Assessed across all **490 / 490** ARM TypeSpec projects in the frozen shared Swagger baseline (`swagger-arm-20261117-6eeeaa99`; `0` failed or unassessed projects; `0` diagnostics under default project configuration because the rule is enabled in ARM `all` and disabled in `@azure-tools/typespec-azure-rulesets/resource-manager`).
Because `use-standard-response-codes` also consolidates PATCH response-code checks (`PatchResponseCodes` + `LroPatch202`, separately documented in `arm-patch-operation-response-codes/migration.md`), the scorecard below scopes TypeSpec diagnostics to the `GetResponseCodes` (`96`) and `NoErrorCodeResponses` (`122`) message families (`218` of `398` unfiltered native diagnostics), excluding `180` PATCH-specific diagnostics.

| Count | Swagger linter | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics | 251 | 218 |

**Analysis:** **Assessed coverage:** Across all 490 real ARM projects, `GetResponseCodes` achieves **100.0% (96 / 96)** exact 1:1 parity across all **15 / 15** firing projects (`0` differing projects). For `NoErrorCodeResponses`, all **22 / 22** Swagger projects are covered by `use-standard-response-codes` (`31 / 31` combined project overlap, `0` Swagger-only projects). The `+33` raw difference (`155` Swagger `NoErrorCodeResponses` vs. `122` TypeSpec disallowed-status diagnostics) comes from `2` multi-file Swagger duplicates in `AppService` (`+2`), `36` Swagger `NoErrorCodeResponses` findings on operations already diagnosed by `use-standard-response-codes`'s GET/PATCH checks or excluded status codes (`+36`, e.g., `DataFactory` `GET 304`, `Solutions` `GET 404`, `AppService` `GET 404`), offset by `5` additional TypeSpec disallowed-status detections (`Search` `-4`, `deploymentStacks` `-1`). See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

| Difference (with evidence) | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | Analysis |
| --- | --- | ---: | --- |
| Cross-check consolidation on GET/PATCH operations (`NoErrorCodeResponses` overlapping `GetResponseCodes` / PATCH checks) ([details](evidence-details.md#1-noerrorcoderesponses-consolidation-and-per-project-diffs)) | 36 / 36 | 0 | In 7 projects (`AppService` `+19` file-indep, `DataFactory` `+7` `GET 304`, `Solutions` `+4` `GET 404`, `Advisor` `+2`, `ContainerApps` `+2`, `BillingBenefits` `+1`, `SerialConsole` `+1`), Swagger fires `NoErrorCodeResponses` alongside `GetResponseCodes` or on status codes handled by `use-standard-response-codes`'s consolidated GET/PATCH checks rather than emitting a duplicate disallowed-status warning. **Coverage status:** covered (consolidated into one operation diagnostic). **Proposed action:** none. |
| Multi-file Swagger emission in `AppService` ([details](evidence-details.md#1-noerrorcoderesponses-consolidation-and-per-project-diffs)) | 2 / 0 | 0 | `AppService` emits `98` raw vs. `96` file-independent `NoErrorCodeResponses` findings (`+2` multi-file duplicates). **Coverage status:** covered. **Proposed action:** none. |
| Additional TypeSpec disallowed-status detections (`Search`, `deploymentStacks`) ([details](evidence-details.md#2-additional-typespec-disallowed-status-detections)) | 0 / 0 | 5 | `Search` (`-4`) and `deploymentStacks` (`-1`) report additional disallowed explicit status codes in TypeSpec source. **Coverage status:** stricter native semantic coverage. **Proposed action:** none (suppress in specs if back-compat required). |

**Signed reconciliation (`Swagger - TypeSpec`):** `251 - 218 = +33` = `+0` (`GetResponseCodes`: `96 - 96`, exact 1:1 across 15 projects) `+ 36` (consolidated GET/PATCH overlap on `NoErrorCodeResponses`) `+ 2` (`AppService` multi-file Swagger duplicates) `- 5` (native-only disallowed status codes in `Search` `-4` and `deploymentStacks` `-1`) `+ 0` (unresolved).

## 4. Function-level coverage

| Behavior | Result | Analysis |
| --- | --- | --- |
| Enforce ARM `GET` response-code set (`200`, optional `202` for LRO polling, `default`) (`GetResponseCodes`) | Covered | Exact **96 / 96** (100.0%) 1:1 match across all 15 firing ARM projects and 475 compliant projects. |
| Reject disallowed explicit `4xx`/`5xx` and non-standard numeric status codes (`NoErrorCodeResponses`) | Covered | Covers 22 / 22 Swagger projects (`122` disallowed-status diagnostics + consolidated GET/PATCH diagnostics) and unit tests in `use-standard-response-codes.test.ts`. |
| Enforce sync/LRO `PATCH` response-code sets and `202` empty body (`PatchResponseCodes`, `LroPatch202`) | Covered (tracked in companion report) | Produces `180` additional native diagnostics (`77` LRO PATCH `202` body, `74` LRO PATCH codes, `29` sync PATCH codes), excluded from this 2-member scorecard. |

## NOTES

- **Assessed revision & baseline:** `Azure/typespec-azure` `main` @ `216ccf8e69c96faa956791399edc4fe648bd70d9` (`core` @ `c2b1bf62972de761df5aefe4337d611dc5e25c34`, merged rule PR [#5556](https://github.com/Azure/typespec-azure/pull/5556)), pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99` (`msyyc/azure-rest-api-specs` `evidence/shared-swagger-baseline` @ `2c35e1f6a7139768b03234983ad201d8fefa4d0b`, specs commit `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`), `--baseline-policy frozen-reference`.
- **Unfiltered native total:** `398` diagnostics across `78` projects (`96` GET + `122` disallowed status codes = `218` in-scope; `180` PATCH diagnostics excluded as separately documented under `PatchResponseCodes` + `LroPatch202`).
- **Supporting evidence:** [NoErrorCodeResponses](members/NoErrorCodeResponses/migration.md), [GetResponseCodes](members/GetResponseCodes/migration.md), [evidence-details.md](evidence-details.md), [coverage.md](runs/run-1/coverage.md), [coverage.json](runs/run-1/coverage.json), [manifest.json](runs/run-1/manifest.json).
