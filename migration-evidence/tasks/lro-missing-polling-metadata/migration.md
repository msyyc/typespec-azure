# Migration report: missing LRO polling metadata

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [LroExtension](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/packages/rulesets/src/spectral/az-common.ts#L102-L114), [XMSLongRunningOperationProperty](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/packages/rulesets/src/spectral/functions/xms-long-running-operation-property.ts).
- **TypeSpec rules:** [lro-missing-polling-metadata](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/lro-missing-polling-metadata.ts); inspected delegated owners [arm-put-operation-response-codes](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/arm-put-response-codes.ts), [arm-delete-operation-response-codes](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/arm-delete-response-codes.ts), [arm-post-operation-response-codes](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/arm-post-response-codes.ts).
- **Implementation PR:** [Azure/typespec-azure#5652](https://github.com/Azure/typespec-azure/pull/5652)

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |                                      Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | ----------------------------------------------: | -------------------------: | ---------------------------: |
|                             47 |                              20 | 42.55% (Swagger valid-key counterpart coverage) |                          8 |                           15 |

## Why diagnostic counts differ

Grouped findings use actual original member/check and TypeSpec semantic-operation/check
identities. Equivalent cases count proven same-check relation components once on each
side; their original and warning endpoint counts are retained separately. Raw occurrences
and conservative source-location summaries are not substituted for these groups.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                                                                                            |
| -------------------------------- | ------: | -------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Equivalent cases                 |      19 |       19 | 20 original check keys reach 19 distinct warnings; actual type IDs, selected-source mapping and exact check witnesses establish the relations. [Ledger](full-case-assessment.md#same-check-relations). |
| Swagger False positives          |       0 |        - | Every counted original key has an independent retained-document predicate witness; input/file repetitions remain raw observations.                                                                     |
| TypeSpec False Positives         |       - |        0 | All scoped source checks have actual target and documented predicate witnesses; source-only checks are not automatically invalid.                                                                      |
| Functional issues                |       8 |        0 | Confirmed affected original cases with missing current owning warnings; status-policy decisions remain separate. [Causes](full-case-assessment.md#one-sided-causes).                                   |
| TypeSpec Improvements            |       - |        1 | Additional valid original-scope enforcement; this row can overlap shared groups and does not inflate the counterpart fraction. [Causes](full-case-assessment.md#one-sided-causes).                     |
| Grouped cases (all observations) |      47 |       20 | Original keys are 20 matched plus 27 unpaired; TypeSpec checks are 19 matched plus 1 unpaired.                                                                                                         |
| Raw diagnostics                  |      47 |       20 | TypeSpec qualified-rule total 20; 0 unrelated checks excluded with the full ledger retained. No raw occurrence is deleted for sharing a location.                                                      |

Matching grouped totals do not imply individual diagnostics pair, and shared keys
do not establish operation-level, path-level, or API-version-level parity.

## One-sided cases

The complete typed ledger has **27 Swagger-only** and
**1 TypeSpec-only** observed check keys. Parent rows are
additive; children explain those rows. Observation side does not determine responsibility.

| Disposition                                                                                                                                                                                                                                                                                                                                            | Swagger-only | TypeSpec-only |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -----------: | ------------: |
| **Swagger False positives**                                                                                                                                                                                                                                                                                                                            |            0 |             0 |
| **TypeSpec False Positives**                                                                                                                                                                                                                                                                                                                           |            0 |             0 |
| **Functional issues - Swagger**                                                                                                                                                                                                                                                                                                                        |            0 |             0 |
| **Functional issues - TypeSpec**                                                                                                                                                                                                                                                                                                                       |            8 |             0 |
| &nbsp;&nbsp;Three unregistered and five list-registered202 operations escape the applicable trigger/root traversal; [cases](full-case-assessment.md#one-sided-causes), [Azure/typespec-azure#6395](https://github.com/Azure/typespec-azure/issues/6395), related with [Azure/typespec-azure#6444](https://github.com/Azure/typespec-azure/issues/6444) |            8 |             0 |
| **TypeSpec Improvements**                                                                                                                                                                                                                                                                                                                              |            0 |             1 |
| **Needs investigation**                                                                                                                                                                                                                                                                                                                                |           19 |             0 |
| &nbsp;&nbsp;Captured-suppressed status contracts need approval as original-marker substitutes, not another capture; [actual contexts](full-case-assessment.md#one-sided-causes)                                                                                                                                                                        |           19 |             0 |
| **Outside comparison scope**                                                                                                                                                                                                                                                                                                                           |            0 |             0 |
| **Total (unique observed cases)**                                                                                                                                                                                                                                                                                                                      |       **27** |         **1** |

_Comparison limits (overlapping, not additional cases):_ source-program versus
selected emitted-version linting, actual SDK-only ownership and policy alignment remain
explicit. No M:M combined score or migration acceptance is inferred.

## Function-level coverage

| Swagger behavior                                                  | TypeSpec outcome and limit                                                                                                                                                                                                                                                                                                |
| ----------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| PATCH202/collection-action POST202 and qualifying polling headers | **Selected source predicates measured** —20 original member/check keys reach19 warnings; source metadata rather than a literal flag is the intended TypeSpec contract. [Evidence](full-case-assessment.md).                                                                                                               |
| Unregistered and list-registered accepted operations              | **Confirmed missing ownership** —three unregistered and five list-registered concrete selected202 cases have no retained warning from the selected or three inspected status owners; include Components purge, ApiManagement reconnect and custom backup/security/AppService routes. [Evidence](full-case-assessment.md). |
| Registered PUT/DELETE/POST status contracts                       | **Policy decision, not missing data** —19 original residuals have actual captured-suppressed status warnings. Their stricter status/semantic-LRO policies are not automatically approved literal-marker substitutes. [Evidence](full-case-assessment.md).                                                                 |
| Legacy true flag without source polling semantics                 | **Additional valid TypeSpec check** —HorizonDb's true saved flag satisfies Swagger while source polling metadata is absent; keep the one source finding without inflating original recall. [Evidence](full-case-assessment.md).                                                                                           |

## Notes

- **Count basis:** 47 independently valid original keys and 20 independently valid source semantic-check groups. The 20 source-location/message keys are a separate conservative summary. Distinct source operations sharing a location remain distinct checks.
- **TypeSpec impact and files:** 8 compiling projects have scoped observed configured or captured suppressed diagnostics; 15 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4,342` is retained only as historical assessment provenance, not as an impacted-file count.
- **Percentage:** 20 / 47 = 42.55% (Swagger valid-key counterpart coverage); observed valid original keys with exact counterparts, not raw-count similarity, source-location overlap or full semantic equivalence.
- **Difference:** 47 - 20 = 27 using the declared semantic-check keys. One combined TypeSpec warning may cover several distinct original checks; this is not a bug count.
- **Raw difference:** 47 - 20 = 27; per-project opposing excesses +28 - 1, absolute29, 474 equal-count projects. [Complete signed ledger](full-case-assessment.md#signed-accounting).
- **Population scope:**490/490 source-program and metadata executions succeeded, with zero metadata failures. All original baseline99960 files were verified before and after; no Swagger regeneration occurred.
- **Revisions and run policy:** source `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, compiler1.18.1, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`; source/target-only/frozen-reference/capture-suppressed. Actual canonical configured and suppressed arrays are preserved. Current receipts replace unsupported historical target attribution, not older evidence identities.
- **Validation:** all-file/package/source/channel audit passed; combined ARM328/10-files and TCGC45/2-files controls retain their joint scopes. The66 selected compiled controls and41 applicable portable controls passed; six future-rule fixtures remain not applicable. Public saved-file audit and representative downloaded shared controls passed, not full regeneration. [Source packet](https://github.com/msyyc/typespec-azure/releases/download/migration-unassessed-20261229-native/historical-216-native-semantic.zip) / [release](https://github.com/msyyc/typespec-azure/releases/tag/migration-unassessed-20261229-native).
- **Evidence:** [Complete rule/member case ledger and source-backed examples](full-case-assessment.md). Production code, default activation, enablement, CI approval, general policy retirement and migration acceptance remain separate decisions.
