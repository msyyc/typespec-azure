# Migration report: `LroExtension`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [LroExtension](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/packages/rulesets/src/spectral/az-common.ts#L102-L114).
- **TypeSpec rules:** [lro-missing-polling-metadata](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/lro-missing-polling-metadata.ts); inspected delegated [PUT](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/arm-put-response-codes.ts), [DELETE](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/arm-delete-response-codes.ts), [POST](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/arm-post-response-codes.ts) response-code owners.
- **Implementation PR:** [Azure/typespec-azure#5652](https://github.com/Azure/typespec-azure/pull/5652)

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |                                      Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | ----------------------------------------------: | -------------------------: | ---------------------------: |
|                             41 |                              14 | 34.15% (Swagger valid-key counterpart coverage) |                          5 |                           11 |

## Why diagnostic counts differ

Grouped findings use actual original member/check and TypeSpec semantic-operation/check
identities. Equivalent cases count proven same-check relation components once on each
side; their original and warning endpoint counts are retained separately. Raw occurrences
and conservative source-location summaries are not substituted for these groups.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                                                                                                  |
| -------------------------------- | ------: | -------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Equivalent cases                 |      14 |       14 | 14 original check keys reach 14 distinct warnings; actual type IDs, selected-source mapping and exact check witnesses establish the relations. [Ledger](../../full-case-assessment.md#same-check-relations). |
| Swagger False positives          |       0 |        - | Every counted original key has an independent retained-document predicate witness; input/file repetitions remain raw observations.                                                                           |
| TypeSpec False Positives         |       - |        0 | All scoped source checks have actual target and documented predicate witnesses; source-only checks are not automatically invalid.                                                                            |
| Functional issues                |       8 |        0 | Confirmed affected original cases with missing current owning warnings; status-policy decisions remain separate. [Causes](../../full-case-assessment.md#one-sided-causes).                                   |
| TypeSpec Improvements            |       - |        0 | Additional valid original-scope enforcement; this row can overlap shared groups and does not inflate the counterpart fraction. [Causes](../../full-case-assessment.md#one-sided-causes).                     |
| Grouped cases (all observations) |      41 |       14 | Original keys are 14 matched plus 27 unpaired; TypeSpec checks are 14 matched plus 0 unpaired.                                                                                                               |
| Raw diagnostics                  |      41 |       14 | TypeSpec qualified-rule total 20; 6 unrelated checks excluded with the full ledger retained. No raw occurrence is deleted for sharing a location.                                                            |

Matching grouped totals do not imply individual diagnostics pair, and shared keys
do not establish operation-level, path-level, or API-version-level parity.

## One-sided cases

The complete typed ledger has **27 Swagger-only** and
**0 TypeSpec-only** observed check keys. Parent rows are
additive; children explain those rows. Observation side does not determine responsibility.

| Disposition                                                                                                                                                                                                                                                                                                                                                  | Swagger-only | TypeSpec-only |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -----------: | ------------: |
| **Swagger False positives**                                                                                                                                                                                                                                                                                                                                  |            0 |             0 |
| **TypeSpec False Positives**                                                                                                                                                                                                                                                                                                                                 |            0 |             0 |
| **Functional issues - Swagger**                                                                                                                                                                                                                                                                                                                              |            0 |             0 |
| **Functional issues - TypeSpec**                                                                                                                                                                                                                                                                                                                             |            8 |             0 |
| &nbsp;&nbsp;Three unregistered and five list-registered202 operations escape the applicable trigger/root traversal; [cases](../../full-case-assessment.md#one-sided-causes), [Azure/typespec-azure#6395](https://github.com/Azure/typespec-azure/issues/6395), related with [Azure/typespec-azure#6444](https://github.com/Azure/typespec-azure/issues/6444) |            8 |             0 |
| **TypeSpec Improvements**                                                                                                                                                                                                                                                                                                                                    |            0 |             0 |
| **Needs investigation**                                                                                                                                                                                                                                                                                                                                      |           19 |             0 |
| &nbsp;&nbsp;Captured-suppressed status contracts need approval as original-marker substitutes, not another capture; [actual contexts](../../full-case-assessment.md#one-sided-causes)                                                                                                                                                                        |           19 |             0 |
| **Outside comparison scope**                                                                                                                                                                                                                                                                                                                                 |            0 |             0 |
| **Total (unique observed cases)**                                                                                                                                                                                                                                                                                                                            |       **27** |         **0** |

_Comparison limits (overlapping, not additional cases):_ source-program versus
selected emitted-version linting, actual SDK-only ownership and policy alignment remain
explicit. No M:M combined score or migration acceptance is inferred.

## Function-level coverage

| Swagger behavior                                     | TypeSpec outcome and limit                                                                                                                                                                                                                                                                                                      |
| ---------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 202 operations without a required LRO flag           | **Observed direct subset covered** —14 exact selected-rule counterparts among41 original checks; eight uncovered and19 status-policy decisions remain separate. [Evidence](../../full-case-assessment.md).                                                                                                                      |
| Unregistered and list-registered accepted operations | **Confirmed missing ownership** —three unregistered and five list-registered concrete selected202 cases have no retained warning from the selected or three inspected status owners; include Components purge, ApiManagement reconnect and custom backup/security/AppService routes. [Evidence](../../full-case-assessment.md). |
| Registered PUT/DELETE/POST status contracts          | **Policy decision, not missing data** —19 original residuals have actual captured-suppressed status warnings. Their stricter status/semantic-LRO policies are not automatically approved literal-marker substitutes. [Evidence](../../full-case-assessment.md).                                                                 |
| Header-only sibling boundary                         | **Excluded from this numeric202 member** —HorizonDb belongs only to [XMSLongRunningOperationProperty](../XMSLongRunningOperationProperty/migration.md). This member retains14 warnings and zero extra findings; no sibling warning is allocated here.                                                                           |

## Notes

- **Count basis:** 41 independently valid original keys and 14 independently valid source semantic-check groups. The 14 source-location/message keys are a separate conservative summary. Distinct source operations sharing a location remain distinct checks.
- **TypeSpec impact and files:** 5 compiling projects have scoped observed configured or captured suppressed diagnostics; 11 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4,342` is retained only as historical assessment provenance, not as an impacted-file count.
- **Percentage:** 14 / 41 = 34.15% (Swagger valid-key counterpart coverage); observed valid original keys with exact counterparts, not raw-count similarity, source-location overlap or full semantic equivalence.
- **Difference:** 41 - 14 = 27 using the declared semantic-check keys. One combined TypeSpec warning may cover several distinct original checks; this is not a bug count.
- **Raw difference:** 41 - 14 = 27; per-project opposing excesses +27 - 0, absolute27, 476 equal-count projects. [Complete signed ledger](../../full-case-assessment.md#member-lroextension-signed-accounting).
- **Population scope:**490/490 source-program and metadata executions succeeded, with zero metadata failures. All original baseline99960 files were verified before and after; no Swagger regeneration occurred.
- **Revisions and run policy:** source `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, compiler1.18.1, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`; source/target-only/frozen-reference/capture-suppressed. Actual canonical configured and suppressed arrays are preserved. Current receipts replace unsupported historical target attribution, not older evidence identities.
- **Validation:** all-file/package/source/channel audit passed; combined ARM328/10-files and TCGC45/2-files controls retain their joint scopes. The66 selected compiled controls and41 applicable portable controls passed; six future-rule fixtures remain not applicable. Public saved-file audit and representative downloaded shared controls passed, not full regeneration. [Source packet](https://github.com/msyyc/typespec-azure/releases/download/migration-unassessed-20261229-native/historical-216-native-semantic.zip) / [release](https://github.com/msyyc/typespec-azure/releases/tag/migration-unassessed-20261229-native).
- **Member ledger:** [Separately filtered keys, events, exclusions and signed causes](full-case-ledger.json).
- **Evidence:** [Complete rule/member case ledger and source-backed examples](../../full-case-assessment.md). Production code, default activation, enablement, CI approval, general policy retirement and migration acceptance remain separate decisions.
