# Migration report: `XmsPageableForListCalls`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`XmsPageableForListCalls`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/xms-pageable-for-list-calls.md).
- **TypeSpec rules:** [`list-response-envelope`](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/list-response-envelope.ts), `missingList` and relevant `pagingMetadata` checks.
- **Implementation PR:** [Azure/typespec-azure#5379](https://github.com/Azure/typespec-azure/pull/5379)

Member of the [list envelope group](../../migration.md).

This member admits one original sibling-reference check through the measured same-rule PricingsAPI owner. Its strict same-input-project recall is275/275 (100%). The inclusive headline remains276/276. The main group's separate cross-check is560/560; that is not this member's denominator. No new TypeSpec rule or warning is added.

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings | Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | ---------: | -------------------------: | ---------------------------: |
|                            276 |                             283 |    100.00% |                         77 |                          170 |

## Why diagnostic counts differ

The metric isexact frozen-baseline original-finding recall with one measured same-rule reference-owner check: detected original valid findings divided by all valid original findings. The TypeSpec column measures its independent source-check slice, not the numerator.
Repeated Swagger invocations, source-to-wire multiplicity and broader source selectors preserve separate counting domains.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                   |
| -------------------------------- | ------: | -------: | ------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |     276 |      276 | One proven common original-check overlap unit in both cells; [exact identities](../../numeric-coverage.json). |
| Swagger False positives          |       0 |        - | Independently excluded original selector/response cases, not unmatched-valid estimates.                       |
| TypeSpec False Positives         |       - |        0 | No false-positive claim is inferred from unpaired source targets; visibility/policy limits stay separate.     |
| Functional issues                |       0 |        0 | Confirmed required original predicate gaps; no attribution uncertainty counted as a defect.                   |
| TypeSpec Improvements            |       - |        0 | Independently broader source checks; policy intent/acceptance is not inferred.                                |
| Grouped cases (all observations) |     276 |      283 | Original check groups versus source targets; 275 paired source targets and 8 unpaired.                        |
| Raw diagnostics                  |     461 |      283 | Original raw and captured configured/suppressed scoped observations; unfiltered channels remain in evidence.  |

## One-sided cases

| Disposition                                                                                                               | Swagger-only | TypeSpec-only |
| ------------------------------------------------------------------------------------------------------------------------- | -----------: | ------------: |
| **Swagger False positives**                                                                                               |            0 |             0 |
| **TypeSpec False Positives**                                                                                              |            0 |             0 |
| **Functional issues - Swagger**                                                                                           |            0 |             0 |
| **Functional issues - TypeSpec**                                                                                          |            0 |             0 |
| &nbsp;&nbsp;No confirmed required original gap in this denominator                                                        |            0 |             0 |
| **TypeSpec Improvements**                                                                                                 |            0 |             0 |
| **Needs investigation**                                                                                                   |            0 |             8 |
| &nbsp;&nbsp;Concrete source targets' selector/version relationship; [exact remaining fields](../../numeric-coverage.json) |            0 |             8 |
| **Outside comparison scope**                                                                                              |            0 |             0 |
| **Total (unique observed cases)**                                                                                         |        **0** |         **8** |

There are no unresolved valid original identities. Broader source checks overlap source-only targets; do not add them again.

## Function-level coverage

| Swagger behavior               | TypeSpec outcome and limit                                                                                                                                                                      |
| ------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Literal missing x-ms-pageable  | **276/276 original checks detected.** Actual source operation and selected version/path preserve missingList attribution.                                                                       |
| @list with missing nextLink    | **Three exact cases detected by pagingMetadata.** The pinned emitter omits x-ms-pageable when the same operation has pageItems but no nextLink. These are not automatic metadata-count credits. |
| Fixed query and external owner | **Exact scope retained.** Compute uses literal x-ms-paths/fixed query. Pricing uses measured operation77/selected285 in the explicitly referenced sibling owner.                                |

## Notes

- **Count basis:**276 independently valid original checks;276 detected. Original false positives:0; confirmed required gaps:0; pending original decisions:0.
- **TypeSpec impact and files:** 77 compiling projects have scoped observed configured or captured suppressed diagnostics; 170 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4342` is retained only as historical assessment provenance, not as an impacted-file count.
- **Percentage:**276/276 = 100.00%, exact frozen-baseline original-finding recall with one measured same-rule reference-owner check. It is not a lower bound or a TypeSpec-total/Swagger-total ratio. Broader rule-policy parity is not claimed.
- **Difference:**Same Coverage operands:276 - 283 = -7; absolute difference7; relative absolute difference2.536232% with Swagger-valid denominator276. This is valid-group bookkeeping, not recall or missed-defect count.
- **Raw difference:**461 - 283 = +178; absolute net difference178; relative absolute net difference38.611714% with Swagger-raw denominator461. Project-wise absolute sum194; Swagger-higher excess186, TypeSpec-higher excess8. Project/member rows use their own Swagger denominator; zero gives Not applicable. [Full same-scope metrics](../../signed-cause-ledger.json).
- **Population scope:**490/490 complete canonical and metadata projects,0 failures. Each match aligns its own original version and selected/source owner; global all-version source projection parity is not assumed.
- **Revisions and run policy:**Source`216ccf8e69c96faa956791399edc4fe648bd70d9`, core`c2b1bf62972de761df5aefe4337d611dc5e25c34`, compiler1.18.1, specs`6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`; baseline identity`7eebd1aed4f40d8305c29be3ecbf6b4ee4585db2f4b3b1b4fe5c800fac7583d8`. Saved-evidence reanalysis only; no new corpus, install, production change or Swagger generation.
- **Suppression scope:**612 configured,0 suppressed in the main group; member slices retain their actual families.
- **Evidence:**[Complete numerical assessment](../../numeric-coverage.md), [all identities](../../numeric-coverage.json), pinned capture/control and recovery receipts. Focused collision controls and report contract checks are separate from policy acceptance.
