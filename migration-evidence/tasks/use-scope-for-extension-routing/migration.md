# ExtensionResourcePathPattern migration

## 1. Scope

- **TypeSpec linter:** `@azure-tools/typespec-azure-resource-manager/use-scope-for-extension-routing`
- **Original Swagger linter:** [`ExtensionResourcePathPattern`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/extension-resource-path-pattern.md) (native validator rule `R4038`, `category: RPaaSViolation`)
- **Original migration linter PR:** [Azure/typespec-azure#5684](https://github.com/Azure/typespec-azure/pull/5684)

## 2. Coverage

Assessed across all **490 / 490** ARM TypeSpec projects in the frozen shared Swagger baseline (`swagger-arm-20261117-6eeeaa99`; `0` failed or unassessed projects; `0` diagnostics under default project configuration because the rule is enabled in ARM `all` and disabled in `@azure-tools/typespec-azure-rulesets/resource-manager`).

| Count | Swagger linter | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics | 0 | 698 |

**Analysis:** **Assessed coverage:** Swagger parity over ordinary ARM projects is **unassessed** in the production ARM baseline (`swagger-arm-20261117-6eeeaa99`), because `ExtensionResourcePathPattern` (`R4038`) is registered with `category: RPaaSViolation` and is **not evaluated** under standard `ARMViolation` production validation (`0` Swagger diagnostics reflects non-evaluation, not compliance). When `@azure-tools/typespec-azure-resource-manager/use-scope-for-extension-routing` is explicitly enabled across all 490 ARM projects, it reports `698` diagnostics across `46` projects — confirming that the rule must remain **opt-in / RPaaS-scoped** rather than enabled by default for ordinary ARM services. Semantic parity is verified via unit tests in `use-scope-for-extension-routing.test.ts`. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

| Difference (with evidence) | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | Analysis |
| --- | --- | ---: | --- |
| RPaaS-only Swagger registration (`category: RPaaSViolation`) vs. blanket explicit TypeSpec activation ([details](evidence-details.md#1-rpaas-audience-boundary-and-project-breakdown)) | 0 / 0 | 698 | `ExtensionResourcePathPattern` (`R4038`) is only selected in RPaaS validation profiles and is not executed in the production `ARMViolation` Swagger baseline (`0` evaluated findings). Explicit TypeSpec activation across all 490 ARM projects flags `698` hardcoded-scope extension paths across `46` projects (largest: `SecurityInsights` `172`, `AzureResilienceManagement` `159`, `Quota` `33`, `policy` `33`). **Coverage status:** unassessed against RPaaS Swagger corpus; unit-tested for RPaaS contract. **Proposed action:** keep opt-in for RPaaS services (or suppress non-RPaaS services in specs ruleset). |

**Signed reconciliation (`Swagger - TypeSpec`):** `0 - 698 = -698` = `-698` (RPaaS-only Swagger rule not executed in production ARM baseline vs. explicit TypeSpec activation across 490 ARM projects) `+ 0` (unresolved).

## 4. Function-level coverage

| Behavior | Result | Analysis |
| --- | --- | --- |
| Flag RPaaS extension resource paths using hardcoded scope prefixes instead of `{scope}` routing | Covered (unit-tested); RPaaS corpus parity unassessed | Verified via unit tests in `use-scope-for-extension-routing.test.ts` and exercises `698` real ARM hardcoded-scope extension paths across `46` projects. |
| Accept `{scope}`-routed extension resources and standard non-extension ARM resource paths | Covered | Verified across `444` compliant ARM projects (`0` diagnostics) and unit tests. |

## NOTES

- **Assessed revision & baseline:** `Azure/typespec-azure` `main` @ `216ccf8e69c96faa956791399edc4fe648bd70d9` (`core` @ `c2b1bf62972de761df5aefe4337d611dc5e25c34`, merged rule PR [#5684](https://github.com/Azure/typespec-azure/pull/5684)), pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99` (`msyyc/azure-rest-api-specs` `evidence/shared-swagger-baseline` @ `2c35e1f6a7139768b03234983ad201d8fefa4d0b`, specs commit `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`), `--baseline-policy frozen-reference`.
- **Audience limitation:** `ExtensionResourcePathPattern` (`R4038`) has `category: RPaaSViolation` in `azure-openapi-validator`; production ARM Swagger baseline `0` is non-evaluation, not zero violations.
- **Supporting evidence:** [evidence-details.md](evidence-details.md), [coverage.md](runs/run-1/coverage.md), [coverage.json](runs/run-1/coverage.json), [manifest.json](runs/run-1/manifest.json).
