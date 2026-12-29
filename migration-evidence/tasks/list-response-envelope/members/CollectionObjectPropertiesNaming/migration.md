# Migration report: `CollectionObjectPropertiesNaming`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`CollectionObjectPropertiesNaming`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/collection-object-properties-naming.md).
- **TypeSpec rules:** [`list-response-envelope`](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/list-response-envelope.ts), `valueArray` family.
- **Implementation PR:** [Azure/typespec-azure#5582](https://github.com/Azure/typespec-azure/pull/5582)

Member of the [list envelope group](../../migration.md).

This array member has no foreign Pricing check and does not depend on reference-owner admission. Its strict and inclusive original recall are both3/3 (100%). The main group's560/560 cross-check is not this member's denominator.

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings | Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | ---------: | -------------------------: | ---------------------------: |
|                              3 |                               7 |    100.00% |                          4 |                            5 |

## Why diagnostic counts differ

The metric isexact frozen-baseline original-finding recall: detected original valid findings divided by all valid original findings. The TypeSpec column measures its independent source-check slice, not the numerator.
Repeated Swagger invocations, source-to-wire multiplicity and broader source selectors preserve separate counting domains.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                   |
| -------------------------------- | ------: | -------: | ------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |       3 |        3 | One proven common original-check overlap unit in both cells; [exact identities](../../numeric-coverage.json). |
| Swagger False positives          |       0 |        - | Independently excluded original selector/response cases, not unmatched-valid estimates.                       |
| TypeSpec False Positives         |       - |        0 | No false-positive claim is inferred from unpaired source targets; visibility/policy limits stay separate.     |
| Functional issues                |       0 |        0 | Confirmed required original predicate gaps; no attribution uncertainty counted as a defect.                   |
| TypeSpec Improvements            |       - |        4 | Independently broader source checks; policy intent/acceptance is not inferred.                                |
| Grouped cases (all observations) |       3 |        7 | Original check groups versus source targets; 3 paired source targets and 4 unpaired.                          |
| Raw diagnostics                  |       3 |        7 | Original raw and captured configured/suppressed scoped observations; unfiltered channels remain in evidence.  |

## One-sided cases

| Disposition                                                                                                               | Swagger-only | TypeSpec-only |
| ------------------------------------------------------------------------------------------------------------------------- | -----------: | ------------: |
| **Swagger False positives**                                                                                               |            0 |             0 |
| **TypeSpec False Positives**                                                                                              |            0 |             0 |
| **Functional issues - Swagger**                                                                                           |            0 |             0 |
| **Functional issues - TypeSpec**                                                                                          |            0 |             0 |
| &nbsp;&nbsp;No confirmed required original gap in this denominator                                                        |            0 |             0 |
| **TypeSpec Improvements**                                                                                                 |            0 |             0 |
| **Needs investigation**                                                                                                   |            0 |             4 |
| &nbsp;&nbsp;Concrete source targets' selector/version relationship; [exact remaining fields](../../numeric-coverage.json) |            0 |             4 |
| **Outside comparison scope**                                                                                              |            0 |             0 |
| **Total (unique observed cases)**                                                                                         |        **0** |         **4** |

There are no unresolved valid original identities. Broader source checks overlap source-only targets; do not add them again.

## Function-level coverage

| Swagger behavior                 | TypeSpec outcome and limit                                                                                                                                           |
| -------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Pageable GET/POST200 value array | **3/3 original checks detected.** Exact operation/body/property identity retains the original array predicate.                                                       |
| OperationId List selector        | **Four separately measured broader source checks.** @list permits contexts outside the original _List selector. These are not extra original recall credit.          |
| Body and variant controls        | **Pinned violating/compliant controls retained.** Missing/non-model bodies and variants do not create additional original findings without actual baseline evidence. |

## Notes

- **Count basis:**3 independently valid original checks;3 detected. Original false positives:0; confirmed required gaps:0; pending original decisions:0.
- **TypeSpec impact and files:** 4 compiling projects have scoped observed configured or captured suppressed diagnostics; 5 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4342` is retained only as historical assessment provenance, not as an impacted-file count.
- **Percentage:**3/3 = 100.00%, exact frozen-baseline original-finding recall. It is not a lower bound or a TypeSpec-total/Swagger-total ratio. Broader rule-policy parity is not claimed.
- **Difference:**Same Coverage operands:3 - 7 = -4; absolute difference4; relative absolute difference133.333333% with Swagger-valid denominator3. This is valid-group bookkeeping, not recall or missed-defect count.
- **Raw difference:**3 - 7 = -4; absolute net difference4; relative absolute net difference133.333333% with Swagger-raw denominator3. Project-wise absolute sum4; Swagger-higher excess0, TypeSpec-higher excess4. Project/member rows use their own Swagger denominator; zero gives Not applicable. [Full same-scope metrics](../../signed-cause-ledger.json).
- **Population scope:**490/490 complete canonical and metadata projects,0 failures. Each match aligns its own original version and selected/source owner; global all-version source projection parity is not assumed.
- **Revisions and run policy:**Source`216ccf8e69c96faa956791399edc4fe648bd70d9`, core`c2b1bf62972de761df5aefe4337d611dc5e25c34`, compiler1.18.1, specs`6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`; baseline identity`7eebd1aed4f40d8305c29be3ecbf6b4ee4585db2f4b3b1b4fe5c800fac7583d8`. Saved-evidence reanalysis only; no new corpus, install, production change or Swagger generation.
- **Suppression scope:**612 configured,0 suppressed in the main group; member slices retain their actual families.
- **Evidence:**[Complete numerical assessment](../../numeric-coverage.md), [all identities](../../numeric-coverage.json), pinned capture/control and recovery receipts. Focused collision controls and report contract checks are separate from policy acceptance.
