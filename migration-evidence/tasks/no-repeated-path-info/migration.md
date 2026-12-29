# Migration report: `RepeatedPathInfo`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`RepeatedPathInfo`](https://github.com/Azure/azure-openapi-validator/blob/e1b8b207a196cf2fc288593efec22e6e38ab98d5/docs/repeated-path-info.md).
- **TypeSpec rules:** [`no-repeated-path-info`](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/no-repeated-path-info.ts).
- **Implementation PR:** [Azure/typespec-azure#5526](https://github.com/Azure/typespec-azure/pull/5526)

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |                                       Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | -----------------------------------------------: | -------------------------: | ---------------------------: |
|                             59 |                              61 | 100.00% (Swagger valid-key counterpart coverage) |                         24 |                           24 |

## Why diagnostic counts differ

Grouped findings use actual original member/check and TypeSpec semantic-operation/check
identities. Equivalent cases count proven same-check relation components once on each
side; their original and warning endpoint counts are retained separately. Raw occurrences
and conservative source-location summaries are not substituted for these groups.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                                                                                            |
| -------------------------------- | ------: | -------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Equivalent cases                 |      59 |       59 | 59 original check keys reach 59 distinct warnings; actual type IDs, selected-source mapping and exact check witnesses establish the relations. [Ledger](full-case-assessment.md#same-check-relations). |
| Swagger False positives          |       0 |        - | Every counted original key has an independent retained-document predicate witness; input/file repetitions remain raw observations.                                                                     |
| TypeSpec False Positives         |       - |        0 | All scoped source checks have actual target and documented predicate witnesses; source-only checks are not automatically invalid.                                                                      |
| Functional issues                |       0 |        0 | Confirmed affected original cases with missing current owning warnings; status-policy decisions remain separate. [Causes](full-case-assessment.md#one-sided-causes).                                   |
| TypeSpec Improvements            |       - |        0 | Additional valid original-scope enforcement; this row can overlap shared groups and does not inflate the counterpart fraction. [Causes](full-case-assessment.md#one-sided-causes).                     |
| Grouped cases (all observations) |      59 |       61 | Original keys are 59 matched plus 0 unpaired; TypeSpec checks are 59 matched plus 2 unpaired.                                                                                                          |
| Raw diagnostics                  |      59 |       61 | TypeSpec qualified-rule total 61; 0 unrelated checks excluded with the full ledger retained. No raw occurrence is deleted for sharing a location.                                                      |

Matching grouped totals do not imply individual diagnostics pair, and shared keys
do not establish operation-level, path-level, or API-version-level parity.

## One-sided cases

The complete typed ledger has **0 Swagger-only** and
**2 TypeSpec-only** observed check keys. Parent rows are
additive; children explain those rows. Observation side does not determine responsibility.

| Disposition                                                                                                                                                 | Swagger-only | TypeSpec-only |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------- | -----------: | ------------: |
| **Swagger False positives**                                                                                                                                 |            0 |             0 |
| **TypeSpec False Positives**                                                                                                                                |            0 |             0 |
| **Functional issues - Swagger**                                                                                                                             |            0 |             0 |
| **Functional issues - TypeSpec**                                                                                                                            |            0 |             0 |
| **TypeSpec Improvements**                                                                                                                                   |            0 |             0 |
| **Needs investigation**                                                                                                                                     |            0 |             0 |
| **Outside comparison scope**                                                                                                                                |            0 |             2 |
| &nbsp;&nbsp;Source/selected response or operation scope, removed declarations and SDK-only owners; [exact causes](full-case-assessment.md#one-sided-causes) |            0 |             2 |
| **Total (unique observed cases)**                                                                                                                           |        **0** |         **2** |

_Comparison limits (overlapping, not additional cases):_ source-program versus
selected emitted-version linting, actual SDK-only ownership and policy alignment remain
explicit. No M:M combined score or migration acceptance is inferred.

## Function-level coverage

| Swagger behavior                                     | TypeSpec outcome and limit                                                                                                                                                                                                                 |
| ---------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| PUT properties bag repeats a path or query wire name | **Observed checks covered** —59 original operation/property checks pair with59 actual source check instances. [Evidence](full-case-assessment.md).                                                                                         |
| Inherited properties and JSON aliases                | **Source and controls verified** —actual property targets, JSON names and full parameter/sourceProperty ancestry are retained;61 raw checks are not collapsed to51 locations. [Evidence](full-case-assessment.md).                         |
| Read visibility, templates and selected version      | **Limits explicit** —read-only fields are not exempt. Two removed-resource source checks are valid but outside selected emission; PATCH/top-level/nonmodel cases remain outside the owning predicate. [Evidence](full-case-assessment.md). |

## Notes

- **Count basis:** 59 independently valid original keys and 61 independently valid source semantic-check groups. The 51 source-location/message keys are a separate conservative summary. Distinct source operations sharing a location remain distinct checks.
- **TypeSpec impact and files:** 24 compiling projects have scoped observed configured or captured suppressed diagnostics; 24 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4,342` is retained only as historical assessment provenance, not as an impacted-file count.
- **Percentage:** 59 / 59 = 100.00% (Swagger valid-key counterpart coverage); observed valid original keys with exact counterparts, not raw-count similarity, source-location overlap or full semantic equivalence.
- **Difference:** 59 - 61 = -2 using the declared semantic-check keys. One combined TypeSpec warning may cover several distinct original checks; this is not a bug count.
- **Raw difference:** 59 - 61 = -2; per-project opposing excesses +0 - 2, absolute2, 488 equal-count projects. [Complete signed ledger](full-case-assessment.md#signed-accounting).
- **Population scope:**490/490 source-program and metadata executions succeeded, with zero metadata failures. All original baseline99960 files were verified before and after; no Swagger regeneration occurred.
- **Revisions and run policy:** source `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, compiler1.18.1, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`; source/target-only/frozen-reference/capture-suppressed. Actual canonical configured and suppressed arrays are preserved. Current receipts replace unsupported historical target attribution, not older evidence identities.
- **Validation:** all-file/package/source/channel audit passed; combined ARM328/10-files and TCGC45/2-files controls retain their joint scopes. The66 selected compiled controls and41 applicable portable controls passed; six future-rule fixtures remain not applicable. Public saved-file audit and representative downloaded shared controls passed, not full regeneration. [Source packet](https://github.com/msyyc/typespec-azure/releases/download/migration-unassessed-20261229-native/historical-216-native-semantic.zip) / [release](https://github.com/msyyc/typespec-azure/releases/tag/migration-unassessed-20261229-native).
- **Evidence:** [Complete rule/member case ledger and source-backed examples](full-case-assessment.md). Production code, default activation, enablement, CI approval, general policy retirement and migration acceptance remain separate decisions.
- **Count-unit change:** the earlier51 valid source-location groups remain correct as that summary. Coverage now uses61 actual operation/property check instances; all59 matched and two removed-version checks are retained rather than normalized by position.
