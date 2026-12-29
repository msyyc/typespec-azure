# Migration report: `AvoidAnonymousTypes`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/9e03f00be50eb31a81c14cd9a86315883698bde5/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`AvoidAnonymousTypes`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/packages/rulesets/src/spectral/functions/avoid-anonymous-schema.ts).
- **TypeSpec rules:** [`no-unnamed-types`](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-core/src/rules/no-unnamed-types.ts).
- **Implementation PR:** [Azure/typespec-azure#5551](https://github.com/Azure/typespec-azure/pull/5551)

Member of the [anonymous group](../../migration.md).

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |   Percentage | TypeSpec impacted projects | TypeSpec spec files |
| -----------------------------: | ------------------------------: | -----------: | -------------------------: | ------------------: |
|                             14 |                              46 | Not assessed |                         18 |                4342 |

## Why diagnostic counts differ

The46 shared Core events are a group source-check inventory, not46 exclusively attributed original AvoidAnonymousTypes defects. AvoidAnonymousParameter remains selected-Core zero and0% scoped recall; do not add its missing five dictionary keys to Core's46 source observations.

| Comparison                       |      Swagger |     TypeSpec | Explanation                                                                                                            |
| -------------------------------- | -----------: | -----------: | ---------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 | Not assessed | Not assessed | Complete same-family source slice independently adjudicated; exact original-instance/policy matching remains separate. |
| Swagger False positives          |            0 |            - | Complete same-family source slice independently adjudicated; exact original-instance/policy matching remains separate. |
| TypeSpec False Positives         |            - |            0 | Complete same-family source slice independently adjudicated; exact original-instance/policy matching remains separate. |
| Functional issues                |            9 |            0 | Complete same-family source slice independently adjudicated; exact original-instance/policy matching remains separate. |
| TypeSpec Improvements            |            - |            1 | Complete same-family source slice independently adjudicated; exact original-instance/policy matching remains separate. |
| Grouped cases (all observations) |           14 |           46 | Complete same-family source slice independently adjudicated; exact original-instance/policy matching remains separate. |
| Raw diagnostics                  |           32 |           46 | Complete same-family source slice independently adjudicated; exact original-instance/policy matching remains separate. |

## One-sided cases

The46 shared Core events are a group source-check inventory, not46 exclusively attributed original AvoidAnonymousTypes defects. AvoidAnonymousParameter remains selected-Core zero and0% scoped recall; do not add its missing five dictionary keys to Core's46 source observations. Original member predicates, controls, exemptions and representative cases remain in the directly linked [shared evidence](../../complete-assessment.md) and [retained differences](../../evidence-details.md). Exact unmatched counts remain Not assessed; independently valid source totals do not depend on that matching.

| Disposition                                                              |                                    Swagger-only |                           TypeSpec-only |
| ------------------------------------------------------------------------ | ----------------------------------------------: | --------------------------------------: |
| **Swagger False positives**                                              |                                               0 |                                       0 |
| **TypeSpec False Positives**                                             |                                               0 |                                       0 |
| **Functional issues - Swagger**                                          |                                               0 |                                       0 |
| **Functional issues - TypeSpec**                                         |                                               9 |                                       0 |
| &nbsp;&nbsp;Dictionary properties are named Record source types          | [9](../../migration.md#function-level-coverage) |                                       0 |
| **TypeSpec Improvements**                                                |                                               0 |                                       1 |
| &nbsp;&nbsp;SDK-only implicit anonymous HTTP response                    |                                               0 | [1](../../migration.md#one-sided-cases) |
| **Needs investigation**                                                  |                                    Not assessed |                            Not assessed |
| &nbsp;&nbsp;Latest response matches and suppressed target/check grouping |                                    Not assessed |                            Not assessed |
| **Outside comparison scope**                                             |                                               0 |                                       0 |
| **Total (unique observed cases)**                                        |                                **Not assessed** |                        **Not assessed** |

## Function-level coverage

| Swagger behavior                                             | TypeSpec outcome and limit                                                                                                                                                                                              |
| ------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Anonymous response dictionary/object                         | **Source naming controls cover supported forms.** Concrete declarations and nonempty friendly names pass; unnamed project generic instances warn; trusted-package exceptions require actual compiler location metadata. |
| Definition `additionalProperties` and inline `allOf` objects | **Partial.** Core does not reject named dictionary properties; ARM Record checks are related only. Emitted inline composition branches need their own supported controls, not inferred naming equivalence.              |
| Anonymous source unions/models/enums/scalars                 | **Additional source scope.** Nullable and return-envelope unions, HTTP metadata and template instances have distinct exemptions. Forty suppressed occurrences are known raw evidence, not 40 unique verified defects.   |

## Notes

- **Count basis:** Shared group context, not per-member attribution: actual semantic check targets and callback/source owner contexts; valid TypeSpec group bounds [46, 46]. Retain same-location distinct semantic instances and all original raw member occurrences.
- **TypeSpec impact and files:** Shared group context, not per-member attribution: 18 original-check diagnostic projects; 4,342 actual unique compiler input paths. Member-specific impacted projects are stated in Coverage.
- **Percentage:** Not assessed where exact retained source-to-selected-wire matching or an original-policy decision is unsupported. Independent source validity is not held unknown for this reason.
- **Difference:** Coverage bookkeeping: `14 - 46 = -32`. Different linter grouping domains require this arithmetic to remain bookkeeping, not exact matched defects or recall.
- **Raw difference:** Shared group context, not per-member attribution: `37 - 46 = -9 = 32 - 41`; 466 equal-count projects. Preserve both directions and excluded mixed-owner checks.
- **Population scope:** 490/490 source programs and metadata packets succeeded, with zero partial projects. Source-program and selected-version Swagger scopes remain distinct; this is not inferred projection parity.
- **Revisions and run policy:** source `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`; frozen original Swagger baseline; configured plus captured suppressed checks. Exact installed package/control/audit closure is retained in the public packet.
- **Evidence:** complete case ledger and source/semantic graph; exact source/property/HTTP witnesses, remaining policy/instance limits and original representative source/schema cases are linked below. No production code change or policy acceptance is inferred.

- **Complete capture:** 490/490 projects, zero source/metadata failures; 277 projects with B-family diagnostics were fully indexed and analyzed, with the other213 zero-warning projects retained. Canonical totals across all16 selected owners are10,797 configured and18,268 suppressed; these are not B-family contribution counts.
- **Closure and population:** source `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, compiler1.18.1, Azure packages0.74.0, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`. The source-program capture is not a projected same-version proof.
- **Inputs and integrity:** 4,342 actual compiler `.tsp` inputs. Original baseline before/after verification passed99,960 files/490 projects with unchanged identity and no Swagger generation. All15 installed payloads/2,965 members and all-file TypeSpec linter audit passed; 66 compatible controls passed.
- **Public packet:** [release](https://github.com/msyyc/typespec-azure/releases/tag/migration-unassessed-20261229-native) and [shared source-program asset](https://github.com/msyyc/typespec-azure/releases/download/migration-unassessed-20261229-native/historical-216-native-semantic.zip); 540,826,899 bytes, SHA256 `1423644705b71c7248f5907bd3a95e5a88eb34403f8f8f797c394d07af88b8c3`. Fresh download, safe extraction, all1,637 indexed shared files and all490 project channels passed audit. Twenty downloaded shared canonical/instrumented controls passed. This is verified saved-evidence recovery and representative replay, not another full corpus regeneration.
- **Attribution and policy:** independent validity does not require complete Swagger correspondence. Source Type IDs, callback owners, concrete template/sourceProperty owners and selected HTTP root contexts are retained. Equal property names, locations or JSON paths do not prove semantic-instance identity. Percentage remains Not assessed where exact same-check pairing or an original-policy decision is unsupported.
- **Detailed evidence:** [complete whole-population assessment](../../complete-assessment.md), [case/signed-count ledger](../../complete-cases.json) and retained original [evidence details](../../evidence-details.md). Existing historical reports/controls keep their original identities. Migration acceptance and any policy retirement remain reviewer decisions.
