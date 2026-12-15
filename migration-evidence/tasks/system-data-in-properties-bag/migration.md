# SystemDataInPropertiesBag migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/no-reserved-resource-property` is assessed against Swagger linter rule [`SystemDataInPropertiesBag`](https://github.com/Azure/azure-openapi-validator/blob/e1b8b207a196cf2fc288593efec22e6e38ab98d5/docs/system-data-in-properties-bag.md).
Original migration linter PR: [Azure/typespec-azure#5892](https://github.com/Azure/typespec-azure/pull/5892).

## 2. Coverage

Assessed across all **487 / 487** frozen ARM projects (`0` failed or unassessed projects; rule enabled in both ARM `all` and `@azure-tools/typespec-azure-rulesets/resource-manager`). Reported diagnostics are individual `systemData` check occurrences in source mode with authored suppressions retained (the shared rule's `billingData` check contributes `0` diagnostics; exhaustive pre-suppression capture across all 487 projects was not run, and pre-suppression companion proposal annotations are excluded from these frozen counts).

| Count | Swagger linter | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics | 0 | 1 |

**Analysis:** **Assessed coverage:** Immediate and inherited authored-name `systemData` checks inside recognized ARM resource `properties` bags are verified by canonical tests, actual-package controls, and **1** real source/schema-verified direct-bag violation in `DataBoxEdge` (`486` equal-zero projects, `1` TypeSpec-only project, `0` Swagger-only projects). Arbitrary recursive nested-object search, JSON-encoded aliases, and non-resource `properties` bags remain outside the approved TypeSpec linter policy (one older recursive embedded-envelope finding in `AzureDataTransfer` was intentionally retired). Comparable cross-engine defect totals and coverage percentages remain **unassessed** because the frozen corpus has `0` Swagger-positive observations (the pinned Swagger helper's first-child early-return bug missed `DataBoxEdge`). See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

The TypeSpec linter column counts observed diagnostics from the `systemData` check on the exact authored target; no grouping or normalization is applied. Both columns retain section 2's inclusion and suppression policy.

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [`DataBoxEdge` direct bag metadata (`DataBoxEdgeDeviceProperties.systemData`)](differences.md#databoxedge-direct-bag-metadata) | 0 | 1 | Direct `systemData` property exists in the selected `2023-12-01` resource bag and response schema. Pinned [Swagger helper](https://github.com/Azure/azure-openapi-validator/blob/e1b8b207a196cf2fc288593efec22e6e38ab98d5/packages/rulesets/src/spectral/functions/utils.ts#L293-L308) treats an empty search-result array as truthy and returns early after its first nonmatching child (confirmed code-backed false negative). **Coverage status:** covered by TypeSpec linter. **Proposed action:** retain check (do not reproduce Swagger bug); preserve published API via separate companion suppression. |

**Raw-count reconciliation:** `0 - 1 = -1 = -1` (`DataBoxEdge` direct-bag violation missed by Swagger linter's early-return helper bug) `+ 0` (unresolved). Directional per-project excesses are `0` Swagger-higher and `1` TypeSpec-higher (`486` equal-zero projects).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Immediate `systemData` in a recognized ARM resource `properties` bag | Covered | Verified by [canonical tests][tests], [actual-package controls][controls], and the [`DataBoxEdge` source/schema witness](differences.md#databoxedge-direct-bag-metadata). |
| Inherited resource bag members & case-insensitive authored names | Covered (broader casing than Swagger) | Three casing variants and inherited bag members report on the offending property ([tests][tests], [controls][controls]). |
| Standard resource envelope metadata & existing `billingData` check | Compliant / preserved | Standard `TrackedResource` envelope `systemData` accepted; existing `billingData` restriction preserved separately and not credited as `systemData` coverage. |
| Nested objects, collection elements, and embedded resource envelopes | Approved scope exclusion | Non-recursive by approved policy; see [retired `AzureDataTransfer` finding](differences.md#azuredatatransfer-embedded-connection-envelope). |
| JSON aliases (`@encodedName`) and non-resource `properties` bags | Outside approved policy | Authored-name ARM-resource policy excludes JSON-only aliases and arbitrary non-resource models ([controls][controls], [rule][rule]). |
| Authored suppression and default activation | Covered | Enabled in ARM `all` and `resource-manager`; suppressing `systemData` preserves `billingData` warnings ([controls][controls]). |
| Swagger recursive first-child search and emitted-definition counting | Intentionally not reproduced | Approved non-recursive scope and upstream helper bug preclude full output parity. |

## NOTES

- **Inputs:** Report-only rewrite reusing verified 487-project run at PR head [`ad01897b`](https://github.com/Azure/typespec-azure/commit/ad01897b347c00a353dbb3791671253f1916361d) (merged in [#5892](https://github.com/Azure/typespec-azure/pull/5892); core `8574d545`), frozen specs `2cd3c5dd`, sealed baseline `aceebb4ebf1a`; source scope, configured mode, explicit target activation. [Manifest](runs/fix5892-20261110/manifest.json), [inputs](runs/fix5892-20261110/inputs.json), [producer audit](producer-audit.json).
- **Counting evidence:** [Complete coverage](runs/fix5892-20261110/coverage.json), [observations](runs/fix5892-20261110/observations.json), [recount](runs/fix5892-20261110/summary.json), [diagnostic families](runs/fix5892-20261110/diagnostic-families.json), [per-project comparison](runs/fix5892-20261110/comparison.json).
- **Validation:** 147 focused tests across 5 suites, 8 actual-package controls, 37 applicable portable controls, builds, docs regeneration, format/lint, Chronus, and fresh recovery verification passed; see [local-validation.json](runs/fix5892-20261110/local-validation.json), [fresh-recovery.json](runs/fix5892-20261110/fresh-recovery.json), and [recovery.md](recovery.md).
- **Follow-ups:** Separate draft companion suppression proposal [Azure/azure-rest-api-specs#48080](https://github.com/Azure/azure-rest-api-specs/pull/48080) proposes 1 property-level suppression for `DataBoxEdgeDeviceProperties.systemData` from separate CI population (604/605 passing); not counted in frozen results ([causality report](companion-suppressions-20261110.md)).

[rule]: https://github.com/Azure/typespec-azure/blob/ad01897b347c00a353dbb3791671253f1916361d/packages/typespec-azure-resource-manager/src/rules/no-reserved-resource-property.ts
[tests]: https://github.com/Azure/typespec-azure/blob/ad01897b347c00a353dbb3791671253f1916361d/packages/typespec-azure-resource-manager/test/rules/no-reserved-resource-property.test.ts
[controls]: runs/fix5892-20261110/controls.json
