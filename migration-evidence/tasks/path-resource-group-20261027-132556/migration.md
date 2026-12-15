# ARM scope-path standard name migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/use-scope-path-standard-name` is assessed against Swagger linter rules:

- [`PathContainsResourceGroup`](https://github.com/Azure/azure-openapi-validator/blob/18a7944e7fc3155e8ef1498665465ed5f455f54a/docs/path-contains-resource-group.md) — [member report](members/PathContainsResourceGroup/migration.md)
- [`PathContainsSubscriptionId`](https://github.com/Azure/azure-openapi-validator/blob/18a7944e7fc3155e8ef1498665465ed5f455f54a/docs/path-contains-subscription-id.md) — [member report](members/PathContainsSubscriptionId/migration.md)

Original migration linter PR: [Azure/typespec-azure#5859](https://github.com/Azure/typespec-azure/pull/5859).

## 2. Coverage

Assessed across all **487 / 487** frozen production ARM projects (`0` failed or unassessed projects; rule enabled in ARM `all` and disabled in `@azure-tools/typespec-azure-rulesets/resource-manager`). Reported diagnostics are individual occurrences in source mode with authored suppressions retained (no suppression capture beyond configured output; `0` default-configured findings).

| Count | Swagger linter | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics | 43 | 31 |

**Analysis:** **Assessed coverage:** All **487** projects have `0` Swagger-only and `0` TypeSpec-only projects; **485 / 487** projects have equal raw counts (`2` matching non-zero projects with `2` diagnostics each, plus `483` zero-finding projects). Only two projects (`DataMigration` and `Network`) differ in raw diagnostic count. Using independently verified `(member policy, project, case-preserved full path, HTTP method)` contexts, both linters cover the exact same **31** affected operation/member checks for `PathContainsResourceGroup`. The frozen historical corpus contains `0` `PathContainsSubscriptionId` observations, so subscription naming is verified by discriminating controls rather than corpus-positive observations, and per-member TypeSpec raw attribution remains unassessed. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Grouped Swagger counts below use verified `(project, case-preserved full path, HTTP method)` check contexts (preserving two independent naming failures on one operation if both occur). Grouping preserves distinct checks and does not assert universal equivalent-defect normalization. Both columns retain section 2's inclusion and suppression policy.

| Difference (with evidence) | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | analysis |
| --- | --- | ---: | --- |
| [`DataMigration`: per-path vs. per-operation multiplicity](runs/combined-native-20261029-cycle0/evidence-details.md#datamigration-method-multiplicity) | 11 / 26 | 26 | `11` Swagger linter path findings cover `26` eligible HTTP operations (GET/PUT/PATCH/DELETE), each reported once by the TypeSpec linter (`-15`). **Coverage status:** covered. **Proposed action:** none (expected path vs. operation reporting granularity). |
| [`Network`: repeated Swagger reference chains](runs/combined-native-20261029-cycle0/evidence-details.md#network-reference-multiplicity) | 30 / 3 | 3 | `30` Swagger linter observations repeat `2` owning paths across verified reference chains; those `2` paths contain the `3` eligible operations reported by the TypeSpec linter (`+27`). **Coverage status:** covered. **Proposed action:** none (expected reference-chain multiplicity). |

**Raw-count reconciliation:** `43 - 31 = +12 = +27` (`Network` reference-chain multiplicity: `30 - 3`) `- 15` (`DataMigration` per-operation vs. per-path multiplicity: `11 - 26`) `+ 0` (unresolved). The remaining `2` Swagger linter and `2` TypeSpec linter diagnostics match 1-for-1 across equal-count projects. Per-project directional excesses are `+27` Swagger-higher and `-15` TypeSpec-higher (`42` absolute discrepancy).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Resource-group path segment naming (`PathContainsResourceGroup`) | Covered | Missing, wrong, and literal values detected; canonical `{resourceGroupName}` or absent segment accepted. Verified across 487 ARM projects and [member report](members/PathContainsResourceGroup/migration.md). |
| Subscription path segment naming (`PathContainsSubscriptionId`) | Covered by controls; zero corpus observations | Independently detected including supported template customizations; canonical `{subscriptionId}` or absent segment accepted. No corpus-positive example in frozen snapshot; see [member report](members/PathContainsSubscriptionId/migration.md). |
| Both naming failures on one operation | Covered | Emits two distinguishable warnings on the same authored operation under one public rule ID. |
| Full-path canonical occurrence exception & serialized `@path` overrides | Covered | Case-insensitive canonical-occurrence exception preserved; serialized `@path` overrides checked in both directions. |
| Operation applicability and activation | Covered | Concrete ARM provider GET/PUT/PATCH/DELETE operations checked; POST/HEAD, non-ARM services, and generic declarations excluded. Enabled in ARM `all`, disabled in `resource-manager`; one `#suppress` covers both checks. |

## NOTES

- **Inputs:** Report-only rewrite reusing verified observations at source `991c7ec6bd093ab253ab4a4af27e3425525c99d2` (PR [#5859](https://github.com/Azure/typespec-azure/pull/5859), rule unchanged on `main`), shared Swagger baseline `swagger-arm-20261026-2cd3c5dd` (specs `2cd3c5dd6d00a5f53214fe594afd2aef3f44d3f9`), `--baseline-policy frozen-reference`, source-program scope.
- **Counting evidence:** [Evidence appendix](runs/combined-native-20261029-cycle0/evidence-details.md), [coverage report](runs/combined-native-20261029-cycle0/coverage.md), [claim map](runs/combined-native-20261029-cycle0/claim-map.json), [PathContainsResourceGroup member](members/PathContainsResourceGroup/migration.md) (43 raw Swagger), [PathContainsSubscriptionId member](members/PathContainsSubscriptionId/migration.md) (0 raw Swagger; TypeSpec per-member raw attribution unassessed). Historical pre-combination report retained at [migration-resource-group-only-before-combination-20261029.md](migration-resource-group-only-before-combination-20261029.md).
- **Validation:** 38 focused rule tests, 682 ARM tests, 9 ruleset tests, 9 injected controls, 4 normalization controls, 4 compiled doc snippets, fresh-checkout recovery, and clean local/GitHub review checkpoints A & B passed; see [final-review-summary.json](runs/combined-native-20261029-cycle0/reviews/final-review-summary.json) and [fresh-checkout-recovery.json](runs/combined-native-20261029-cycle0/receipts/fresh-checkout-recovery.json).
