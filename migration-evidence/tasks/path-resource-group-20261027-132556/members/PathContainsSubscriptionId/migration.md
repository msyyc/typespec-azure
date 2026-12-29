# Migration report: `PathContainsSubscriptionId`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`PathContainsSubscriptionId`](https://github.com/Azure/azure-openapi-validator/blob/18a7944e7fc3155e8ef1498665465ed5f455f54a/docs/path-contains-subscription-id.md).
- **TypeSpec rules:** [`use-scope-path-standard-name`](https://github.com/Azure/typespec-azure/blob/991c7ec6bd093ab253ab4a4af27e3425525c99d2/packages/typespec-azure-resource-manager/src/rules/use-scope-path-standard-name.ts), subscription predicate.
- **Implementation PR:** [Azure/typespec-azure#5859](https://github.com/Azure/typespec-azure/pull/5859)

Member of the [scope-name assessment](../../migration.md).

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |     Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | -------------: | -------------------------: | ---------------------------: |
|                              0 |                               0 | Not applicable |                          0 |                            0 |

## Why diagnostic counts differ

The metadata audit finds zero positive subscription operation/member contexts.
Exact single-member recovery also attributes every actual raw event to the
resource-group predicate; no raw subscription event remains.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                                                                                                                   |
| -------------------------------- | ------: | -------: | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |       0 |        0 | Empty positive context sets; no corpus recall denominator.                                                                                                                                                                    |
| Swagger False positives          |       0 |        - | No observed member finding.                                                                                                                                                                                                   |
| TypeSpec False Positives         |       - |        0 | No positive subscription context.                                                                                                                                                                                             |
| Functional issues                |       0 |        0 | No corpus-positive required mismatch.                                                                                                                                                                                         |
| TypeSpec Improvements            |       - |        0 | No additional subscription context.                                                                                                                                                                                           |
| Grouped cases (all observations) |       0 |        0 | Exact predicate-based metadata association, not raw message attribution.                                                                                                                                                      |
| Raw diagnostics                  |       0 |        0 | All 31 combined-rule raw events have unique source operations with only the resource-group predicate and identical selected-version counterparts. This is a complete recorded raw slice, not zero inferred from equal totals. |

Matching grouped totals do not imply raw diagnostics pair or establish recall
for a member without positive baseline cases.

## One-sided cases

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

The injected neither/resource-group-only/subscription-only/both controls
distinguish the predicates: the subscription-only control has one subscription
context; both has two independent contexts on one operation. These controls are
not added to production corpus totals.

## Function-level coverage

| Swagger behavior                                            | TypeSpec outcome and limit                                                                                                                        |
| ----------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| Missing/wrong/literal subscription value                    | **Covered by executed controls only.** Canonical `subscriptionId` and absent scope pass; serialized `@path` names are checked in both directions. |
| Case-insensitive canonical occurrence anywhere in full path | **Covered predicate/control.** A canonical occurrence elsewhere exempts this member; not an approved stricter per-occurrence policy.              |
| A-only/B-only/both/neither and activation                   | **Covered controls.** Two checks stay independent despite one public rule/suppression ID; same ARM and method/template restrictions as the group. |

## Notes

- **Count basis:** Zero independently positive subscription contexts and zero raw subscription events in the audited recorded corpus. [Recovery](../../scope-member-recovery.json) attributes all 31 actual raw events to uniquely witnessed resource-group-only operations; hidden suppressions remain outside this capture.
- **TypeSpec impact and files:** 0 compiling projects have scoped observed configured or captured suppressed diagnostics; 0 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4251` is retained only as historical assessment provenance, not as an impacted-file count.
- **Percentage:** Not applicable: zero valid Swagger denominator. Executed controls do not establish corpus prevalence or recall.
- **Difference:** Comparable positive contexts `0 - 0 = 0`.
- **Raw difference:** Recorded member slice `0 - 0 = 0`; no positive corpus recall denominator.
- **Population scope:** Same 487-project production source/selected-version scope as the group.
- **Revisions and run policy:** Same recorded capture working tree, artifact/core closure and published source as the group; no hidden-warning capture or new run.
- **Validation:** Historical canonical and injected discriminating controls retained. Dependency-free recovery replays the retained subscription-only and group-only controls and rejects raw allocation of the both-check control. No compilation was rerun.
- **Evidence:** [Group normalization, source identity and original receipts](../../migration.md#notes); no blanket equivalence or migration acceptance.
