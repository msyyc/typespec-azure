# NoErrorCodeResponses + GetResponseCodes migration

## 1. Scope

- **TypeSpec linter:** `@azure-tools/typespec-azure-resource-manager/use-standard-response-codes`
- **Original Swagger linters:**
  - [`GetResponseCodes`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/get-response-codes.md) — [member report](members/GetResponseCodes/migration.md)
  - [`NoErrorCodeResponses`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/no-error-code-responses.md) — [member report](members/NoErrorCodeResponses/migration.md)
- **Original migration PR:** [Azure/typespec-azure#5556](https://github.com/Azure/typespec-azure/pull/5556)

## 2. Coverage

Assessed **490 / 490 frozen ARM projects** (`0` failures/exclusions) against pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99` with exhaustive pre-suppression capture (`0` unmatched configured findings).

| View | Swagger (`GetResponseCodes` + `NoErrorCodeResponses`) | TypeSpec (`use-standard-response-codes`) | Project Overlap |
| --- | ---: | ---: | --- |
| **Full rule (all message kinds)** | **251** (`96` + `155`; `251` fi) | **398** (`398` conf + `0` supp) | **31 / 31 (100.0%)**, `0` SW-only, `47` TS-only |
| **Excluding `180` PATCH-policy messages** | **251** (`96` + `155`; `251` fi) | **218** (`218` conf + `0` supp) | **30 / 31 (96.8%)**, `1` SW-only (`BillingBenefits` `PATCH 404`) |

**Assessed coverage:** Under the full rule (`398` diagnostics), TypeSpec achieves **31 / 31 (100.0%)** project overlap with **0 Swagger-only projects**. `use-standard-response-codes` handles `GET` and ARM `PATCH` operations via dedicated policy checks (`servicePolicies.get`, `patchPolicies`) before falling through to the generic `default` disallowed-status check (`lines 97-132`). Filtering out PATCH-policy messages removes `180` diagnostics across `47+` projects, including `1` `BillingBenefits` `PATCH 404` and `11` `AppService` PATCH findings that `NoErrorCodeResponses` flags.

## 3. Why diagnostic counts differ

| Difference (with evidence) | Swagger | TypeSpec (full / non-PATCH) | Analysis |
| --- | ---: | ---: | --- |
| [ARM PATCH response-code policy (`syncPatch` / `lroPatch`)](evidence-details.md) | 12 (`BillingBenefits` 1 + `AppService` 11) | 180 / 0 | `use-standard-response-codes` also enforces standard ARM PATCH response-code sets (`180` total across `47+` projects; `12` overlap directly with `NoErrorCodeResponses` such as `BillingBenefits` `PATCH .../savingsPlans/{savingsPlanId}` `404`, and `168` are broader PATCH-policy checks). |
| [Multi-code per-operation consolidation (`AppService`, `DataFactory`, `Solutions`, `Advisor`, `ContainerApps`)](members/NoErrorCodeResponses/migration.md) | 194 | 164 / 153 | When one GET/PATCH operation declares multiple disallowed status codes (e.g., `400` + `404`), Swagger `NoErrorCodeResponses` emits `1` diagnostic per status code (`N`), whereas TypeSpec's operation-level policy emits `1` diagnostic per operation (`AppService` `+10` full / `+21` non-PATCH, `DataFactory` `+7`, `Solutions` `+4`, `Advisor` `+2`, `ContainerApps` `+2`). |
| [Unemitted / source-only operations (`Search` `-4`, `deploymentStacks` `-1`)](evidence-details.md) | 6 | 11 / 11 | TypeSpec inspects source operations absent from latest emitted Swagger (`-5` net). |

**Raw-count reconciliation:**
- **Full rule:** `251 - 398 = -147` (`+24` Swagger-higher excess, `-171` TypeSpec-higher excess, `426 / 490` equal, `0` unresolved).
- **Non-PATCH view:** `251 - 218 = +33` (`+38` Swagger-higher excess including `BillingBenefits` `+1`, `-5` TypeSpec-higher excess, `481 / 490` equal, `0` unresolved).

## 4. Function-level coverage

| Behavior | Result | Analysis |
| --- | --- | --- |
| GET operations must include `200` and only allow `{200, 202, default}` (`GetResponseCodes`) | Covered (`servicePolicies.get`) | Exact **96 / 96** coverage across all violating GET operations. |
| Disallow explicit error/non-standard status codes outside `{200, 201, 202, 204, default}` (`NoErrorCodeResponses`) | Covered (`default` + `get`/`patch` policies) | All `31 / 31` violating ARM projects caught (including `BillingBenefits` `PATCH 404` under PATCH policy); multi-code GET/PATCH operations emit `1` consolidated policy diagnostic instead of `N`. |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `216ccf8e69` (rule identical on `origin/main` `38067df8fc`; core `c2b1bf6297`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`).
- **Ruleset status:** Enabled in ARM `all`; currently disabled (`false`) in `@azure-tools/typespec-azure-rulesets/resource-manager`.
- **Receipts:** [GetResponseCodes](members/GetResponseCodes/migration.md), [NoErrorCodeResponses](members/NoErrorCodeResponses/migration.md), [evidence-details.md](evidence-details.md), [`runs/run-1/coverage.json`](runs/run-1/coverage.json), [`runs/run-1/coverage.md`](runs/run-1/coverage.md), [`runs/run-1/manifest.json`](runs/run-1/manifest.json).
