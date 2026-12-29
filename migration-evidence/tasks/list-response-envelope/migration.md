# Migration report: list response envelopes

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/9e03f00be50eb31a81c14cd9a86315883698bde5/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`GetCollectionOnlyHasValueAndNextLink`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/get-collection-only-has-value-and-next-link.md), [`XmsPageableForListCalls`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/xms-pageable-for-list-calls.md), [`CollectionObjectPropertiesNaming`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/collection-object-properties-naming.md).
- **TypeSpec rules:** [`list-response-envelope`](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/list-response-envelope.ts).
- **Implementation PR:** [Azure/typespec-azure#5358](https://github.com/Azure/typespec-azure/pull/5358)

Members: [envelope](members/GetCollectionOnlyHasValueAndNextLink/migration.md),
[pageability](members/XmsPageableForListCalls/migration.md), [value array](members/CollectionObjectPropertiesNaming/migration.md).

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |   Percentage | TypeSpec impacted projects | TypeSpec spec files |
| -----------------------------: | ------------------------------: | -----------: | -------------------------: | ------------------: |
|                        283-562 |                             612 | Not assessed |                         82 |                4342 |

## Why diagnostic counts differ

All 612 semantic source checks are independently valid: 322 invalidEnvelope, 280 missingList, seven valueArray and three pagingMetadata. Different check families at one operation remain different findings. The Swagger member validity subtotals are 283 envelope, 276 pageability and three array checks; group normalization remains bounded because members overlap.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                                                                                             |
| -------------------------------- | ------: | -------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |       3 |        3 | Only the proved three array-context matches are credited.                                                                                                                                               |
| Swagger False positives          |      28 |        - | Independently assessed original predicates and actual retained Swagger reachability/visibility; unrelated member findings remain separate.                                                              |
| TypeSpec False Positives         |       - |        0 | Source validity is now fully confirmed for anonymous/casing/list; PATCH retains one check and two raw-site ambiguities, and secret retains14 proven write-only response-applicability policy questions. |
| Functional issues                |       0 |        0 | Known required-behavior gaps only; unresolved original-policy boundaries are not counted as code bugs.                                                                                                  |
| TypeSpec Improvements            |       - |        4 | Known same-family source additions only. Broader source predicates and their exact selected-wire attribution are retained separately.                                                                   |
| Grouped cases (all observations) |     590 |      612 | Actual semantic check groups retained. PATCH's two repeated target/callback-site summaries are not proved duplicate violations; the raw upper bound is preserved.                                       |
| Raw diagnostics                  |     900 |      612 | Same original-check slice; TypeSpec 612 configured + 0 suppressed. Excluded unfiltered checks: 0.                                                                                                       |

Matching grouped totals do not establish equivalent cases. TypeSpec linter source checks and emitted Swagger occurrences have different units.

## One-sided cases

Twenty-eight inherited-nextLink Swagger groups are false positives. Two retained sibling Pricings_List member keys are valid Swagger violations; their external-reference comparison applicability remains unresolved, not false-positive validity. Three array contexts are proved matches and four broader @list array checks are additions. The three pagingMetadata warnings are real source checks but are not silently added to XmsPageableForListCalls, whose measured missingList subtotal is 280. Negative getPagingOperation probes on ordinary operations are semantic evidence, not collector failures.

| Disposition                                                                                              | Swagger-only | TypeSpec-only |
| -------------------------------------------------------------------------------------------------------- | -----------: | ------------: |
| **Swagger False positives**                                                                              |           28 |             0 |
| &nbsp;&nbsp;Independently verified Swagger selector/inheritance/reachability causes                      |           28 |             0 |
| **TypeSpec False Positives**                                                                             |            0 |             0 |
| **Functional issues - Swagger**                                                                          |            0 |             0 |
| **Functional issues - TypeSpec**                                                                         |            0 |             0 |
| &nbsp;&nbsp;Confirmed required-behavior gaps only; explicit policy questions stay separate               |            0 |             0 |
| **TypeSpec Improvements**                                                                                |            0 |             4 |
| &nbsp;&nbsp;Established same-family additional source scope, not raw-count subtraction                   |            0 |             4 |
| **Needs investigation**                                                                                  | Not assessed |  Not assessed |
| &nbsp;&nbsp;Remaining exact semantic-instance/policy attribution; source validity independently measured | Not assessed |  Not assessed |
| **Outside comparison scope**                                                                             |            0 |             0 |
| **Total (unique observed cases)**                                                                        | Not assessed |  Not assessed |

The complete raw partition is `340 - 52 = 288` across473 equal-count projects. Both directions remain visible; a net difference does not cancel opposing project gaps. See [every differing project and exact source-check group](complete-assessment.md#differing-projects).

## Function-level coverage

| Swagger behavior                                    | TypeSpec outcome and limit                                                                                                                                                                                                                              |
| --------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Collection GET 200 contains only value and nextLink | **Predicate covered; exact grouped assessment partial.** `invalidEnvelope` flattens inherited Read-payload properties and rejects missing/extra fields or indexers. `/operations` and terminal-default selector differences remain explicit.            |
| Collection GET has x-ms-pageable                    | **Related but not identical representation.** `missingList` checks source `@list`; `pagingMetadata` checks `@pageItems`, `@nextLink`, names and missing metadata. Their observed family counts are 280 and three, not automatic per-member equivalents. |
| Pageable GET/POST has array value                   | **Covered in three exact baseline cases.** `valueArray` has seven observed checks, including four broader list contexts; the member keeps operation identity despite shared model locations.                                                            |
| Response/source boundaries                          | **Scoped controls.** Inherited/encoded names, explicit/implicit bodies, visibility, variants, non-200 and template/library target handling have canonical controls. Source-only client operations remain different from selected Swagger.               |

## Notes

- **Count basis:** actual semantic check targets and callback/source owner contexts; valid TypeSpec group bounds [612, 612]. Retain same-location distinct semantic instances and all original raw member occurrences.
- **TypeSpec impact and files:** 82 original-check diagnostic projects; 4,342 actual unique compiler input paths. Member-specific impacted projects are stated in Coverage.
- **Percentage:** Not assessed where exact retained source-to-selected-wire matching or an original-policy decision is unsupported. Independent source validity is not held unknown for this reason.
- **Difference:** Coverage bookkeeping: `283-562 - 612 = [-329, -50]`. Different linter grouping domains require this arithmetic to remain bookkeeping, not exact matched defects or recall.
- **Raw difference:** `900 - 612 = 288 = 340 - 52`; 473 equal-count projects. Preserve both directions and excluded mixed-owner checks.
- **Population scope:** 490/490 source programs and metadata packets succeeded, with zero partial projects. Source-program and selected-version Swagger scopes remain distinct; this is not inferred projection parity.
- **Revisions and run policy:** source `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`; frozen original Swagger baseline; configured plus captured suppressed checks. Exact installed package/control/audit closure is retained in the public packet.
- **Evidence:** [bounded two-sided signed causes for every differing project](signed-cause-ledger.md) and [all original occurrences/source-owner identities](signed-cause-ledger.json); complete case ledger and source/semantic graph; exact source/property/HTTP witnesses, remaining policy/instance limits and original representative source/schema cases are linked below. No production code change or policy acceptance is inferred.

- **Complete capture:** 490/490 projects, zero source/metadata failures; 277 projects with B-family diagnostics were fully indexed and analyzed, with the other213 zero-warning projects retained. Canonical totals across all16 selected owners are10,797 configured and18,268 suppressed; these are not B-family contribution counts.
- **Closure and population:** source `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, compiler1.18.1, Azure packages0.74.0, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`. The source-program capture is not a projected same-version proof.
- **Inputs and integrity:** 4,342 actual compiler `.tsp` inputs. Original baseline before/after verification passed99,960 files/490 projects with unchanged identity and no Swagger generation. All15 installed payloads/2,965 members and all-file TypeSpec linter audit passed; 66 compatible controls passed.
- **Public packet:** [release](https://github.com/msyyc/typespec-azure/releases/tag/migration-unassessed-20261229-native) and [shared source-program asset](https://github.com/msyyc/typespec-azure/releases/download/migration-unassessed-20261229-native/historical-216-native-semantic.zip); 540,826,899 bytes, SHA256 `1423644705b71c7248f5907bd3a95e5a88eb34403f8f8f797c394d07af88b8c3`. Fresh download, safe extraction, all1,637 indexed shared files and all490 project channels passed audit. Twenty downloaded shared canonical/instrumented controls passed. This is verified saved-evidence recovery and representative replay, not another full corpus regeneration.
- **Attribution and policy:** independent validity does not require complete Swagger correspondence. Source Type IDs, callback owners, concrete template/sourceProperty owners and selected HTTP root contexts are retained. Equal property names, locations or JSON paths do not prove semantic-instance identity. Percentage remains Not assessed where exact same-check pairing or an original-policy decision is unsupported.
- **Detailed evidence:** [complete whole-population assessment](complete-assessment.md), [case/signed-count ledger](complete-cases.json) and retained original [evidence details](evidence-details.md). Existing historical reports/controls keep their original identities. Migration acceptance and any policy retirement remain reviewer decisions.
