# Migration report: `GetCollectionOnlyHasValueAndNextLink`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`GetCollectionOnlyHasValueAndNextLink`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/get-collection-only-has-value-and-next-link.md).
- **TypeSpec rules:** [`list-response-envelope`](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/list-response-envelope.ts), `invalidEnvelope` family.
- **Implementation PR:** [Azure/typespec-azure#5358](https://github.com/Azure/typespec-azure/pull/5358)

Member of the [list envelope group](../../migration.md).

This member admits one original sibling-reference check through the measured same-rule PricingsAPI owner. Its strict same-input-project recall is282/282 (100%). The inclusive headline remains283/283. The main group's separate cross-check is560/560; that is not this member's denominator. No new TypeSpec rule or warning is added.

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings | Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | ---------: | -------------------------: | ---------------------------: |
|                            283 |                             322 |    100.00% |                         67 |                           80 |

## Why diagnostic counts differ

The metric isexact frozen-baseline original-finding recall with one measured same-rule reference-owner check: detected original valid findings divided by all valid original findings. The TypeSpec column measures its independent source-check slice, not the numerator.
Repeated Swagger invocations, source-to-wire multiplicity and broader source selectors preserve separate counting domains.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                   |
| -------------------------------- | ------: | -------: | ------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |     283 |      283 | One proven common original-check overlap unit in both cells; [exact identities](../../numeric-coverage.json). |
| Swagger False positives          |      28 |        - | Independently excluded original selector/response cases, not unmatched-valid estimates.                       |
| TypeSpec False Positives         |       - |        0 | No false-positive claim is inferred from unpaired source targets; visibility/policy limits stay separate.     |
| Functional issues                |       0 |        0 | Confirmed required original predicate gaps; no attribution uncertainty counted as a defect.                   |
| TypeSpec Improvements            |       - |        0 | Independently broader source checks; policy intent/acceptance is not inferred.                                |
| Grouped cases (all observations) |     311 |      322 | Original check groups versus source targets; 282 paired source targets and 40 unpaired.                       |
| Raw diagnostics                  |     436 |      322 | Original raw and captured configured/suppressed scoped observations; unfiltered channels remain in evidence.  |

## One-sided cases

| Disposition                                                                                                               | Swagger-only | TypeSpec-only |
| ------------------------------------------------------------------------------------------------------------------------- | -----------: | ------------: |
| **Swagger False positives**                                                                                               |           28 |             0 |
| **TypeSpec False Positives**                                                                                              |            0 |             0 |
| **Functional issues - Swagger**                                                                                           |            0 |             0 |
| **Functional issues - TypeSpec**                                                                                          |            0 |             0 |
| &nbsp;&nbsp;No confirmed required original gap in this denominator                                                        |            0 |             0 |
| **TypeSpec Improvements**                                                                                                 |            0 |             0 |
| **Needs investigation**                                                                                                   |            0 |            40 |
| &nbsp;&nbsp;Concrete source targets' selector/version relationship; [exact remaining fields](../../numeric-coverage.json) |            0 |            40 |
| **Outside comparison scope**                                                                                              |            0 |             0 |
| **Total (unique observed cases)**                                                                                         |       **28** |        **40** |

There are no unresolved valid original identities. Broader source checks overlap source-only targets; do not add them again.

## Function-level coverage

| Swagger behavior                   | TypeSpec outcome and limit                                                                                                                                                              |
| ---------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| GET200 envelope properties         | **283/283 original checks detected.** Actual inherited Read-payload bodies retain receiving JSON names and common missing/extra-property predicates.                                    |
| Inheritance and metadata           | **28 original false positives excluded.** Direct-property-only selection misses inherited nextLink. Unrelated name metadata omission does not erase a shared required-property failure. |
| Source selector and external owner | **Fixed original recall complete.** Explicit Pricing reference owner is measured; /operations/default/client source additions are not credited as original matches.                     |

## Notes

- **Count basis:**283 independently valid original checks;283 detected. Original false positives:28; confirmed required gaps:0; pending original decisions:0.
- **TypeSpec impact and files:** 67 compiling projects have scoped observed configured or captured suppressed diagnostics; 80 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4342` is retained only as historical assessment provenance, not as an impacted-file count.
- **Percentage:**283/283 = 100.00%, exact frozen-baseline original-finding recall with one measured same-rule reference-owner check. It is not a lower bound or a TypeSpec-total/Swagger-total ratio. Broader rule-policy parity is not claimed.
- **Difference:**Same Coverage operands:283 - 322 = -39; absolute difference39; relative absolute difference13.780919% with Swagger-valid denominator283. This is valid-group bookkeeping, not recall or missed-defect count.
- **Raw difference:**436 - 322 = +114; absolute net difference114; relative absolute net difference26.146789% with Swagger-raw denominator436. Project-wise absolute sum194; Swagger-higher excess154, TypeSpec-higher excess40. Project/member rows use their own Swagger denominator; zero gives Not applicable. [Full same-scope metrics](../../signed-cause-ledger.json).
- **Population scope:**490/490 complete canonical and metadata projects,0 failures. Each match aligns its own original version and selected/source owner; global all-version source projection parity is not assumed.
- **Revisions and run policy:**Source`216ccf8e69c96faa956791399edc4fe648bd70d9`, core`c2b1bf62972de761df5aefe4337d611dc5e25c34`, compiler1.18.1, specs`6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`; baseline identity`7eebd1aed4f40d8305c29be3ecbf6b4ee4585db2f4b3b1b4fe5c800fac7583d8`. Saved-evidence reanalysis only; no new corpus, install, production change or Swagger generation.
- **Suppression scope:**612 configured,0 suppressed in the main group; member slices retain their actual families.
- **Evidence:**[Complete numerical assessment](../../numeric-coverage.md), [all identities](../../numeric-coverage.json), pinned capture/control and recovery receipts. Focused collision controls and report contract checks are separate from policy acceptance.
