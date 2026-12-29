# Migration report: anonymous parameter and type checks

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`AvoidAnonymousParameter`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/anonymous-body-parameter.md), [`AvoidAnonymousTypes`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/packages/rulesets/src/spectral/functions/avoid-anonymous-schema.ts).
- **TypeSpec rules:** [`no-unnamed-types`](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-core/src/rules/no-unnamed-types.ts).
- **Implementation PR:** [Azure/typespec-azure#5551](https://github.com/Azure/typespec-azure/pull/5551)

Members: [parameters](members/AvoidAnonymousParameter/migration.md) and
[types](members/AvoidAnonymousTypes/migration.md). The related ARM
`arm-no-record` predicate is not a measured second owner in this group.

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings | Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | ---------: | -------------------------: | ---------------------------: |
|                             19 |                              46 |     26.32% |                         18 |                           23 |

## Why diagnostic counts differ

Five independently valid response cases have the same selected operation,
method, status, concrete source body and retained Swagger schema. The remaining
14 original cases are named dictionary parameters or properties that the
selected Core naming predicate does not reject.

The 41 other TypeSpec findings enforce unnamed source-model/union policy in
projects with no captured original-rule finding. They are valid additional
source checks, not evidence of missed Swagger warnings or full emission parity.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                                                                 |
| -------------------------------- | ------: | -------: | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |       5 |        5 | Same-check response correspondences; actual selected-operation and canonical schema witnesses are retained for all five.                                                    |
| Swagger False positives          |       0 |        - | All 19 original groups retain independently assessed applicable parameter/schema violations.                                                                                |
| TypeSpec False Positives         |       - |        0 | All 46 groups are independently valid under the assessed TypeSpec source naming policy.                                                                                     |
| Functional issues                |      14 |        0 | Five request dictionaries and nine property dictionaries lack the selected Core predicate; related ARM ownership is not credited as measured coverage.                      |
| TypeSpec Improvements            |       - |       41 | Additional source-model/union naming checks, including the SDK-only CustomLocations case; no original-rule finding occurs in these projects.                                |
| Grouped cases (all observations) |      19 |       46 | Swagger: 5 common + 14 one-sided; TypeSpec: 5 common + 41 one-sided.                                                                                                        |
| Raw diagnostics                  |      37 |       46 | Swagger: 23 matched response occurrences + 14 dictionary occurrences. TypeSpec: 6 configured + 40 suppressed, with 5 matched response checks + 41 additional source checks. |

The Network response schemas contribute 20 raw Swagger observations but only
two original operation/response cases. Sharing one source model does not merge
the two operation-targeted TypeSpec checks.

## One-sided cases

The complete partition contains **14 Swagger-only**, **41 TypeSpec-only** and
**5 common** groups. No case remains unclassified for this selected-rule
comparison.

| Disposition                                                                         | Swagger-only | TypeSpec-only |
| ----------------------------------------------------------------------------------- | -----------: | ------------: |
| **Swagger False positives**                                                         |            0 |             0 |
| **TypeSpec False Positives**                                                        |            0 |             0 |
| **Functional issues - Swagger**                                                     |            0 |             0 |
| **Functional issues - TypeSpec**                                                    |           14 |             0 |
| &nbsp;&nbsp;Named dictionary request parameters                                     |            5 |             0 |
| &nbsp;&nbsp;Named dictionary properties                                             |            9 |             0 |
| **TypeSpec Improvements**                                                           |            0 |            41 |
| &nbsp;&nbsp;Additional source naming policy without a captured original counterpart |            0 |            40 |
| &nbsp;&nbsp;SDK-only CustomLocations source model                                   |            0 |             1 |
| **Needs investigation**                                                             |            0 |             0 |
| **Outside comparison scope**                                                        |            0 |             0 |
| **Total (unique observed cases)**                                                   |       **14** |        **41** |

The source-only classification describes the assessed diagnostic comparison. It
does not claim that every additional source type is un-emitted, nor that Swagger
must implement the broader TypeSpec policy. The dictionaries remain known gaps;
keep [Azure/typespec-azure#6441](https://github.com/Azure/typespec-azure/issues/6441)
and its ARM/data-plane shape limits visible.

## Function-level coverage

| Swagger behavior                                                   | TypeSpec outcome and limit                                                                                                                                                                                                                                                      |
| ------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Anonymous request-body object or template argument                 | **Supported source expressions are checked.** The [parameter member](members/AvoidAnonymousParameter/migration.md) has five valid named Record dictionaries and zero selected Core counterparts, so its scoped recall is 0%.                                                    |
| Anonymous response object/dictionary                               | **Covered for all five observed original response groups.** API Management, DeveloperHub, HDInsight and two Network operations have concrete response-body and selected-schema witnesses in [the completed correspondence](numeric-correspondence.md#response-correspondences). |
| Definition dictionary properties                                   | **Not supplied by the selected Core predicate.** Nine original groups remain uncovered; actual Record-property examples and related but unmeasured ARM ownership are retained in [the historical source evidence](policy-evidence.md#nested-dictionary-valued-properties).      |
| Data-plane Record parameters/properties and inline `allOf` objects | **Outside this corpus claim or an untested boundary.** The measured population is ARM. No numerical ARM result establishes data-plane coverage or every inline composition branch.                                                                                              |
| Inline source models/unions/enums/scalars and SDK overrides        | **Additional source policy.** The 41 default-family groups are independently valid source findings, not 41 additional matched original schema violations.                                                                                                                       |

## Notes

- **Count basis:** Original member + project + canonical JSON target, retaining distinct checks; TypeSpec semantic check + actual callback/source owner context. The five response matches use concrete source-body and selected-operation witnesses, not model names or equal totals.
- **TypeSpec impact and files:** 18 compiling projects have scoped observed configured or captured suppressed diagnostics; 23 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4342` is retained only as historical assessment provenance, not as an impacted-file count.
- **Percentage:** Proposed Swagger baseline recall, `5 / (5 + 14) = 26.32%`. The types member is `5 / 14 = 35.71%`; the parameter member is `0 / 5 = 0%`. Additional TypeSpec source checks do not inflate the numerator.
- **Difference:** Coverage bookkeeping: `19 - 46 = -27`. The engines retain different grouping domains outside the proven common subset; this subtraction is not a matched defect count.
- **Raw difference:** `37 - 46 = -9 = 18 repeated-input occurrences + 14 uncovered dictionaries - 41 additional source checks`. Both project-level directions remain visible: Swagger-higher 32, TypeSpec-higher 41; 466 projects have equal raw counts.
- **Population scope:** 490/490 source programs and metadata packets succeeded, with zero source/metadata failures. Source-program and selected-version Swagger scopes are not generally identical; the five claimed matches have individually aligned witnesses.
- **Revisions and run policy:** source `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, compiler 1.18.1, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`; frozen original Swagger baseline, configured and captured suppressed checks. This is saved-evidence reanalysis, not a new corpus or Swagger generation.
- **Validation:** Seven focused correspondence regressions cover equal-count recovery, shared-model distinct operations, wrong versions, missing semantic relationships, ambiguous bodies, unrelated checks and different methods. Existing canonical source/artifact controls and complete capture/public-recovery gates retain their assessed identities.
- **Evidence:** [Completed same-check correspondence and signed causes](numeric-correspondence.md), [portable complete inputs and partition](numeric-correspondence.json), [whole-population assessment](complete-assessment.md), [original target/source-owner case ledger](complete-cases.json), [complete signed project inventory](signed-cause-ledger.json) and [public capture packet](https://github.com/msyyc/typespec-azure/releases/tag/migration-unassessed-20261229-native). Known gaps and reviewer acceptance remain separate from a measured percentage.
