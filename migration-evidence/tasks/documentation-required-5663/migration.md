# Migration report: Documentation quality and parameter descriptions

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/9e03f00be50eb31a81c14cd9a86315883698bde5/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [ParameterDescriptionRequired](https://github.com/Azure/azure-openapi-validator/blob/e1b8b207a196cf2fc288593efec22e6e38ab98d5/packages/rulesets/src/spectral/az-common.ts#L410-L423), [DescriptionMustNotBeNodeName / R3011](https://github.com/Azure/azure-openapi-validator/blob/e1b8b207a196cf2fc288593efec22e6e38ab98d5/packages/rulesets/src/native/legacyRules/DescriptionMustNotBeNodeName.ts), and [DescriptiveDescriptionRequired](https://github.com/Azure/azure-openapi-validator/blob/e1b8b207a196cf2fc288593efec22e6e38ab98d5/packages/rulesets/src/spectral/az-common.ts#L398-L409).
- **TypeSpec rules:** [@azure-tools/typespec-azure-core/documentation-required](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-core/src/rules/require-docs.ts). Each member has a different check slice; missing-doc model/enum/union/operation checks must not inflate parameter coverage.
- **Implementation PR:** [Azure/typespec-azure#5663](https://github.com/Azure/typespec-azure/pull/5663)

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings | Percentage   | TypeSpec impacted projects | TypeSpec spec files |
| ------------------------------ | ------------------------------- | ------------ | -------------------------- | ------------------- |
| 7841                           | 9648                            | Not assessed | 171                        | 4342                |

The exact source/check-location union is 9,648 groups: 8,351 uninformative, ten empty, and 1,287 undocumented-parameter default groups. All are independently valid under their actual source predicates. Three empty parameter groups belong to both quality and parameter members and count once. Detailed current events and semantic receiving/template/parameter owners are recovered; full source-to-emitted-schema correspondence remains a distinct semantic limit.

## Why diagnostic counts differ

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                         |
| -------------------------------- | ------- | -------- | --------------------------------------------------------------------------------------------------- |
| Equivalent cases                 | 1       | 1        | Confirmed SQL image subtotal only; complete source/emission check identities are not certified.     |
| Swagger False positives          | 0       | -        | All 7,841 retained actual schema/name/description groups independently satisfy the original check.  |
| TypeSpec False Positives         | -       | 0        | All 9,648 included source/check groups independently satisfy their scoped predicates.               |
| Functional issues                | 0       | 4        | Confirmed Swagger selector responsibility: four traced empty emitted descriptions.                  |
| TypeSpec Improvements            | -       | 1288     | 1,287 missing-parameter groups plus one source-only blank; name-only contributions are not guessed. |
| Grouped cases (all observations) | 7841    | 9648     | Exact independently valid location/check totals, not a complete paired-defect count.                |
| Raw diagnostics                  | 88500   | 9792     | Includes actual quality/default parameter families and suppressions; excludes other default checks. |

## One-sided cases

| Disposition                                                                                       | Swagger-only | TypeSpec-only |
| ------------------------------------------------------------------------------------------------- | ------------ | ------------- |
| **Swagger False positives**                                                                       | 0            | 0             |
| **TypeSpec False Positives**                                                                      | 0            | 0             |
| **Functional issues - Swagger**                                                                   | 0            | 4             |
| &nbsp;&nbsp;Truthy selector skips four traced empty emitted descriptions                          | 0            | 4             |
| **Functional issues - TypeSpec**                                                                  | 0            | 0             |
| **TypeSpec Improvements**                                                                         | 0            | 1288          |
| &nbsp;&nbsp;Actual undocumented parameter receiving/operation owners                              | 0            | 1287          |
| &nbsp;&nbsp;Source-only ResourceHealth blank augmentation                                         | 0            | 1             |
| **Needs investigation**                                                                           | Not assessed | 5             |
| &nbsp;&nbsp;Five known Network blank groups; complete instance-to-emission matching not certified | 0            | 5             |
| &nbsp;&nbsp;Remaining source/schema name correspondence; owners/events are present                | Not assessed | Not assessed  |
| **Outside comparison scope**                                                                      | 0            | 0             |
| **Total (unique observed cases)**                                                                 | Not assessed | Not assessed  |

The known non-name one-sided subtotal is exactly 1,297: 1,287 default parameter groups and ten blank groups. The blank groups comprise four selector defects, one source-only group and five attribution-pending groups. Remaining name correspondence is not manufactured from 107 shared projects. See [current conclusions](refresh-assessment.md) for member scope and examples.

## Function-level coverage

| Swagger behavior                                                                                                               | TypeSpec outcome and limit                                                                                                                                                                                                                                                                                                           |
| ------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [ParameterDescriptionRequired](members/ParameterDescriptionRequired/migration.md): global parameter descriptions               | **Different and additional source coverage.** Object inputs are skipped by the string-only Swagger function. Exact current receiving/sourceProperty/template/operation owners identify 1,290 parameter groups; 1,287 default and three explicit blank. Eight parameter uninformative events belong to name quality, not this member. |
| [DescriptionMustNotBeNodeName](members/DescriptionMustNotBeNodeName/migration.md): normalized name/description and placeholder | **Covered source predicate; incomplete emitted correspondence.** 8,351 valid current groups. Ordinary authored names can differ from JSON names; parameters use HTTP names and operations account for HTTP verbs. Status properties skip name quality, not explicit blanks.                                                          |
| [DescriptiveDescriptionRequired](members/DescriptiveDescriptionRequired/migration.md): explicitly blank descriptions           | **Covered and stronger selector.** Ten groups/32 events; four traced empty emitted fields are skipped by the Swagger truthy selector. One source-only augmentation and five Network groups have distinct scope/attribution limits.                                                                                                   |
| Discriminator sibling traversal                                                                                                | **Deferred broader missing-doc behavior.** The model loop returns at an excluded discriminator rather than continuing; later siblings are skipped. Issue #6440 closed not-planned does not retire the behavior or establish a current zero defect count.                                                                             |
| Template/generic/sourceProperty instances and encoded payload names                                                            | **Owners recovered, wire identity still separate.** Semantic Type IDs distinguish receiving instances at one location; neither source locations, doc text nor resolveUsages flags prove exact emitted definition/visibility/flattened-property/enum-value identity.                                                                  |

## Notes

- **All-project cause accounting:** [156 differing projects and member slices](documentation-causes.md) separate uninformative name residuals, default parameter owners and blank dispositions. Every signed row links exact source/schema targets; residual matching stays explicitly Not assessed.

- **Population scope:** 490/490 successful ARM source programs; zero metadata failures. Source `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, compiler 1.18.1, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`. The source program is not a version projection; selected-version Swagger and source-only findings remain distinct.
- **TypeSpec impact and files:** 4,342 actual unique spec/shared compiler input files in the complete capture, not 4,338 project-owned snapshot files or diagnostic-bearing files.
- **Revisions and run policy:** completed historical-216 full-3 supplies these results. Canonical diagnostic multisets reconcile with observational metadata, including configured and suppressed channels. All fifteen package payloads/2,965 members and immutable baseline before/after passed. No production source changed and no Swagger was regenerated.
- **Recovery:** [https://github.com/msyyc/typespec-azure/releases/tag/migration-unassessed-20261229-native](https://github.com/msyyc/typespec-azure/releases/tag/migration-unassessed-20261229-native) and [complete shared packet](https://github.com/msyyc/typespec-azure/releases/download/migration-unassessed-20261229-native/historical-216-native-semantic.zip); fresh download hash, safe extraction and all 1,637 indexed files/490 project channels passed. Twenty representative downloaded common controls passed; these are saved-packet audits and representative controls, not a regenerated corpus.
- **Acceptance:** target-rule evidence does not establish default activation, green CI, approval of stronger policy, or migration acceptance.
- **Count basis:** 9,792 scoped raw = 8,387 quality + 1,405 default parameter events; 9,648 groups = 8,361 quality + 1,287 default parameter groups; 171 impacted projects. Parameter member separately has 1,427 raw/1,290 groups/47 projects. Its 22 raw/three empty groups already occur in quality; never add them twice.
- **Excluded context:** complete unfiltered rule total 19,647 raw/19,452 source/check-location groups/224 projects. Excluded 9,855 raw are default non-parameter checks. Current target/receiving/template/sourceProperty owners exist for the included parameter contribution; the old November 1,027 direct/1,609 unresolved-owner bounds are historical, not the current total. Of the 1,290 parameter groups, 267 have a captured selected-operation owner join and 1,023 do not. Those joins are not emitted-parameter identity; absence of a join alone does not prove an authored target is outside the selected version.
- **Difference:** grouped `7841 - 9648 = -1807`; raw `88500 - 9792 = 78708`. Source/check locations and member/JSON-path groups are different domains. The complete project inclusion ledger retains source excesses; a signed number is not defect matching.
- **Correspondence limit:** the SQL `ColumnDataType.image` source/schema witness gives one confirmed common subtotal. Remaining emitted definition/property/enum-value identity and same-check relationships are not certified. Common names, matching doc text and a selected endpoint do not establish those identities; exact source owners are not missing.
- **Blank/source policy:** four empty emitted fields expose the Swagger truthy-selector defect; ResourceHealth augmentation is source-only. Five Network groups have 27 semantic instances; three parameter groups/22 raw are now exactly attributed within those five, not five additional parameter groups.
- **Evidence:** [current full-population ledger](current-case-ledger.json), [assessment](current-assessment.json), [current conclusions](refresh-assessment.md), [retained code/schema examples](evidence-details.md). Full same-check recall remains Not assessed. No blanket equivalence or source traversal retirement follows.
- **Tracking:** preserve [Azure/typespec-azure#6440](https://github.com/Azure/typespec-azure/issues/6440) and separate [Azure/azure-rest-api-specs#48090](https://github.com/Azure/azure-rest-api-specs/pull/48090). The companion consumer/CI/default-activation unknowns are separate, not reasons to discard the complete corpus.

- **Percentage:**Not assessed;oneSQLcommonwitnessdoesnotcertifyremainingemittedcheckidentities.
- **Raw difference:**88500-9792=78708;completequality/default-parameterunion,not unfiltered19647.

- **Signed project accounting:** Swagger excess 81077; TypeSpec excess 2369; 334 equal-count projects. Complete raw rows remain in the current case ledger; opposite project differences are not cancelled.
