# Migration report: DescriptionMustNotBeNodeName

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/9e03f00be50eb31a81c14cd9a86315883698bde5/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [DescriptionMustNotBeNodeName / R3011](https://github.com/Azure/azure-openapi-validator/blob/e1b8b207a196cf2fc288593efec22e6e38ab98d5/packages/rulesets/src/native/legacyRules/DescriptionMustNotBeNodeName.ts).
- **TypeSpec rules:** [@azure-tools/typespec-azure-core/documentation-required](https://github.com/Azure/typespec-azure/blob/2c6596126f281d78ca06fb23afc9ef8ab37684b8/packages/typespec-azure-core/src/rules/require-docs.ts), only `uninformative`. See the [main report](../../migration.md) and [member matrix](../../refresh-assessment.md#owner-and-control-matrix).
- **Implementation PR:** [Azure/typespec-azure#5663](https://github.com/Azure/typespec-azure/pull/5663)

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |   Percentage | TypeSpec impacted projects | TypeSpec spec files |
| -----------------------------: | ------------------------------: | -----------: | -------------------------: | ------------------: |
|                           7841 |                           8,351 | Not assessed |                        149 |                4338 |

The TypeSpec total independently satisfies the captured authored-name/placeholder predicate. Actual retained schema/name/description values independently confirm all 7,841 Swagger project/path groups, without relying on captured message text. The SQL image witness supplies one explicitly paired same-check group; complete correspondence remains separate.

## Why diagnostic counts differ

Swagger groups use member + project + file-independent JSON path; TypeSpec groups use rule + check family + project + source file/line/column. They are different identity domains.

| Comparison                       | Swagger |     TypeSpec | Explanation                                                                                                                                                                                    |
| -------------------------------- | ------: | -----------: | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |       1 |            1 | Known subtotal: SQL `ColumnDataType.image` has an exact source/schema repeated-name witness. [Evidence](../../refresh-assessment.md#sql-name-check-witness). Remaining matching is unassessed. |
| Swagger False positives          |       0 |            - | All 7,841 grouped keys have actual retained string descriptions matching the real node name/context key or placeholder predicate, with trim/period/case normalization.                         |
| TypeSpec False Positives         |       - |            0 | Independent message predicate recount confirms all retained 8,351 source/check buckets under the actual source policy. This is not universal Swagger-policy matching.                          |
| Functional issues                |       0 |            0 | No confirmed affected-group missing predicate from this member's saved analysis. Residual matching is not accepted or waived.                                                                  |
| TypeSpec Improvements            |       - | Not assessed | Source-only/current-name targets have verified examples, but the complete valid unmatched count is not paired.                                                                                 |
| Grouped cases (all observations) |    7841 |         8351 | Observed path keys versus source/check buckets; four extra semantic name diagnostics share source identities.                                                                                  |
| Raw diagnostics                  |   88500 |         8355 | 7,852 configured + 503 captured suppressed. Exclude 32 blank and 11,260 broader missing-doc occurrences, not unknown member attribution.                                                       |

Matching grouped totals do not imply individual diagnostics pair, and shared keys do not establish operation-level, path-level, or API-version-level parity.

## One-sided cases

Project guards are 107 overlapping projects, zero Swagger-only projects and 42 TypeSpec-only projects. Exact diagnostic-key one-sided sets remain unassessed; source-only examples do not substitute for a complete emitted-target join.

| Disposition                                                                                                                                                                  | Swagger-only | TypeSpec-only |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -----------: | ------------: |
| **Swagger False positives**                                                                                                                                                  |            0 |             0 |
| **TypeSpec False Positives**                                                                                                                                                 |            0 |             0 |
| **Functional issues - Swagger**                                                                                                                                              |            0 |             0 |
| **Functional issues - TypeSpec**                                                                                                                                             |            0 |             0 |
| **TypeSpec Improvements**                                                                                                                                                    |            0 |  Not assessed |
| &nbsp;&nbsp;Removed versions, common/client imports, qualified/generated names and erased constant parameters have source witnesses, not complete unmatched-case attribution |            0 |  Not assessed |
| **Needs investigation**                                                                                                                                                      | Not assessed |  Not assessed |
| &nbsp;&nbsp;Recover exact member/path/version and source-owner matching beyond the single SQL image witness                                                                  | Not assessed |  Not assessed |
| **Outside comparison scope**                                                                                                                                                 |            0 |             0 |
| **Total (unique observed cases)**                                                                                                                                            | Not assessed |  Not assessed |

_Comparison limit (overlapping, not additional cases):_ source/version and naming tags overlap. Advisor's removed `PriorityName`, compatibility types, common imports, IoTOperations version members, Fleet qualified names, Manufacturing's key and RecoveryServicesBackup's constant parameter are retained in the [source inventory](../../runs/native-20261118/investigation.json), not summed as independent missing defects.

SQL has 65,199 raw / 849 path keys / 613 TypeSpec occurrences; Network has 17,221 / 912 / 936. SQL's 3,774 ColumnDataType occurrences at 34 member paths retain 34 reported-document and 3,740 input-fallback labels. Across the shard, 80,659 fallback versus 7,841 reported-document observations do not restore callback provenance. Other projects sum to 6,080/6,806, including ContainerApps 192/255 and Reservations 138/185. Preserve these opposing residuals.

## Function-level coverage

| Swagger behavior                                                            | TypeSpec outcome and limit                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| --------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Trim, remove periods, case-fold name equality and placeholder `description` | **Covered narrower source predicate.** [Source normalization and quality branch](https://github.com/Azure/typespec-azure/blob/2c6596126f281d78ca06fb23afc9ef8ab37684b8/packages/typespec-azure-core/src/rules/require-docs.ts#L36-L75) and [canonical controls](https://github.com/Azure/typespec-azure/blob/2c6596126f281d78ca06fb23afc9ef8ab37684b8/packages/typespec-azure-core/test/rules/require-docs.test.ts#L188-L274) match the captured predicate. Exact emitted target correspondence is partial. |
| Enum members, named/unnamed variants, models, operations and properties     | **Source-target coverage with retained controls.** Semantic diagnostics remain individual raw occurrences even when they share a source bucket; generated schema naming is not automatically equivalent.                                                                                                                                                                                                                                                                                                    |
| Ordinary JSON-renamed properties                                            | **Different authored-name policy.** [Control](https://github.com/Azure/typespec-azure/blob/2c6596126f281d78ca06fb23afc9ef8ab37684b8/packages/typespec-azure-core/test/rules/require-docs.test.ts#L234-L246) and [injected results](../../runs/native-20261118/documentation-control-results.json) distinguish authored-name violation from wire-name compliance.                                                                                                                                            |
| Operation/effective HTTP verb and parameter/multipart naming                | **Distinct metadata policies.** [HTTP controls](https://github.com/Azure/typespec-azure/blob/2c6596126f281d78ca06fb23afc9ef8ab37684b8/packages/typespec-azure-core/test/rules/require-docs.test.ts#L276-L352) retain path/query/header names and authored part names. Status-code name checks are exempt; blank checks remain independent.                                                                                                                                                                  |
| Suppressions and default activation                                         | **Measured suppression capture; activation separately tested.** Commerce's two and PolicyTrackedResourcesApi's one captured suppressed events explain configured-only missing project overlap. Target-only capture does not establish every project's defaults.                                                                                                                                                                                                                                             |

## Notes

- **Count basis:** independent TypeSpec normalization recount establishes 8,351 valid source/check buckets, not 8,351 matched Swagger defects. Independent actual-schema inspection confirms 7,841 valid Swagger groups; only explicitly evidenced cross-linter relations count toward Equivalent cases.
- **TypeSpec impact and files:** 149 diagnostic-bearing compiling projects. Imported/common declarations can create findings in several entrypoints; source-owner attribution is not complete. The input metric is 4,338 unique spec-owned `.tsp` frozen project-snapshot paths across the same 490-project assessment, excluding JSON/assets and unlisted shared/compiler/library imports. It is not exhaustive compiler inputs or the diagnostic-source-file subset. [Recovered basis](../../baseline-recovery.json).
- **Percentage:** Not assessed; 107/107 is project overlap, not recall.
- **Difference:** valid grouped bookkeeping `7,841 - 8,351 = -510`; key domains differ, so this is not 510 proved additional defects or missing matches.
- **Raw difference:** `88,500 - 8,355 = 80,145 = 81,167 - 1,022`; 22 Swagger-higher, 108 TypeSpec-higher and 360 equal projects. Keep the complete [signed/absolute/relative ledger](../../runs/native-20261118/per-project-counts.json).
- **Population scope:** 490/490 ARM projects, zero failures; unprojected source versus selected-version saved Swagger. Historical 462/468 configured snapshot is not added.
- **Revisions and run policy:** these detailed events are November candidate `2c6596126f281d78ca06fb23afc9ef8ab37684b8`, core `8574d5453f7bf9a07dc09bd41edac579af71d94b`, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`; baseline `swagger-arm-20261117-6eeeaa99`. The source/test blobs match December `216ccf8...`, but its closure and compact capture remain separate. No relabeled fresh execution.
- **Validation:** retain canonical/injected controls at their recorded revision; no tests newly executed. [Validation limits](../../evidence-details.md#current-run-validation) remain separate from [Azure/azure-rest-api-specs#48090](https://github.com/Azure/azure-rest-api-specs/pull/48090), whose annotations are absent from this corpus.
- **Evidence:** [main report](../../migration.md), [recount](../../refresh-recount.json), [actual-schema and snapshot recovery](../../baseline-recovery.json), [quality events](../../runs/native-20261118/native-quality.jsonl), [source/schema mechanism](../../evidence-details.md#current-count-investigation), and [historical investigation](https://github.com/Azure/typespec-azure/blob/3753a319f32f3926005536029f9ff32b94f3c905/packages/typespec-lintdiff/test/fixtures/DescriptionMustNotBeNodeName/migration.md). No new policy retirement or production change is authorized.
