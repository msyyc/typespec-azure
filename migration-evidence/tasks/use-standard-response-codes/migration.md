# NoErrorCodeResponses and GetResponseCodes migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/use-standard-response-codes` is assessed against Swagger linters [`GetResponseCodes`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/get-response-codes.md) and [`NoErrorCodeResponses`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/no-error-code-responses.md). Original migration linter PR: [Azure/typespec-azure#5556](https://github.com/Azure/typespec-azure/pull/5556).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed with zero compilation failures or exclusions against pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99`. Reported diagnostics are combined individual occurrences across both mapped Swagger linters (`96` `GetResponseCodes` + `155` `NoErrorCodeResponses` = `251`, all `251` file-independent) versus the full `use-standard-response-codes` rule (`398` configured + `0` suppressed = `398`; exhaustive pre-suppression capture across all 490 programs with `0` unmatched configured findings). Note: `180` of the `398` TypeSpec diagnostics come from ARM `PATCH` policy messages (`syncPatch`/`lroPatch`), `12` of which overlap directly with `NoErrorCodeResponses` (`BillingBenefits` `1` + `AppService` `11`); excluding all `180` `PATCH` messages yields `218` non-`PATCH` diagnostics across `30 / 31` projects.

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |            251 |             398 |

**Assessed coverage:** **31 / 31 (100.0%)** Swagger project overlap under the full rule (`0` Swagger-only projects; `47` TypeSpec-only projects from broader `PATCH` response-code policy; `426 / 490` equal). Per-member assessments are recorded in [GetResponseCodes](members/GetResponseCodes/migration.md) (`96 / 96`) and [NoErrorCodeResponses](members/NoErrorCodeResponses/migration.md).

**Analysis:** `use-standard-response-codes` catches all `31 / 31` violating ARM projects—including `BillingBenefits` `PATCH 404` under its `PATCH` policy—while consolidating multi-code GET/PATCH operations into `1` operation-level diagnostic instead of `N` per-code Swagger diagnostics and adding `168` broader ARM `PATCH` policy checks. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Both columns use the section 2 full-rule scope (`251` Swagger vs. `398` TypeSpec) and exhaustive pre-suppression policy.

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [Broader ARM `PATCH` response-code policy (`syncPatch` / `lroPatch` across `47+` projects)](evidence-details.md) | 0 | 168 | `use-standard-response-codes` also enforces standard ARM `PATCH` response-code sets beyond `NoErrorCodeResponses` (`180` total `PATCH` diagnostics minus `12` that directly overlap `NoErrorCodeResponses` in `BillingBenefits` `1` and `AppService` `11`). **Coverage status:** broader TypeSpec `PATCH` policy. **Proposed action:** retain current rule scope. |
| [Multi-code per-operation consolidation (`AppService`, `DataFactory`, `Solutions`, `Advisor`, `ContainerApps`)](members/NoErrorCodeResponses/migration.md) | 194 | 170 | When one GET/PATCH operation declares multiple disallowed status codes (e.g., `400` + `404`), Swagger emits `1` diagnostic per status code (`N`), whereas TypeSpec's operation-level policy emits `1` diagnostic per operation (`AppService` `+10`, `DataFactory` `+7`, `Solutions` `+4`, `Advisor` `+2`, `ContainerApps` `+1`). **Coverage status:** covered (granularity difference). **Proposed action:** no code change recommended. |
| [Unemitted / source-only operations (`Search` `-4`, `deploymentStacks` `-1`)](evidence-details.md) | 6 | 11 | TypeSpec evaluates source operations absent from latest emitted Swagger (`-5` net). **Coverage status:** source-scope population difference. **Proposed action:** retain current check. |

*(The remaining `51` Swagger diagnostics and `49` TypeSpec diagnostics across matched projects include `+0` net beyond the `12` matched `PATCH` findings and `39` matched 1:1 GET/default findings.)*

**Raw-count reconciliation:** **`251 - 398 = (0 - 168) + (194 - 170) + (6 - 11) + (51 - 49) = -168 + 24 - 5 + 2`** — exact per-project signed sum is **Swagger-higher excess `+24`** minus **TypeSpec-higher excess `171` = `-147`** (`426 / 490` equal; `0` unresolved residual; non-`PATCH` view `251 - 218 = +33`; [evidence-details.md](evidence-details.md)).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| GET operations must include `200` and allow only `{200, 202, default}` (`GetResponseCodes`) | Covered | `servicePolicies.get` achieves `96 / 96` coverage across all violating GET operations ([member note](members/GetResponseCodes/migration.md)). |
| Disallow explicit status codes outside `{200, 201, 202, 204, default}` (`NoErrorCodeResponses`) | Covered | All `31 / 31` violating ARM projects caught via `default` and `get`/`patch` policies (including `BillingBenefits` `PATCH 404`); multi-code GET/PATCH operations emit `1` consolidated policy diagnostic ([member note](members/NoErrorCodeResponses/migration.md)). |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `216ccf8e69` (rule identical on `origin/main` `38067df8fc`; core `c2b1bf6297`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`).
- **Counting evidence:** [GetResponseCodes](members/GetResponseCodes/migration.md), [NoErrorCodeResponses](members/NoErrorCodeResponses/migration.md), [evidence-details.md](evidence-details.md), [`runs/run-1/coverage.json`](runs/run-1/coverage.json), [`runs/run-1/manifest.json`](runs/run-1/manifest.json).
- **Validation:** 490/490 projects assessed with exhaustive pre-suppression reconciliation (`0` unmatched); rule enabled in ARM `all` and currently disabled (`false`) in `@azure-tools/typespec-azure-rulesets/resource-manager`.
