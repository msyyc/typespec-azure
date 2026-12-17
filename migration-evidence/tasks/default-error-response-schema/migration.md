# DefaultErrorResponseSchema migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/use-standard-error` is assessed against Swagger linter [`DefaultErrorResponseSchema`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/default-error-response-schema.md). Original migration linter PR: [Azure/typespec-azure#5451](https://github.com/Azure/typespec-azure/pull/5451).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed with zero compilation failures or exclusions against pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99`. Reported diagnostics are individual default-payload findings (`5,119` selected-rule diagnostics minus `450` `missingErrorResponse` and `40` explicit-only payload checks = `4,629`; rule is disabled by default in `resource-manager.ts`, with `0` suppressed diagnostics across the `144` inspected projects).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |            762 |           4,629 |

**Assessed coverage:** The `762` Swagger observations occupy `273` project/path/method contexts. Captured TypeSpec structural-default diagnostics match **268 / 273 (98.2%)** contexts across **18 / 19** overlapping projects, with **5 / 5 remaining structural misses** caused by inherited library operations (`Legacy.Operations<..., CustomError>`, tracked in [Azure/typespec-azure#6446](https://github.com/Azure/typespec-azure/issues/6446)). The TypeSpec linter also reports `4,248` stricter custom-default findings and `113` source-only operations; `HEAD` exemptions and unmarked malformed defaults remain documented limits.

**Analysis:** Forensic context-level reconciliation accounts for 100% of the `762 - 4,629 = -3,867` count gap with zero residual. Landing [Azure/typespec-azure#6446](https://github.com/Azure/typespec-azure/issues/6446) closes all `5` inherited-operation misses (`273 / 273` = 100% contexts and `19 / 19` projects); refresh this report after `#6446` is resolved. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Grouped Swagger contexts use exact `(project, path, HTTP method)` tuples; both columns use the section 2 default-payload scope.

| Difference (with evidence) | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [`Network` input-associated repetition](evidence-details.md#repeated-input-associated-swagger-observations) | 528 / 39 | 39 | Malformed defaults are recognized (`39` vs. `39`); `+489` additional observations are Swagger multi-file repetition. **Coverage status:** covered. **Proposed action:** no code change recommended. |
| [Inherited provider library operations (`Legacy.Operations`, `5` real misses)](evidence-details.md#inherited-library-operations-are-not-lint-targets) | 5 / 5 | 0 | `WorkBookOperations`, `DeviceProvisioningServices`, `HDInsight`, `IoTHub`, and `subscriptions` supply custom errors to `Legacy.Operations`; library `locationContext` drops diagnostics on `target: operation`. **Coverage status:** missing TypeSpec coverage. **Proposed action:** tracked in [Azure/typespec-azure#6446](https://github.com/Azure/typespec-azure/issues/6446). |
| [Stricter standard-model identity (`CommonTypes.ErrorResponse`)](evidence-details.md#full-population-accounting) | 0 / 0 | 4,248 | Custom default models contain required `error.code`/`error.message` properties (passing Swagger) but warn under TypeSpec's exact standard-model identity policy. **Coverage status:** stricter TypeSpec policy. **Proposed action:** retain standard-model check. |
| [SDK override declarations (`client.tsp`)](residual-evidence.md#sdk-overrides) | 0 / 0 | 46 | Authored SDK customizations outside the emitted HTTP service graph. **Coverage status:** source-scope population difference. **Proposed action:** retain source-scope check. |
| [Declarations unavailable in selected latest API version](residual-evidence.md#version-availability) | 0 / 0 | 67 | Older/removed API-version declarations evaluated in unprojected source mode. **Coverage status:** source-scope population difference. **Proposed action:** retain unprojected source check. |

*(Another `229` authored contexts have `1` diagnostic from each linter and cancel.)*

**Raw-count reconciliation:** **`762 - 4,629 = (528 - 39) + (5 - 0) + (0 - 4,248) + (0 - 46) + (0 - 67) = +489 + 5 - 4,248 - 46 - 67 = -3,867`** (per-project Swagger-higher excess `4`; TypeSpec-higher excess `3,871`; `0` unresolved residual; [project-accounting.csv](project-accounting.csv)).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Marked default response lacks schema or nested `error`/`code`/`message` | Covered for linted marked defaults | Discriminating controls and `268 / 273` matched corpus contexts ([evidence-details.md](evidence-details.md#predicate-and-member-matrix)). |
| Standard `CommonTypes.ErrorResponse` and supported aliases/nullables | Compliant | Owning tests, injected ARM-template control, and documentation examples pass. |
| Custom default has `error`/`code`/`message` properties | Stricter TypeSpec policy | Standard model identity is required (`4,248` stricter findings). |
| Inherited library operation has a malformed default (`Legacy.Operations`) | Missing — open issue ([Azure/typespec-azure#6446](https://github.com/Azure/typespec-azure/issues/6446)) | `5` real corpus misses. |
| `HEAD` operations or unmarked malformed defaults | Missing Swagger scope | Control-verified limits ([evidence-details.md](evidence-details.md#predicate-and-member-matrix)). |

## NOTES

- **Inputs:** Candidate snapshot ([candidate.json](candidate.json)) and pinned `6eeeaa99` baseline ([inputs.json](inputs.json)); rule identical on `origin/main` `c626402264`.
- **Counting evidence:** [assessment.json](assessment.json), [assets.json](assets.json), [residual-evidence.md](residual-evidence.md), [project-accounting.csv](project-accounting.csv), [difference-groups.md](difference-groups.md).
- **Validation:** 490/490 projects assessed (suppression inspection covered `144` affected projects); rule enabled in ARM `all` and disabled (`false`) in `@azure-tools/typespec-azure-rulesets/resource-manager`.
- **Follow-ups:** [Azure/typespec-azure#6446](https://github.com/Azure/typespec-azure/issues/6446); refresh this report after the linked issue is resolved.
