# Migration report: PatchPropertiesCorrespondToPutProperties

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`PatchPropertiesCorrespondToPutProperties`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/patch-properties-correspond-to-put-properties.md) ([code](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/packages/rulesets/src/spectral/functions/patch-properties-correspond-to-put-properties.ts)).
- **TypeSpec rules:** [`no-unsafe-patch-body-properties`](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/no-unsafe-patch-body-properties.ts).
- **Implementation PR:** [Azure/typespec-azure#5294](https://github.com/Azure/typespec-azure/pull/5294)

This assessment uses the separate staging original observations.

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |                                           Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | ---------------------------------------------------: | -------------------------: | ---------------------------: |
|                             72 |                             368 | 88.89% (confirmed-valid reported-check-group recall) |                         37 |                           46 |

## Why diagnostic counts differ

Groups retain the original member, exact check, project, version, route, reported
schema parent/pointer and concrete fields within that parent. Required/default/visibility and layout/immutable checks
are never merged by a location. A common overlap group has at least one proved
valid same-check source field and operation witness. Source endpoint counts remain separate.
The first five rows can overlap and must not be added.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                                                                                                                                  |
| -------------------------------- | ------: | -------: | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |      64 |       64 | Same-check original reported groups; exact members, field candidates and source edges are preserved in [cases](../../numeric-cases.json). This is not a raw-warning bijection.                                                               |
| Swagger False positives          |    1295 |        - | 1295 reported leaf-schema inequalities still have the corresponding PUT property or permitted dictionary path; whole-schema equality is not the documented presence requirement; [independent decisions](../../case-analysis.md).            |
| TypeSpec False Positives         |       - |        0 | Actual source predicate, request payload and target witnesses establish validity; Search's literal dotted leaf is resolved separately.                                                                                                       |
| Functional issues                |       8 |        0 | Original required check groups not equivalently detected by the selected TypeSpec checks. These are coverage gaps, not a count of source-code bugs. [Member-specific causes](../../case-analysis.md). No policy retirement is approved.      |
| TypeSpec Improvements            |       - |      242 | Independently valid source-check groups without an original edge. Broader defaults, arrays, lifecycle/source-operation scope and comparison targets are additional source enforcement, not approval of full parity.                          |
| Grouped cases (all observations) |    1367 |      368 | Original domain = 64 matched + 1303 one-sided. Source domain = 64 matched endpoints + 304 one-sided.                                                                                                                                         |
| Raw diagnostics                  |    1367 |      368 | Actual separate staging original occurrences and configured/captured suppressed scoped source warnings. Repetition, reporting reduction and excluded message families are retained in [the signed ledger](../../signed-reconciliation.json). |

Matching grouped totals do not imply individual diagnostics pair, and shared keys
do not establish operation-level, path-level, or API-version-level parity.

## One-sided cases

The graph retains **1303 Swagger-only** observed groups and
**304 TypeSpec-only** source groups. Parent rows partition
these observations; indented mechanisms are not additional cases.

| Disposition                                                                                                                                                                                 | Swagger-only | TypeSpec-only |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -----------: | ------------: |
| **Swagger False positives**                                                                                                                                                                 |         1295 |             0 |
| &nbsp;&nbsp;1295 reported leaf-schema inequalities still have the corresponding PUT property or permitted dictionary path; whole-schema equality is not the documented presence requirement |         1295 |             0 |
| **TypeSpec False Positives**                                                                                                                                                                |            0 |             0 |
| **Functional issues - Swagger**                                                                                                                                                             |            0 |             0 |
| **Functional issues - TypeSpec**                                                                                                                                                            |            8 |             0 |
| &nbsp;&nbsp;Original layout or PUT-mask property missing check not equivalently reported; [exact cases](../../case-analysis.md)                                                             |            8 |             0 |
| **TypeSpec Improvements**                                                                                                                                                                   |            0 |           242 |
| &nbsp;&nbsp;source-associated-resource-or-response-layout-versus-original-emitted-schema-layout; [source target and operation evidence](../../case-analysis.md)                             |            0 |           239 |
| &nbsp;&nbsp;recognized-ARM-body-safety-beyond-original-PUT-field-presence; [source target and operation evidence](../../case-analysis.md)                                                   |            0 |             3 |
| **Needs investigation**                                                                                                                                                                     |            0 |             0 |
| **Outside comparison scope**                                                                                                                                                                |            0 |            62 |
| &nbsp;&nbsp;Unselected or removed source operation/property, or SDK-only route without an emitted counterpart; exact scope witnesses retained                                               |            0 |            62 |
| **Total (unique observed cases)**                                                                                                                                                           |     **1303** |       **304** |

_Comparison limit (overlapping, not additional cases):_ reported groups with
multiple concrete fields retain all candidate paths. Recall means detection of
at least one valid violation in that group, not every member field. No unknown
field pairing is relabeled as zero, and no original required gap leaves the denominator.

## Function-level coverage

| Swagger behavior                                           | TypeSpec outcome and limit                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| ---------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| PATCH field presence in same-route PUT; missing PATCH body | **Partial.** 64/72 valid groups detected. Whole-schema equality is not the documented property-presence requirement. Eight valid PUT-specific gaps remain; missing-body witnesses include actual void types. [Cases](../../case-analysis.md#patch-properties-correspond-to-put-properties). The prior report records [Azure/typespec-azure#6445](https://github.com/Azure/typespec-azure/issues/6445) as closed/not planned; that is not approval to retire required gaps or claim parity. |
| Non-empty PATCH with missing same-route PUT body           | **Missing dedicated check.** The source rule selects an associated resource or PATCH/GET response; it does not validate PUT-body existence. This branch has no current staging observations, so no branch recall is claimed. Existing controls retain their own scope. [Predicate evidence](../../evidence-details.md).                                                                                                                                                                    |
| Body must contain at least one property                    | **Additional source enforcement.** Empty/non-object body checks require a recognized ARM resource PATCH. The Swagger linter counts body parameters rather than actual updatable properties; five source body-safety warnings include two matched missing-body cases. Other custom routes are not automatically covered.                                                                                                                                                                    |

## Notes

- **Count basis:** 72 independently valid original groups and 368 independently valid source groups; 0 pending source decisions, counted from persisted case validity. 62 valid source-only groups are outside the selected emitted comparison, including SDK-only roots. Every production reported parent/pointer remains distinct. Only true within-parent reporting ambiguity is existential. Exact field-level or raw-callback bijection is not the claimed metric.
- **TypeSpec impact and files:** 37 compiling projects have scoped observed configured or captured suppressed diagnostics; 46 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4342` is retained only as historical assessment provenance, not as an impacted-file count.
- **Percentage:** 64/72 = 88.89%, confirmed-valid reported-check-group recall. Only proved same-check edges enter the numerator; extra source findings do not inflate it.
- **Difference:** 72 - 368 = -296; same Coverage operands, with explicitly different grouped domains. This bookkeeping difference is not an individual-defect gap.
- **Raw difference:** 1367 - 368 = 999; every project, member, direction, repeated input and source-only contribution is in [signed reconciliation](../../signed-reconciliation.json).
- **Population scope:** All 490 canonical and metadata projects succeeded. Selected original and source operation witnesses align their own version. Staging evaluates 652 retained inputs with zero failures and no compilation/emission; production/staging baselines remain separate.
- **Revisions and run policy:** Frozen report `1c6913783c29108d925b787c9df0cb2f009b052d`; source `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, compiler 1.18.1, Azure 0.74, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`. The whole 16-owner capture retains 10797 configured and 18268 suppressed diagnostics; these are not PATCH totals. Source-library filtering, callback targets and authored suppression policy are unchanged.
- **Validation:** [Focused identity/adjudication regressions and report/member/link checks](../../validation.json). Original violating/compliant control receipts are retained at their own historical scope; they are not fresh coverage. Coordinator publication and committed-link verification remain separate.
- **Evidence:** [Complete original/source cases](../../numeric-cases.json), [semantic causes and source/schema examples](../../case-analysis.md), [provenance, controls and claim limits](../../evidence-details.md).
