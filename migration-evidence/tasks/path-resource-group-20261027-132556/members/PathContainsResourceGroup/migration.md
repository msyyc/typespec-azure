# Migration report: `PathContainsResourceGroup`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`PathContainsResourceGroup`](https://github.com/Azure/azure-openapi-validator/blob/18a7944e7fc3155e8ef1498665465ed5f455f54a/docs/path-contains-resource-group.md).
- **TypeSpec rules:** [`use-scope-path-standard-name`](https://github.com/Azure/typespec-azure/blob/991c7ec6bd093ab253ab4a4af27e3425525c99d2/packages/typespec-azure-resource-manager/src/rules/use-scope-path-standard-name.ts), resource-group predicate.
- **Implementation PR:** [Azure/typespec-azure#5859](https://github.com/Azure/typespec-azure/pull/5859)

Member of the [scope-name assessment](../../migration.md).

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |                             Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | -------------------------------------: | -------------------------: | ---------------------------: |
|                             31 |                              31 | 100% (operation/member-context recall) |                          3 |                            6 |

## Why diagnostic counts differ

The common operation/member context uses exact project, path and eligible method,
not diagnostic-message attribution.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                                                                       |
| -------------------------------- | ------: | -------: | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |      31 |       31 | All positive source and selected-version metadata contexts belong to this predicate.                                                                                              |
| Swagger False positives          |       0 |        - | Reference repetition retains genuine bad path names.                                                                                                                              |
| TypeSpec False Positives         |       - |        0 | Source predicate witnesses confirm all comparable contexts.                                                                                                                       |
| Functional issues                |       0 |        0 | No required naming mismatch in audited contexts.                                                                                                                                  |
| TypeSpec Improvements            |       - |        0 | Method expansion is count granularity, not added checks.                                                                                                                          |
| Grouped cases (all observations) |      31 |       31 | 15 Swagger path keys expand to 31 verified eligible operation contexts.                                                                                                           |
| Raw diagnostics                  |      43 |       31 | Each raw event has a unique source operation, one violating resource-group predicate and an identical selected-version counterpart; no message parsing or multi-check allocation. |

Matching grouped totals do not imply raw diagnostics pair or establish parity
outside the exact operation/member and version scope.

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

DataMigration's `@segment("resourceGroups") groupName: string` exposes 26
operation contexts from 11 paths. Network repeats two bad paths through reference
chains but exposes three contexts. Advisor supplies two matching controls.
These are the [group's two count-only mechanisms](../../migration.md#one-sided-cases).

## Function-level coverage

| Swagger behavior                                                | TypeSpec outcome and limit                                                                                                                    |
| --------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| Missing/wrong/literal group name and serialized `@path` names   | **Covered within the assessed predicate.** Source/test/control matrix and all positive contexts are retained in the group.                    |
| Canonical/absent scope and full-path case-insensitive exception | **Covered controls.** A canonical occurrence elsewhere in a repeated path exempts the whole member; no stronger occurrence policy is claimed. |
| Audience, methods, templates and activation                     | **Scoped.** Concrete ARM GET/PUT/PATCH/DELETE; generic/non-ARM/POST/HEAD exclusions; one shared suppression ID.                               |

## Notes

- **Count basis:** 31 independently valid and matched operation/member contexts. [Exact single-member recovery](../../scope-member-recovery.json) additionally attributes all 31 raw events to this predicate, preserving their actual source operation and selected path/method/version.
- **TypeSpec impact and files:** 3 compiling projects have scoped observed configured or captured suppressed diagnostics; 6 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4251` is retained only as historical assessment provenance, not as an impacted-file count.
- **Percentage:** Proposed scoped context recall `31 / (31 + 0) = 100%`.
- **Difference:** Valid contexts `31 - 31 = 0`.
- **Raw difference:** `43 - 31 = +12 = +27 - 15`, under the recorded configured corpus scope. This is raw occurrence multiplicity, not 12 missing checks.
- **Population scope:** Same 487-project production source/selected-version scope as the group; no failed projects.
- **Revisions and run policy:** Same frozen working-tree/artifact/core identity and published source as the group; no exhaustive suppression capture or later-head relabeling.
- **Validation:** Historical violating/compliant/template/serialized-name controls and review receipts retained. Dependency-free recovery checks each source/selected/raw relation and retained single-member controls, while rejecting the ambiguous both-check raw control. No compilation was rerun.
- **Evidence:** [Group receipts and exact source hash](../../migration.md#notes); all original member links and independent context normalization are retained.
