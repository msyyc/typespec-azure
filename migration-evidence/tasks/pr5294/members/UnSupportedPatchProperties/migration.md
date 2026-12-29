# Migration report: UnSupportedPatchProperties

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`UnSupportedPatchProperties`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/un-supported-patch-properties.md) ([code](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/packages/rulesets/src/spectral/functions/validate-patch-body-param-properties.ts)).
- **TypeSpec rules:** [`no-unsafe-patch-body-properties`](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/no-unsafe-patch-body-properties.ts).
- **Implementation PR:** [Azure/typespec-azure#5294](https://github.com/Azure/typespec-azure/pull/5294)

This assessment uses the production original observations.

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |                                           Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | ---------------------------------------------------: | -------------------------: | ---------------------------: |
|                             60 |                              62 | 98.33% (confirmed-valid reported-check-group recall) |                         22 |                           33 |

## Why diagnostic counts differ

Groups retain the original member, exact check, project, version, route, reported
schema parent/pointer and concrete fields within that parent. Required/default/visibility and layout/immutable checks
are never merged by a location. A common overlap group has at least one proved
valid same-check source field and operation witness. Source endpoint counts remain separate.
The first five rows can overlap and must not be added.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                                                                                                                             |
| -------------------------------- | ------: | -------: | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |      59 |       59 | Same-check original reported groups; exact members, field candidates and source edges are preserved in [cases](../../numeric-cases.json). This is not a raw-warning bijection.                                                          |
| Swagger False positives          |      46 |        - | Forty-six actual resolved reference properties are readOnly or immutable, as the original requirement permits; [independent decisions](../../case-analysis.md).                                                                         |
| TypeSpec False Positives         |       - |        0 | Actual source predicate, request payload and target witnesses establish validity; Search's literal dotted leaf is resolved separately.                                                                                                  |
| Functional issues                |       1 |        0 | Original required check groups not equivalently detected by the selected TypeSpec checks. These are coverage gaps, not a count of source-code bugs. [Member-specific causes](../../case-analysis.md). No policy retirement is approved. |
| TypeSpec Improvements            |       - |        0 | Independently valid source-check groups without an original edge. Broader defaults, arrays, lifecycle/source-operation scope and comparison targets are additional source enforcement, not approval of full parity.                     |
| Grouped cases (all observations) |     106 |       62 | Original domain = 59 matched + 47 one-sided. Source domain = 59 matched endpoints + 3 one-sided.                                                                                                                                        |
| Raw diagnostics                  |     106 |       62 | Actual production original occurrences and configured/captured suppressed scoped source warnings. Repetition, reporting reduction and excluded message families are retained in [the signed ledger](../../signed-reconciliation.json).  |

Matching grouped totals do not imply individual diagnostics pair, and shared keys
do not establish operation-level, path-level, or API-version-level parity.

## One-sided cases

The graph retains **47 Swagger-only** observed groups and
**3 TypeSpec-only** source groups. Parent rows partition
these observations; indented mechanisms are not additional cases.

| Disposition                                                                                                                                   | Swagger-only | TypeSpec-only |
| --------------------------------------------------------------------------------------------------------------------------------------------- | -----------: | ------------: |
| **Swagger False positives**                                                                                                                   |           46 |             0 |
| &nbsp;&nbsp;Forty-six actual resolved reference properties are readOnly or immutable, as the original requirement permits                     |           46 |             0 |
| **TypeSpec False Positives**                                                                                                                  |            0 |             0 |
| **Functional issues - Swagger**                                                                                                               |            0 |             0 |
| **Functional issues - TypeSpec**                                                                                                              |            1 |             0 |
| &nbsp;&nbsp;Writable reserved field original check not equivalently reported; [exact cases](../../case-analysis.md)                           |            1 |             0 |
| **TypeSpec Improvements**                                                                                                                     |            0 |             0 |
| **Needs investigation**                                                                                                                       |            0 |             0 |
| **Outside comparison scope**                                                                                                                  |            0 |             3 |
| &nbsp;&nbsp;Unselected or removed source operation/property, or SDK-only route without an emitted counterpart; exact scope witnesses retained |            0 |             3 |
| **Total (unique observed cases)**                                                                                                             |       **47** |         **3** |

_Comparison limit (overlapping, not additional cases):_ reported groups with
multiple concrete fields retain all candidate paths. Recall means detection of
at least one valid violation in that group, not every member field. No unknown
field pairing is relabeled as zero, and no original required gap leaves the denominator.

## Function-level coverage

| Swagger behavior                                                     | TypeSpec outcome and limit                                                                                                                                                                                                                                                                        |
| -------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Writable root id/name/type/location and properties.provisioningState | **Partial.** 59/60 valid groups detected. Forty-six reference-backed properties satisfy the documented readOnly/immutable exemption. Seventy-six additional lifecycle-immutable source warnings are outside this dedicated member. [Cases](../../case-analysis.md#un-supported-patch-properties). |

## Notes

- **Count basis:** 60 independently valid original groups and 62 independently valid source groups; 0 pending source decisions, counted from persisted case validity. 3 valid source-only groups are outside the selected emitted comparison, including SDK-only roots. Every production reported parent/pointer remains distinct. Only true within-parent reporting ambiguity is existential. Exact field-level or raw-callback bijection is not the claimed metric.
- **TypeSpec impact and files:** 22 compiling projects have scoped observed configured or captured suppressed diagnostics; 33 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4342` is retained only as historical assessment provenance, not as an impacted-file count.
- **Percentage:** 59/60 = 98.33%, confirmed-valid reported-check-group recall. Only proved same-check edges enter the numerator; extra source findings do not inflate it.
- **Difference:** 60 - 62 = -2; same Coverage operands, with explicitly different grouped domains. This bookkeeping difference is not an individual-defect gap.
- **Raw difference:** 106 - 62 = 44; every project, member, direction, repeated input and source-only contribution is in [signed reconciliation](../../signed-reconciliation.json).
- **Population scope:** All 490 canonical and metadata projects succeeded. Selected original and source operation witnesses align their own version. Staging evaluates 652 retained inputs with zero failures and no compilation/emission; production/staging baselines remain separate.
- **Revisions and run policy:** Frozen report `1c6913783c29108d925b787c9df0cb2f009b052d`; source `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, compiler 1.18.1, Azure 0.74, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`. The whole 16-owner capture retains 10797 configured and 18268 suppressed diagnostics; these are not PATCH totals. Source-library filtering, callback targets and authored suppression policy are unchanged.
- **Validation:** [Focused identity/adjudication regressions and report/member/link checks](../../validation.json). Original violating/compliant control receipts are retained at their own historical scope; they are not fresh coverage. Coordinator publication and committed-link verification remain separate.
- **Evidence:** [Complete original/source cases](../../numeric-cases.json), [semantic causes and source/schema examples](../../case-analysis.md), [provenance, controls and claim limits](../../evidence-details.md).
