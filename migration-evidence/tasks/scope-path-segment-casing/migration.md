# SubscriptionsAndResourceGroupCasing migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/scope-path-segment-casing` is assessed against Swagger linter [`SubscriptionsAndResourceGroupCasing`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/subscriptions-and-resource-group-casing.md). Original migration linter PR: [Azure/typespec-azure#5681](https://github.com/Azure/typespec-azure/pull/5681).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed with zero compilation failures or exclusions against pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99`. Reported diagnostics are individual occurrences within the unprojected source comparison scope, with exhaustive pre-suppression capture across all 490 programs (`49` configured + `0` suppressed = `49`; `0` unmatched configured findings).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |             34 |              49 |

**Assessed coverage:** **7 / 7 (100.0%)** exact project overlap (`0` Swagger-only; `0` TypeSpec-only; `483 / 490` equal at `0`). Every violating path (`34` unique paths) is flagged by TypeSpec, with `15` additional per-operation diagnostics on multi-verb paths.

**Analysis:** `scope-path-segment-casing` fixes two bugs in Swagger's `path-segment-casing.ts` (avoiding prefix false positives like `/SubscriptionsHistory` and checking repeated segments beyond the first occurrence). One template-traversal bug (`scope-path-segment-casing.ts` lacks `isTemplateDeclarationOrInstance`, causing duplicate warnings on concrete aliases and false warnings when an alias overrides a bad template route) is tracked in [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438). See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Both columns use the section 2 source scope and exhaustive pre-suppression policy.

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [Per-path (Swagger) vs. per-operation (TypeSpec) reporting on multi-verb paths (`4` projects)](evidence-details.md#1-per-path-vs-per-operation-multiplicity) | 22 | 37 | Across `resources` (`7` paths -> `15` ops, `-8`), `deploymentScripts` (`4` -> `7`, `-3`), `deployments` (`8` -> `11`, `-3`), and `SerialConsole` (`3` -> `4`, `-1`), Swagger reports once per `$.paths` key while TypeSpec reports once per HTTP operation sharing that path. The other `3` violating projects (`Maintenance` `7`, `PolicyInsightsApi` `3`, `AlertRulesIncidentsApi` `2`) match 1:1 (`12` vs. `12`). **Coverage status:** covered (granularity difference). **Proposed action:** no code change for granularity; track template-guard fix in [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438). |

**Raw-count reconciliation:** **`34 - 49 = (22 - 37) + (12 - 12) = -15`** (`486 / 490` equal counts; Swagger-higher excess `0`; TypeSpec-higher excess `15`; `0` unresolved residual; [evidence-details.md](evidence-details.md)).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Enforce exact lower-camel-case `subscriptions` and `resourceGroups` path segments | Covered | Splits `httpOperation.path` on `/` and checks exact segments case-insensitively (`scope-path-segment-casing.ts:29-42`), matching `7 / 7` violating ARM projects. |
| Avoid prefix-segment FPs (`/SubscriptionsHistory`), check repeated segments, and ignore path parameter identifiers (`/{Subscriptions}`) | Improved over Swagger | Verified by `scope-path-segment-casing.test.ts` (fixes Swagger `indexOf` substring and first-match bugs). |
| Project-defined operation templates & overridden alias routes | Open issue ([Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438)) | `scope-path-segment-casing.ts` lacks `isTemplateDeclarationOrInstance(operation)` (warns twice on template aliases and still warns on overridden source routes). |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `216ccf8e69` (identical on `origin/main` `c626402264`; core `c2b1bf6297`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`).
- **Counting evidence:** [evidence-details.md](evidence-details.md), [`runs/run-1/coverage.json`](runs/run-1/coverage.json), [`runs/run-1/coverage.md`](runs/run-1/coverage.md), [`runs/run-1/manifest.json`](runs/run-1/manifest.json).
- **Validation:** 490/490 projects assessed; rule enabled in ARM `all` and disabled (`false`) in `@azure-tools/typespec-azure-rulesets/resource-manager`.
- **Follow-ups:** [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438); refresh this report after the linked issue is resolved.
