# Migration report: anonymous parameter and type checks

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/9e03f00be50eb31a81c14cd9a86315883698bde5/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`AvoidAnonymousParameter`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/anonymous-body-parameter.md), [`AvoidAnonymousTypes`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/packages/rulesets/src/spectral/functions/avoid-anonymous-schema.ts).
- **TypeSpec rules:** [`no-unnamed-types`](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-core/src/rules/no-unnamed-types.ts).
- **Implementation PR:** [Azure/typespec-azure#5551](https://github.com/Azure/typespec-azure/pull/5551)

Members: [parameters](members/AvoidAnonymousParameter/migration.md) and
[types](members/AvoidAnonymousTypes/migration.md). `arm-no-record` is a related
ARM dictionary predicate, not a second measured owner added to this M:1 total.

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |   Percentage | TypeSpec impacted projects | TypeSpec spec files |
| -----------------------------: | ------------------------------: | -----------: | -------------------------: | ------------------: |
|                             19 |                              46 | Not assessed |                         18 |                4342 |

## Why diagnostic counts differ

The Swagger linter counts anonymous parameter/schema occurrences. The TypeSpec linter checks actual semantic model/union naming, including library instantiations and SDK-only source operations. All 46 TypeSpec groups are now independently valid: 41 default-family and five response-family groups. This does not turn the historical five response correspondences into a complete current source-to-selected-Swagger pairing.

| Comparison                       |      Swagger |     TypeSpec | Explanation                                                                                                                                                                                             |
| -------------------------------- | -----------: | -----------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 | Not assessed | Not assessed | Complete source-to-selected-wire semantic-instance pairing is unsupported; no equal totals or position-only matches are credited.                                                                       |
| Swagger False positives          |            0 |            - | Independently assessed original predicates and actual retained Swagger reachability/visibility; unrelated member findings remain separate.                                                              |
| TypeSpec False Positives         |            - |            0 | Source validity is now fully confirmed for anonymous/casing/list; PATCH retains one check and two raw-site ambiguities, and secret retains14 proven write-only response-applicability policy questions. |
| Functional issues                |           14 |            0 | Known required-behavior gaps only; unresolved original-policy boundaries are not counted as code bugs.                                                                                                  |
| TypeSpec Improvements            |            - |            1 | Known same-family source additions only. Broader source predicates and their exact selected-wire attribution are retained separately.                                                                   |
| Grouped cases (all observations) |           19 |           46 | Actual semantic check groups retained. PATCH's two repeated target/callback-site summaries are not proved duplicate violations; the raw upper bound is preserved.                                       |
| Raw diagnostics                  |           37 |           46 | Same original-check slice; TypeSpec 6 configured + 40 suppressed. Excluded unfiltered checks: 0.                                                                                                        |

Matching grouped totals do not establish equivalent cases. TypeSpec linter source checks and emitted Swagger occurrences have different units.

## One-sided cases

Five request dictionary and nine property dictionary keys remain missing from the selected Core predicate. The related arm-no-record predicate is not a measured second owner in this group. The SDK-only CustomLocations warning is valid source behavior outside selected ARM emission. The two Network BGP operations share a concrete Record model but remain two operation checks; 20 Swagger occurrences must not be collapsed to two raw reports.

| Disposition                                                                                              | Swagger-only | TypeSpec-only |
| -------------------------------------------------------------------------------------------------------- | -----------: | ------------: |
| **Swagger False positives**                                                                              |            0 |             0 |
| &nbsp;&nbsp;Independently verified Swagger selector/inheritance/reachability causes                      |            0 |             0 |
| **TypeSpec False Positives**                                                                             |            0 |             0 |
| **Functional issues - Swagger**                                                                          |            0 |             0 |
| **Functional issues - TypeSpec**                                                                         |           14 |             0 |
| &nbsp;&nbsp;Confirmed required-behavior gaps only; explicit policy questions stay separate               |           14 |             0 |
| **TypeSpec Improvements**                                                                                |            0 |             1 |
| &nbsp;&nbsp;Established same-family additional source scope, not raw-count subtraction                   |            0 |             1 |
| **Needs investigation**                                                                                  | Not assessed |  Not assessed |
| &nbsp;&nbsp;Remaining exact semantic-instance/policy attribution; source validity independently measured | Not assessed |  Not assessed |
| **Outside comparison scope**                                                                             |            0 |             0 |
| **Total (unique observed cases)**                                                                        | Not assessed |  Not assessed |

The complete raw partition is `32 - 41 = -9` across466 equal-count projects. Both directions remain visible; a net difference does not cancel opposing project gaps. See [every differing project and exact source-check group](complete-assessment.md#differing-projects).

## Function-level coverage

| Swagger behavior                                                   | TypeSpec outcome and limit                                                                                                                                                                                                                                                                     |
| ------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Anonymous request-body object or template argument                 | **Covered for supported source expressions.** Core's property/body-template checks and canonical controls cover unnamed models. All five corpus parameter hits are named Record dictionaries, not anonymous `{...}` source models.                                                             |
| Anonymous response object/dictionary                               | **Covered in the historical selected response controls; latest exact correspondence limited.** Concrete generic responses need a declaration/friendly name. Compiler-library location metadata provides trusted-package exceptions; namespace/base-model names alone do not.                   |
| Definition dictionary properties                                   | **Not supplied by the selected Core predicate.** `arm-no-record` is related ARM ownership only; exact observed/suppressed member contributions remain unmeasured. Keep [Azure/typespec-azure#6441](https://github.com/Azure/typespec-azure/issues/6441) and its assessed shape limits visible. |
| Data-plane Record parameters/properties and inline `allOf` objects | **Missing or untested boundary.** ARM's Record rule is not enabled for data-plane services; `bad-record-type` is limited to unknown-valued dictionaries. Core naming tests do not prove every emitted inline `allOf` branch.                                                                   |
| Inline source models/unions/enums/scalars and SDK overrides        | **Additional source policy.** Return-envelope unions, nullable unions, HTTP metadata and template boundaries have distinct exceptions; do not treat the 40 suppressed occurrences as one response member.                                                                                      |

## Notes

- **Count basis:** actual semantic check targets and callback/source owner contexts; valid TypeSpec group bounds [46, 46]. Retain same-location distinct semantic instances and all original raw member occurrences.
- **TypeSpec impact and files:** 18 original-check diagnostic projects; 4,342 actual unique compiler input paths. Member-specific impacted projects are stated in Coverage.
- **Percentage:** Not assessed where exact retained source-to-selected-wire matching or an original-policy decision is unsupported. Independent source validity is not held unknown for this reason.
- **Difference:** Coverage bookkeeping: `19 - 46 = -27`. Different linter grouping domains require this arithmetic to remain bookkeeping, not exact matched defects or recall.
- **Raw difference:** `37 - 46 = -9 = 32 - 41`; 466 equal-count projects. Preserve both directions and excluded mixed-owner checks.
- **Population scope:** 490/490 source programs and metadata packets succeeded, with zero partial projects. Source-program and selected-version Swagger scopes remain distinct; this is not inferred projection parity.
- **Revisions and run policy:** source `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`; frozen original Swagger baseline; configured plus captured suppressed checks. Exact installed package/control/audit closure is retained in the public packet.
- **Evidence:** [bounded two-sided signed causes for every differing project](signed-cause-ledger.md) and [all original occurrences/source-owner identities](signed-cause-ledger.json); complete case ledger and source/semantic graph; exact source/property/HTTP witnesses, remaining policy/instance limits and original representative source/schema cases are linked below. No production code change or policy acceptance is inferred.

- **Complete capture:** 490/490 projects, zero source/metadata failures; 277 projects with B-family diagnostics were fully indexed and analyzed, with the other213 zero-warning projects retained. Canonical totals across all16 selected owners are10,797 configured and18,268 suppressed; these are not B-family contribution counts.
- **Closure and population:** source `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, compiler1.18.1, Azure packages0.74.0, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`. The source-program capture is not a projected same-version proof.
- **Inputs and integrity:** 4,342 actual compiler `.tsp` inputs. Original baseline before/after verification passed99,960 files/490 projects with unchanged identity and no Swagger generation. All15 installed payloads/2,965 members and all-file TypeSpec linter audit passed; 66 compatible controls passed.
- **Public packet:** [release](https://github.com/msyyc/typespec-azure/releases/tag/migration-unassessed-20261229-native) and [shared source-program asset](https://github.com/msyyc/typespec-azure/releases/download/migration-unassessed-20261229-native/historical-216-native-semantic.zip); 540,826,899 bytes, SHA256 `1423644705b71c7248f5907bd3a95e5a88eb34403f8f8f797c394d07af88b8c3`. Fresh download, safe extraction, all1,637 indexed shared files and all490 project channels passed audit. Twenty downloaded shared canonical/instrumented controls passed. This is verified saved-evidence recovery and representative replay, not another full corpus regeneration.
- **Attribution and policy:** independent validity does not require complete Swagger correspondence. Source Type IDs, callback owners, concrete template/sourceProperty owners and selected HTTP root contexts are retained. Equal property names, locations or JSON paths do not prove semantic-instance identity. Percentage remains Not assessed where exact same-check pairing or an original-policy decision is unsupported.
- **Detailed evidence:** [complete whole-population assessment](complete-assessment.md), [case/signed-count ledger](complete-cases.json) and retained original [evidence details](evidence-details.md). Existing historical reports/controls keep their original identities. Migration acceptance and any policy retirement remain reviewer decisions.
