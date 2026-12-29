# Migration report: `XmsPageableForListCalls`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/9e03f00be50eb31a81c14cd9a86315883698bde5/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`XmsPageableForListCalls`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/xms-pageable-for-list-calls.md).
- **TypeSpec rules:** [`list-response-envelope`](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/list-response-envelope.ts), `missingList` and relevant `pagingMetadata` checks.
- **Implementation PR:** [Azure/typespec-azure#5379](https://github.com/Azure/typespec-azure/pull/5379)

Member of the [list envelope group](../../migration.md).

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |   Percentage | TypeSpec impacted projects | TypeSpec spec files |
| -----------------------------: | ------------------------------: | -----------: | -------------------------: | ------------------: |
|                            276 |                             280 | Not assessed |                         75 |                4342 |

## Why diagnostic counts differ

The original missing-list family has280 valid source groups. Three pagingMetadata events are retained in the shared612 ledger but are not assigned to this member. Optional paging API negative probes are separate semantic evidence.

| Comparison                       |      Swagger |     TypeSpec | Explanation                                                                                                            |
| -------------------------------- | -----------: | -----------: | ---------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 | Not assessed | Not assessed | Complete same-family source slice independently adjudicated; exact original-instance/policy matching remains separate. |
| Swagger False positives          |            0 |            - | Complete same-family source slice independently adjudicated; exact original-instance/policy matching remains separate. |
| TypeSpec False Positives         |            - |            0 | Complete same-family source slice independently adjudicated; exact original-instance/policy matching remains separate. |
| Functional issues                |            0 |            0 | Complete same-family source slice independently adjudicated; exact original-instance/policy matching remains separate. |
| TypeSpec Improvements            |            - |            0 | Complete same-family source slice independently adjudicated; exact original-instance/policy matching remains separate. |
| Grouped cases (all observations) |          276 |          280 | Complete same-family source slice independently adjudicated; exact original-instance/policy matching remains separate. |
| Raw diagnostics                  |          461 |          280 | Complete same-family source slice independently adjudicated; exact original-instance/policy matching remains separate. |

## One-sided cases

The original missing-list family has280 valid source groups. Three pagingMetadata events are retained in the shared612 ledger but are not assigned to this member. Optional paging API negative probes are separate semantic evidence. Original member predicates, controls, exemptions and representative cases remain in the directly linked [shared evidence](../../complete-assessment.md) and [retained differences](../../evidence-details.md). Exact unmatched counts remain Not assessed; independently valid source totals do not depend on that matching.

| Disposition                                                                        |                     Swagger-only |    TypeSpec-only |
| ---------------------------------------------------------------------------------- | -------------------------------: | ---------------: |
| **Swagger False positives**                                                        |                                0 |                0 |
| **TypeSpec False Positives**                                                       |                                0 |                0 |
| **Functional issues - Swagger**                                                    |                                0 |                0 |
| **Functional issues - TypeSpec**                                                   |                                0 |                0 |
| **TypeSpec Improvements**                                                          |                                0 |                0 |
| **Needs investigation**                                                            |                     Not assessed |     Not assessed |
| &nbsp;&nbsp;Valid sibling Pricings_List needs comparison-applicability attribution | [1](../../sibling-validity.json) |                0 |
| &nbsp;&nbsp;Source metadata predicates and selected Swagger operation matching     |                     Not assessed |     Not assessed |
| **Outside comparison scope**                                                       |                                0 |                0 |
| **Total (unique observed cases)**                                                  |                 **Not assessed** | **Not assessed** |

## Function-level coverage

| Swagger behavior                           | TypeSpec outcome and limit                                                                                                                                                                       |
| ------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Collection GET declares pageability        | **Related source check.** `missingList` rejects unmarked collection GETs, while actual `@list` operations drive paging checks. No literal wire-extension equivalence is implied.                 |
| Page items/next link metadata and names    | **Additional/check-specific scope.** Source checks require `@pageItems`/`@nextLink` and canonical naming; three observed metadata warnings must be attributed before member totals are complete. |
| Client, version, inheritance and templates | **Bounded.** Canonical tests cover these source forms; source-only diagnostics do not establish selected-version wire recall.                                                                    |

## Notes

- **Count basis:** Shared group context, not per-member attribution: actual semantic check targets and callback/source owner contexts; valid TypeSpec group bounds [612, 612]. Retain same-location distinct semantic instances and all original raw member occurrences.
- **TypeSpec impact and files:** Shared group context, not per-member attribution: 82 original-check diagnostic projects; 4,342 actual unique compiler input paths. Member-specific impacted projects are stated in Coverage.
- **Percentage:** Not assessed where exact retained source-to-selected-wire matching or an original-policy decision is unsupported. Independent source validity is not held unknown for this reason.
- **Difference:** Coverage bookkeeping: `276 - 280 = -4`. Different linter grouping domains require this arithmetic to remain bookkeeping, not exact matched defects or recall.
- **Raw difference:** Shared group context, not per-member attribution: `900 - 612 = 288 = 340 - 52`; 473 equal-count projects. Preserve both directions and excluded mixed-owner checks.
- **Population scope:** 490/490 source programs and metadata packets succeeded, with zero partial projects. Source-program and selected-version Swagger scopes remain distinct; this is not inferred projection parity.
- **Revisions and run policy:** source `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`; frozen original Swagger baseline; configured plus captured suppressed checks. Exact installed package/control/audit closure is retained in the public packet.
- **Evidence:** complete case ledger and source/semantic graph; exact source/property/HTTP witnesses, remaining policy/instance limits and original representative source/schema cases are linked below. No production code change or policy acceptance is inferred.

- **Complete capture:** 490/490 projects, zero source/metadata failures; 277 projects with B-family diagnostics were fully indexed and analyzed, with the other213 zero-warning projects retained. Canonical totals across all16 selected owners are10,797 configured and18,268 suppressed; these are not B-family contribution counts.
- **Closure and population:** source `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, compiler1.18.1, Azure packages0.74.0, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`. The source-program capture is not a projected same-version proof.
- **Inputs and integrity:** 4,342 actual compiler `.tsp` inputs. Original baseline before/after verification passed99,960 files/490 projects with unchanged identity and no Swagger generation. All15 installed payloads/2,965 members and all-file TypeSpec linter audit passed; 66 compatible controls passed.
- **Public packet:** [release](https://github.com/msyyc/typespec-azure/releases/tag/migration-unassessed-20261229-native) and [shared source-program asset](https://github.com/msyyc/typespec-azure/releases/download/migration-unassessed-20261229-native/historical-216-native-semantic.zip); 540,826,899 bytes, SHA256 `1423644705b71c7248f5907bd3a95e5a88eb34403f8f8f797c394d07af88b8c3`. Fresh download, safe extraction, all1,637 indexed shared files and all490 project channels passed audit. Twenty downloaded shared canonical/instrumented controls passed. This is verified saved-evidence recovery and representative replay, not another full corpus regeneration.
- **Attribution and policy:** independent validity does not require complete Swagger correspondence. Source Type IDs, callback owners, concrete template/sourceProperty owners and selected HTTP root contexts are retained. Equal property names, locations or JSON paths do not prove semantic-instance identity. Percentage remains Not assessed where exact same-check pairing or an original-policy decision is unsupported.
- **Detailed evidence:** [complete whole-population assessment](../../complete-assessment.md), [case/signed-count ledger](../../complete-cases.json) and retained original [evidence details](../../evidence-details.md). Existing historical reports/controls keep their original identities. Migration acceptance and any policy retirement remain reviewer decisions.
