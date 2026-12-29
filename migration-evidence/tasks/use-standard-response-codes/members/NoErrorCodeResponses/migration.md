# Migration report: `NoErrorCodeResponses`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [NoErrorCodeResponses](https://github.com/Azure/azure-openapi-validator/blob/55717c46eebaa1e25b403510c9f131f3aaa395e9/packages/rulesets/src/spectral/functions/no-error-code-responses.ts).
- **TypeSpec rules:** [use-standard-response-codes](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/use-standard-response-codes.ts).
- **Implementation PR:** [Azure/typespec-azure#5556](https://github.com/Azure/typespec-azure/pull/5556)

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |                                       Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | -----------------------------------------------: | -------------------------: | ---------------------------: |
|                            155 |                             196 | 100.00% (Swagger valid-key counterpart coverage) |                         22 |                           59 |

## Why diagnostic counts differ

Grouped findings use actual original member/check and TypeSpec semantic-operation/check
identities. Equivalent cases count proven same-check relation components once on each
side; their original and warning endpoint counts are retained separately. Raw occurrences
and conservative source-location summaries are not substituted for these groups.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                                                                                                    |
| -------------------------------- | ------: | -------: | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |     154 |      154 | 155 original check keys reach 154 distinct warnings; actual type IDs, selected-source mapping and exact check witnesses establish the relations. [Ledger](../../full-case-assessment.md#same-check-relations). |
| Swagger False positives          |       0 |        - | Every counted original key has an independent retained-document predicate witness; input/file repetitions remain raw observations.                                                                             |
| TypeSpec False Positives         |       - |        0 | All scoped source checks have actual target and documented predicate witnesses; source-only checks are not automatically invalid.                                                                              |
| Functional issues                |       0 |        0 | Confirmed affected original cases with missing current owning warnings; status-policy decisions remain separate. [Causes](../../full-case-assessment.md#one-sided-causes).                                     |
| TypeSpec Improvements            |       - |        1 | Additional valid original-scope enforcement; this row can overlap shared groups and does not inflate the counterpart fraction. [Causes](../../full-case-assessment.md#one-sided-causes).                       |
| Grouped cases (all observations) |     155 |      196 | Original keys are 155 matched plus 0 unpaired; TypeSpec checks are 154 matched plus 42 unpaired.                                                                                                               |
| Raw diagnostics                  |     155 |      196 | TypeSpec qualified-rule total 398; 202 unrelated checks excluded with the full ledger retained. No raw occurrence is deleted for sharing a location.                                                           |

Matching grouped totals do not imply individual diagnostics pair, and shared keys
do not establish operation-level, path-level, or API-version-level parity.

## One-sided cases

The complete typed ledger has **0 Swagger-only** and
**42 TypeSpec-only** observed check keys. Parent rows are
additive; children explain those rows. Observation side does not determine responsibility.

| Disposition                                                                                                                                                       | Swagger-only | TypeSpec-only |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------------- | -----------: | ------------: |
| **Swagger False positives**                                                                                                                                       |            0 |             0 |
| **TypeSpec False Positives**                                                                                                                                      |            0 |             0 |
| **Functional issues - Swagger**                                                                                                                                   |            0 |             0 |
| **Functional issues - TypeSpec**                                                                                                                                  |            0 |             0 |
| **TypeSpec Improvements**                                                                                                                                         |            0 |             1 |
| **Needs investigation**                                                                                                                                           |            0 |             0 |
| **Outside comparison scope**                                                                                                                                      |            0 |            41 |
| &nbsp;&nbsp;Source/selected response or operation scope, removed declarations and SDK-only owners; [exact causes](../../full-case-assessment.md#one-sided-causes) |            0 |            41 |
| **Total (unique observed cases)**                                                                                                                                 |        **0** |        **42** |

_Comparison limits (overlapping, not additional cases):_ source-program versus
selected emitted-version linting, actual SDK-only ownership and policy alignment remain
explicit. No M:M combined score or migration acceptance is inferred.

## Function-level coverage

| Swagger behavior                                | TypeSpec outcome and limit                                                                                                                                                                                                                                                                          |
| ----------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| GET requires200 and permits only200/202/default | **Observed checks covered** —96 original GET keys have96 typed counterparts. Default is not required by the actual GET predicate. [Evidence](../../full-case-assessment.md).                                                                                                                        |
| NoErrorCodeResponses explicit disallowed code   | **Observed checks covered** —155 original code keys reach154 source warnings; one PATCH set warning covers two distinct400/404 checks without deleting either original case. [Evidence](../../full-case-assessment.md).                                                                             |
| Combined member overlap and PATCH contribution  | **Complete actual-check partition** —220 scoped warnings comprise96 GET,122 default-code and two relevant PATCH-set warnings. The other178 qualified-rule warnings remain excluded and retained. [Evidence](../../full-case-assessment.md).                                                         |
| Broader x-ms-paths and source/selected shapes   | **Additional/source-policy coverage** —one Solutions404 check is skipped by Swagger's paths-only code selector but also shares a GET counterpart. Forty-one combined unmatched source checks are outside the retained selected response/operation scope. [Evidence](../../full-case-assessment.md). |

## Notes

- **Count basis:** 155 independently valid original keys and 196 independently valid source semantic-check groups. The 193 source-location/message keys are a separate conservative summary. Distinct source operations sharing a location remain distinct checks.
- **TypeSpec impact and files:** 22 compiling projects have scoped observed configured or captured suppressed diagnostics; 59 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4,342` is retained only as historical assessment provenance, not as an impacted-file count.
- **Percentage:** 155 / 155 = 100.00% (Swagger valid-key counterpart coverage); observed valid original keys with exact counterparts, not raw-count similarity, source-location overlap or full semantic equivalence.
- **Difference:** 155 - 196 = -41 using the declared semantic-check keys. One combined TypeSpec warning may cover several distinct original checks; this is not a bug count.
- **Raw difference:** 155 - 196 = -41; per-project opposing excesses +0 - 41, absolute41, 486 equal-count projects. [Complete signed ledger](../../full-case-assessment.md#member-noerrorcoderesponses-signed-accounting).
- **Population scope:**490/490 source-program and metadata executions succeeded, with zero metadata failures. All original baseline99960 files were verified before and after; no Swagger regeneration occurred.
- **Revisions and run policy:** source `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, compiler1.18.1, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`; source/target-only/frozen-reference/capture-suppressed. Actual canonical configured and suppressed arrays are preserved. Current receipts replace unsupported historical target attribution, not older evidence identities.
- **Validation:** all-file/package/source/channel audit passed; combined ARM328/10-files and TCGC45/2-files controls retain their joint scopes. The66 selected compiled controls and41 applicable portable controls passed; six future-rule fixtures remain not applicable. Public saved-file audit and representative downloaded shared controls passed, not full regeneration. [Source packet](https://github.com/msyyc/typespec-azure/releases/download/migration-unassessed-20261229-native/historical-216-native-semantic.zip) / [release](https://github.com/msyyc/typespec-azure/releases/tag/migration-unassessed-20261229-native).
- **Member ledger:** [Separately filtered keys, events, exclusions and signed causes](full-case-ledger.json).
- **Evidence:** [Complete rule/member case ledger and source-backed examples](../../full-case-assessment.md). Production code, default activation, enablement, CI approval, general policy retirement and migration acceptance remain separate decisions.
