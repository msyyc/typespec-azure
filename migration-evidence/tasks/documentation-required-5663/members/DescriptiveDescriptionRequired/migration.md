# Migration report: DescriptiveDescriptionRequired

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/9e03f00be50eb31a81c14cd9a86315883698bde5/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [DescriptiveDescriptionRequired](https://github.com/Azure/azure-openapi-validator/blob/e1b8b207a196cf2fc288593efec22e6e38ab98d5/packages/rulesets/src/spectral/az-common.ts#L398-L409).
- **TypeSpec rules:** [@azure-tools/typespec-azure-core/documentation-required](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-core/src/rules/require-docs.ts), only `empty`. See the [main report](../../migration.md).
- **Implementation PR:** [Azure/typespec-azure#5663](https://github.com/Azure/typespec-azure/pull/5663)

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings | Percentage     | TypeSpec impacted projects | TypeSpec spec files |
| ------------------------------ | ------------------------------- | -------------- | -------------------------- | ------------------- |
| 0                              | 10                              | Not applicable | 4                          | 4342                |

Ten exact blank source/check groups/32 raw: four traced empty emitted fields skipped by the Swagger truthy selector, one source-only ResourceHealth augmentation, five Network groups with incomplete instance-to-emission attribution. Three of the Network groups/22 raw are exactly parameter-owned and shared with that member.

## Why diagnostic counts differ

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                           |
| -------------------------------- | ------- | -------- | --------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 | 0       | 0        | Confirmed common subtotal; zero genuine original violations makes recall Not applicable for zero-denominator members. |
| Swagger False positives          | 0       | -        | Independent actual-schema validity; production zero does not certify documentation compliance.                        |
| TypeSpec False Positives         | -       | 0        | Actual message family and semantic owner establish independent source validity.                                       |
| Functional issues                | 0       | 4        | Swagger selector defect for the blank member; no guessed affected count for deferred source traversal.                |
| TypeSpec Improvements            | -       | 1        | Confirmed additional source-check subtotal, not a complete inferred unmatched name count.                             |
| Grouped cases (all observations) | 0       | 10       | Source/check-location/member scope; shared blank parameter groups count once in the main union.                       |
| Raw diagnostics                  | 0       | 32       | Actual scoped families; unfiltered 19,647 belongs to the complete rule context only.                                  |

## One-sided cases

| Disposition                       | Swagger-only | TypeSpec-only |
| --------------------------------- | ------------ | ------------- |
| **Swagger False positives**       | 0            | 0             |
| **TypeSpec False Positives**      | 0            | 0             |
| **Functional issues - Swagger**   | 0            | 4             |
| **Functional issues - TypeSpec**  | 0            | 0             |
| **TypeSpec Improvements**         | 0            | 1             |
| **Needs investigation**           | 0            | 5             |
| **Outside comparison scope**      | 0            | 0             |
| **Total (unique observed cases)** | 0            | 10            |

Ten exact blank source/check groups/32 raw: four traced empty emitted fields skipped by the Swagger truthy selector, one source-only ResourceHealth augmentation, five Network groups with incomplete instance-to-emission attribution. Three of the Network groups/22 raw are exactly parameter-owned and shared with that member.

Current independent owner counts replace old November parameter-owner bounds. Member comparisons do not allocate shared warnings from aggregate equality.

## Function-level coverage

| Swagger behavior                                                                                                          | TypeSpec outcome and limit                                                                                                                                                                                                                                                                                                           |
| ------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [ParameterDescriptionRequired](../ParameterDescriptionRequired/migration.md): global parameter descriptions               | **Different and additional source coverage.** Object inputs are skipped by the string-only Swagger function. Exact current receiving/sourceProperty/template/operation owners identify 1,290 parameter groups; 1,287 default and three explicit blank. Eight parameter uninformative events belong to name quality, not this member. |
| [DescriptionMustNotBeNodeName](../DescriptionMustNotBeNodeName/migration.md): normalized name/description and placeholder | **Covered source predicate; incomplete emitted correspondence.** 8,351 valid current groups. Ordinary authored names can differ from JSON names; parameters use HTTP names and operations account for HTTP verbs. Status properties skip name quality, not explicit blanks.                                                          |
| [DescriptiveDescriptionRequired](../DescriptiveDescriptionRequired/migration.md): explicitly blank descriptions           | **Covered and stronger selector.** Ten groups/32 events; four traced empty emitted fields are skipped by the Swagger truthy selector. One source-only augmentation and five Network groups have distinct scope/attribution limits.                                                                                                   |
| Discriminator sibling traversal                                                                                           | **Deferred broader missing-doc behavior.** The model loop returns at an excluded discriminator rather than continuing; later siblings are skipped. Issue #6440 closed not-planned does not retire the behavior or establish a current zero defect count.                                                                             |
| Template/generic/sourceProperty instances and encoded payload names                                                       | **Owners recovered, wire identity still separate.** Semantic Type IDs distinguish receiving instances at one location; neither source locations, doc text nor resolveUsages flags prove exact emitted definition/visibility/flattened-property/enum-value identity.                                                                  |

## Notes

- **Differing member causes:** [complete project/member account](../../documentation-causes.md) and [exact cause/target ledger](../../documentation-cause-ledger.json). Main raw rows and each differing member slice reconcile separately; blank-parameter overlaps are not added twice.

- **Count basis:**0 independentlyvalidSwaggergroups/10 independentlyvalidTypeSpecsource-checklocationgroups;0/32 raw.
- **TypeSpec impact and files:**4impactedprojects;4342 actualcompilerinputfiles across the full490population,notdiagnosticfiles or4338project-onlysnapshotpaths.
- **Percentage:**Not applicable;zero valid original denominator.
- **Difference:**0-10=-10;differentlocationdomains,not missingdefectcardinality.
- **Raw difference:**0-32=-32;completefamily/member scoped raw,not unfiltered19647.
- **Population scope:**490/490 successfulARMsourceprograms;selected-versionSwagger versus unprojected source;zero metadata failures.
- **Revisions and run policy:**source216ccf8e69c96faa956791399edc4fe648bd70d9/corec2b1bf62972de761df5aefe4337d611dc5e25c34/compiler1.18.1/specs6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/source-target-only-frozen-reference/configured+suppressed;completefull3used.
- **Evidence:**[current union/owner ledger](../../current-case-ledger.json),[current assessment](../../current-assessment.json),[controls and source/schema limits](../../refresh-assessment.md),[main report](../../migration.md).
- **Recovery:**all1637 indexedpublicsharedfiles/490 raw+semanticprojectchannels and20 representativedownloadedcontrols passed. This is saved-evidence recovery,not regeneration/wholeCI/default/acceptance.
- **Member/union limits:**threeemptyparametergroups/22 raw belong to both parameter and blank members and count once inmain. Parameterdefault1287 groups/1405 raw adds to quality8361 groups/8387 raw. Source/receiving/template/parameterowners recovered;emittedparameter/definition/property/enum-value identities remain separate.267 parametergroups have selected-operationownerjoins;1023lack that join,not proof of version exclusion.
- **Semantic/tracking limits:**fourtracedemptyemitteddescriptions expose Swagger truthy-selector false negatives;onesource-onlyResourceHealthaugmentation andfiveNetworkblankgroups/27instances retain distinct limits. Discriminator-return sibling behavior/issueAzure/typespec-azure#6440 is not retired. Companionconsumer/CI/policyapproval remain separate.

- **Signed project accounting:** Swagger excess 0; TypeSpec excess 32; 486 equal-count projects. Complete raw rows remain in the current case ledger; opposite project differences are not cancelled.
