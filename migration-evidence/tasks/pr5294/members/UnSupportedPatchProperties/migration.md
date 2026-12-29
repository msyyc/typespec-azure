# Migration report: `UnSupportedPatchProperties`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/9e03f00be50eb31a81c14cd9a86315883698bde5/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`UnSupportedPatchProperties`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/un-supported-patch-properties.md).
- **TypeSpec rules:** [`no-unsafe-patch-body-properties`](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/no-unsafe-patch-body-properties.ts), original-policy `immutable` subset.
- **Implementation PR:** [Azure/typespec-azure#5294](https://github.com/Azure/typespec-azure/pull/5294)

Member of the [production PATCH assessment](../../migration.md).

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |   Percentage | TypeSpec impacted projects | TypeSpec spec files |
| -----------------------------: | ------------------------------: | -----------: | -------------------------: | ------------------: |
|       60 confirmed; 46 pending |                              62 | Not assessed |                         22 |                4342 |

## Why diagnostic counts differ

All62 dedicated reserved-field source checks are valid. The76 generic lifecycle-immutable checks are additional owning-rule behavior outside this original member. The46 original ref-sibling annotations remain unapproved policy, not false positives or retired checks.

| Comparison                       |      Swagger |     TypeSpec | Explanation                                                                                                            |
| -------------------------------- | -----------: | -----------: | ---------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 | Not assessed | Not assessed | Complete same-family source slice independently adjudicated; exact original-instance/policy matching remains separate. |
| Swagger False positives          |            0 |            - | Complete same-family source slice independently adjudicated; exact original-instance/policy matching remains separate. |
| TypeSpec False Positives         |            - | Not assessed | Complete same-family source slice independently adjudicated; exact original-instance/policy matching remains separate. |
| Functional issues                | Not assessed | Not assessed | Complete same-family source slice independently adjudicated; exact original-instance/policy matching remains separate. |
| TypeSpec Improvements            |            - | Not assessed | Complete same-family source slice independently adjudicated; exact original-instance/policy matching remains separate. |
| Grouped cases (all observations) |          106 |           62 | Complete same-family source slice independently adjudicated; exact original-instance/policy matching remains separate. |
| Raw diagnostics                  |          106 |           62 | Complete same-family source slice independently adjudicated; exact original-instance/policy matching remains separate. |

## One-sided cases

All62 dedicated reserved-field source checks are valid. The76 generic lifecycle-immutable checks are additional owning-rule behavior outside this original member. The46 original ref-sibling annotations remain unapproved policy, not false positives or retired checks. Original member predicates, controls, exemptions and representative cases remain in the directly linked [shared evidence](../../complete-assessment.md) and [retained differences](../../evidence-details.md). Exact unmatched counts remain Not assessed; independently valid source totals do not depend on that matching.

| Disposition                                                                 |     Swagger-only |    TypeSpec-only |
| --------------------------------------------------------------------------- | ---------------: | ---------------: |
| **Swagger False positives**                                                 |                0 |                0 |
| **TypeSpec False Positives**                                                |                0 |     Not assessed |
| **Functional issues - Swagger**                                             |     Not assessed |     Not assessed |
| **Functional issues - TypeSpec**                                            |     Not assessed |     Not assessed |
| **TypeSpec Improvements**                                                   |                0 |     Not assessed |
| **Needs investigation**                                                     |     Not assessed |     Not assessed |
| &nbsp;&nbsp;Read/Create-only field exclusion and lifecycle policy ownership |     Not assessed |     Not assessed |
| **Outside comparison scope**                                                |     Not assessed |     Not assessed |
| **Total (unique observed cases)**                                           | **Not assessed** | **Not assessed** |

## Function-level coverage

| Swagger behavior                                              | TypeSpec outcome and limit                                                                                                                                                                                                                                                                                                |
| ------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Original id/name/type/location and writable provisioningState | **Supported scoped predicate.** `isImmutablePath` has exactly these four root names plus `properties.provisioningState`, in both production/staging refs. It has no dedicated systemData condition. Other rules' reserved-property policies must not be credited here.                                                    |
| Generic non-Update resource properties                        | **Conditional source policy.** Requires enabled safety traversal and a matched resource counterpart whose lifecycle visibility excludes Update. This can concern any property name, but no counterpart means no such lifecycle check. Historical 76 observations remain separate from current reserved-field attribution. |
| Read/Create-only absent effective input                       | **Unresolved contract boundary.** Filter runs before safety checks; require an ARM/API-owner decision rather than implicit retirement.                                                                                                                                                                                    |

## Notes

- **Count basis:** Shared group context, not per-member attribution: actual semantic check targets and callback/source owner contexts; valid TypeSpec group bounds [1334, 1337]. Retain same-location distinct semantic instances and all original raw member occurrences.
- **TypeSpec impact and files:** Shared group context, not per-member attribution: 130 original-check diagnostic projects; 4,342 actual unique compiler input paths. Member-specific impacted projects are stated in Coverage.
- **Percentage:** Not assessed where exact retained source-to-selected-wire matching or an original-policy decision is unsupported. Independent source validity is not held unknown for this reason.
- **Difference:** Coverage bookkeeping: `60 confirmed; 46 pending - 62 = [-2, 44]`. Different linter grouping domains require this arithmetic to remain bookkeeping, not exact matched defects or recall.
- **Raw difference:** Shared group context, not per-member attribution: `981 - 1337 = -356 = 103 - 459`; 404 equal-count projects. Preserve both directions and excluded mixed-owner checks.
- **Population scope:** 490/490 source programs and metadata packets succeeded, with zero partial projects. Source-program and selected-version Swagger scopes remain distinct; this is not inferred projection parity.
- **Revisions and run policy:** source `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`; frozen original Swagger baseline; configured plus captured suppressed checks. Exact installed package/control/audit closure is retained in the public packet.
- **Evidence:** complete case ledger and source/semantic graph; exact source/property/HTTP witnesses, remaining policy/instance limits and original representative source/schema cases are linked below. No production code change or policy acceptance is inferred.

- **Complete capture:** 490/490 projects, zero source/metadata failures; 277 projects with B-family diagnostics were fully indexed and analyzed, with the other213 zero-warning projects retained. Canonical totals across all16 selected owners are10,797 configured and18,268 suppressed; these are not B-family contribution counts.
- **Closure and population:** source `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, compiler1.18.1, Azure packages0.74.0, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`. The source-program capture is not a projected same-version proof.
- **Inputs and integrity:** 4,342 actual compiler `.tsp` inputs. Original baseline before/after verification passed99,960 files/490 projects with unchanged identity and no Swagger generation. All15 installed payloads/2,965 members and all-file TypeSpec linter audit passed; 66 compatible controls passed.
- **Public packet:** [release](https://github.com/msyyc/typespec-azure/releases/tag/migration-unassessed-20261229-native) and [shared source-program asset](https://github.com/msyyc/typespec-azure/releases/download/migration-unassessed-20261229-native/historical-216-native-semantic.zip); 540,826,899 bytes, SHA256 `1423644705b71c7248f5907bd3a95e5a88eb34403f8f8f797c394d07af88b8c3`. Fresh download, safe extraction, all1,637 indexed shared files and all490 project channels passed audit. Twenty downloaded shared canonical/instrumented controls passed. This is verified saved-evidence recovery and representative replay, not another full corpus regeneration.
- **Attribution and policy:** independent validity does not require complete Swagger correspondence. Source Type IDs, callback owners, concrete template/sourceProperty owners and selected HTTP root contexts are retained. Equal property names, locations or JSON paths do not prove semantic-instance identity. Percentage remains Not assessed where exact same-check pairing or an original-policy decision is unsupported.
- **Detailed evidence:** [complete whole-population assessment](../../complete-assessment.md), [case/signed-count ledger](../../complete-cases.json) and retained original [evidence details](../../evidence-details.md). Existing historical reports/controls keep their original identities. Migration acceptance and any policy retirement remain reviewer decisions.
