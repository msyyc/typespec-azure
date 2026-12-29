# Migration report: ARM scope-path standard names

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`PathContainsResourceGroup`](https://github.com/Azure/azure-openapi-validator/blob/18a7944e7fc3155e8ef1498665465ed5f455f54a/docs/path-contains-resource-group.md), [`PathContainsSubscriptionId`](https://github.com/Azure/azure-openapi-validator/blob/18a7944e7fc3155e8ef1498665465ed5f455f54a/docs/path-contains-subscription-id.md).
- **TypeSpec rules:** [`use-scope-path-standard-name`](https://github.com/Azure/typespec-azure/blob/991c7ec6bd093ab253ab4a4af27e3425525c99d2/packages/typespec-azure-resource-manager/src/rules/use-scope-path-standard-name.ts).
- **Implementation PR:** [Azure/typespec-azure#5859](https://github.com/Azure/typespec-azure/pull/5859)

Members: [resource-group names](members/PathContainsResourceGroup/migration.md)
and [subscription names](members/PathContainsSubscriptionId/migration.md).

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |                             Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | -------------------------------------: | -------------------------: | ---------------------------: |
|                             31 |                              31 | 100% (operation/member-context recall) |                          3 |                            6 |

## Why diagnostic counts differ

The proven common unit is `(member policy, project, case-preserved full path,
eligible HTTP method)`. Source HTTP metadata establishes naming violations
independently; exact selected-version path/method and local-reference evidence
then establishes correspondence. This is not project overlap or message-based
member attribution.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                          |
| -------------------------------- | ------: | -------: | ------------------------------------------------------------------------------------------------------------------------------------ |
| Equivalent cases                 |      31 |       31 | DataMigration 26, Network 3, Advisor 2; complete metadata/reference comparison has no missing or extra contexts.                     |
| Swagger False positives          |       0 |        - | Repeated references do not invalidate the affected paths.                                                                            |
| TypeSpec False Positives         |       - |        0 | All 31 operation/member contexts violate the tested predicate.                                                                       |
| Functional issues                |       0 |        0 | No required naming mismatch found in these contexts.                                                                                 |
| TypeSpec Improvements            |       - |        0 | More warnings per path reflect method granularity, not added defects.                                                                |
| Grouped cases (all observations) |      31 |       31 | Normalized operation/member contexts; conservative Swagger file-independent path keys remain 15, not 31 original diagnostics.        |
| Raw diagnostics                  |      43 |       31 | DataMigration 11/26, Network 30/3, Advisor 2/2. Configured target-selected output only; no exhaustive suppression-inclusive capture. |

Matching grouped totals do not imply raw diagnostics pair. The proven
operation/member-context relation is restricted to the recorded scope and version.

## One-sided cases

The exact audited comparable context sets have no one-sided member.

| Disposition                       | Swagger-only | TypeSpec-only |
| --------------------------------- | -----------: | ------------: |
| **Swagger False positives**       |            0 |             0 |
| **TypeSpec False Positives**      |            0 |             0 |
| **Functional issues - Swagger**   |            0 |             0 |
| **Functional issues - TypeSpec**  |            0 |             0 |
| **TypeSpec Improvements**         |            0 |             0 |
| **Needs investigation**           |            0 |             0 |
| **Outside comparison scope**      |            0 |             0 |
| **Total (unique observed cases)** |        **0** |         **0** |

DataMigration authors this actual parameter in `DataMigrationServiceOps`:

```typespec
/** Name of the resource group */
@path
@segment("resourceGroups")
@key
groupName: string;
```

Its selected Swagger path
`/subscriptions/{subscriptionId}/resourceGroups/{groupName}/providers/Microsoft.DataMigration/services/{serviceName}`
has GET/PUT/PATCH/DELETE. One Swagger path report corresponds to four verified
TypeSpec operation/member contexts. Across 11 owning paths the audit expands to
26 contexts; raw `11 - 26 = -15` is count-only, not 15 TypeSpec improvements.

Network's `SwapResource.tsp` uses the same noncanonical `groupName` in
`Legacy.ExtensionOperations`. Two exact paths ending in `cloudServiceSlots` and
`cloudServiceSlots/{singletonResource}` have respectively GET and GET/PUT.
Each path occurs through 15 retained reference/input chains: 30 Swagger
observations, three operation/member contexts on both sides, three TypeSpec
warnings. Raw `30 - 3 = +27` is reference multiplicity, not 27 false positives.
The [source/schema/path tables](https://github.com/msyyc/typespec-azure/blob/7dba87855868edd47d279cd717a5869b06176597/migration-evidence/tasks/path-resource-group-20261027-132556/runs/combined-native-20261029-cycle0/evidence-details.md)
retain each operation and owning document.

## Function-level coverage

| Swagger behavior                        | TypeSpec outcome and limit                                                                                                                                                                                                                                                                           |
| --------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Canonical resource-group path parameter | **Covered in 31 audited contexts.** Missing/wrong/literal values warn; absent scope and canonical `resourceGroupName` pass. Resource-group and subscription checks remain separate even on one operation.                                                                                            |
| Canonical subscription parameter        | **Covered by executed controls; no corpus-positive recall evidence.** The metadata audit assigns zero positive subscription contexts. Exact single-member source/selected-operation witnesses attribute all 31 recorded raw events to resource-group checks and zero to subscription checks.         |
| Case and serialized names               | **Covered under the recorded predicate.** Full paths are lowercased; a canonical occurrence anywhere in the full path exempts that member. Tests exercise serialized `@path` names in both directions and mixed repeated segments. This does not approve a stricter occurrence-by-occurrence policy. |
| ARM/method/template/activation          | **Scoped.** Provider metadata and concrete GET/PUT/PATCH/DELETE are required; POST/HEAD and template declarations are excluded. One suppression ID covers both predicates; ARM `all` enables the rule, recommended `resource-manager` disables it.                                                   |

## Notes

- **Count basis:** The 31 validated operation/member contexts are a justified expansion of 15 Swagger path keys, not a relabeling of 43 raw reports. [Saved-evidence recovery](scope-member-recovery.json) additionally joins each raw event to exactly one source operation with exactly one violating member predicate and an identical selected-version operation. All 31 raw events belong to resource-group checks; subscription has zero. No diagnostic message is parsed. This does not allocate a multi-check event by location or supply hidden suppressed findings.
- **TypeSpec impact and files:** 3 compiling projects have scoped observed configured or captured suppressed diagnostics; 6 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4251` is retained only as historical assessment provenance, not as an impacted-file count.
- **Percentage:** Proposed operation/member-context recall `31 / (31 + 0) = 100%` in this audited source/selected-version scope. Zero subscription positives gives no separate subscription recall denominator.
- **Difference:** Valid comparable contexts `31 - 31 = 0`.
- **Raw difference:** `43 - 31 = +12 = 27 - 15`. Absolute discrepancy 42; 485 equal projects comprise Advisor plus 484 zero-finding projects. The old main report's claim of two equal nonzero projects is not supported by the raw receipts.
- **Population scope:** 487 successful production ARM projects, zero failures; specs `2cd3c5dd6d00a5f53214fe594afd2aef3f44d3f9`, baseline `swagger-arm-20261026-2cd3c5dd`, `frozen-reference`. No staging or later 490-project totals are added.
- **Revisions and run policy:** The capture recorded working-tree base `01b7dd62704dfbbf2632b7ef609e377bd815f5ea`, diff/artifact identities and core `ea154bb3228988d8d6f179dabd8a51d36bcfccc4` (compiler `1.17.0`). Published source `991c7ec6bd093ab253ab4a4af27e3425525c99d2` has the exact rule hash `eddd6c83902686685190a9808af9dcb53b7f2661a0d1e65c9fba46a37be55261` from the artifact-provenance receipt. Do not substitute the separate earlier publication-inputs base/core or call this a new-head run. Authored suppressions retained; no exhaustive hidden-warning capture.
- **Validation:** Historical 38 focused cases, 682 ARM tests, nine ruleset tests, nine injected controls, four normalization controls, four compiled snippets, recovery and A/B review receipts remain at their assessed identity. Dependency-free recovery verified all 31 raw/source/selected-operation identities and independently replayed the retained group-only/subscription-only controls. The both-check control is deliberately rejected for raw allocation. No linter or compilation was rerun.
- **Evidence:** [Operation comparison](https://github.com/msyyc/typespec-azure/blob/7dba87855868edd47d279cd717a5869b06176597/migration-evidence/tasks/path-resource-group-20261027-132556/runs/combined-native-20261029-cycle0/receipts/combined-operation-comparison.json), [artifact provenance](https://github.com/msyyc/typespec-azure/blob/7dba87855868edd47d279cd717a5869b06176597/migration-evidence/tasks/path-resource-group-20261027-132556/runs/combined-native-20261029-cycle0/receipts/artifact-provenance.json), [member audit](https://github.com/msyyc/typespec-azure/blob/7dba87855868edd47d279cd717a5869b06176597/migration-evidence/tasks/path-resource-group-20261027-132556/runs/combined-native-20261029-cycle0/operation-member-audit/summary.json), and [historical pre-combination report](https://github.com/msyyc/typespec-azure/blob/7dba87855868edd47d279cd717a5869b06176597/migration-evidence/tasks/path-resource-group-20261027-132556/migration-resource-group-only-before-combination-20261029.md). No blanket migration acceptance is asserted.
