# NoErrorCodeResponses migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/use-standard-response-codes` (`default` + `get`/`patch` policies) is assessed against Swagger linter [`NoErrorCodeResponses`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/no-error-code-responses.md). Member of [use-standard-response-codes migration](../../migration.md).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed against baseline `swagger-arm-20261117-6eeeaa99` with exhaustive pre-suppression capture (`0` suppressed). `NoErrorCodeResponses` reports `155` occurrences (`155` file-independent); `use-standard-response-codes` emits `302` non-GET diagnostics (`122` `default` + `180` `PATCH` policy) out of `398` total.

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |            155 |             302 |

**Assessed coverage:** **100.0% project overlap** under the full `use-standard-response-codes` rule (`0` Swagger-only projects, including `BillingBenefits` `PATCH 404` caught under `PATCH` policy).

**Analysis:** Excluding `PATCH`-policy messages hides `BillingBenefits` (`1`) and `AppService` (`11`) `PATCH` detections; under the full rule, every violating project is caught, with multi-code operations consolidated into `1` policy warning per operation. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [Broader ARM `PATCH` policy checks (`47+` projects)](../../migration.md#3-why-diagnostic-counts-differ) | 0 | 168 | `180` total `PATCH` diagnostics minus `12` overlapping `NoErrorCodeResponses` (`BillingBenefits` `1` + `AppService` `11`). **Coverage status:** broader TypeSpec policy. **Proposed action:** retain current rule scope. |
| [Multi-code per-operation consolidation & source-only ops](../../migration.md#3-why-diagnostic-counts-differ) | 155 | 134 | Net `+21` (`+24` consolidation across `AppService`, `DataFactory`, `Solutions`, `Advisor`, `ContainerApps` and `-5` source-only in `Search`/`deploymentStacks`, plus `+2` minor overlap). **Coverage status:** covered (granularity difference). **Proposed action:** no code change recommended. |

**Raw-count reconciliation:** **`155 - 302 = (0 - 168) + (155 - 134) = -168 + 21 = -147`** (see combined reconciliation in [umbrella report](../../migration.md#3-why-diagnostic-counts-differ)).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Disallow explicit status codes outside `{200, 201, 202, 204, default}` | Covered | All violating ARM projects caught across `default`, `get`, and `patch` policies (including `BillingBenefits` `PATCH 404`); multi-code GET/PATCH operations emit `1` consolidated warning instead of `N`. |

## NOTES

- **Inputs:** Shared 490/490 pre-suppression assessment on `216ccf8e69` / `6eeeaa99` — see [umbrella NOTES](../../migration.md#notes).
