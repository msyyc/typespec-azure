# Migration report: DescriptiveDescriptionRequired

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/9e03f00be50eb31a81c14cd9a86315883698bde5/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [DescriptiveDescriptionRequired](https://github.com/Azure/azure-openapi-validator/blob/e1b8b207a196cf2fc288593efec22e6e38ab98d5/packages/rulesets/src/spectral/az-common.ts#L398-L409).
- **TypeSpec rules:** [@azure-tools/typespec-azure-core/documentation-required](https://github.com/Azure/typespec-azure/blob/2c6596126f281d78ca06fb23afc9ef8ab37684b8/packages/typespec-azure-core/src/rules/require-docs.ts), only `empty`. See the [main report](../../migration.md).
- **Implementation PR:** [Azure/typespec-azure#5663](https://github.com/Azure/typespec-azure/pull/5663)

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |     Percentage | TypeSpec impacted projects | TypeSpec spec files |
| -----------------------------: | ------------------------------: | -------------: | -------------------------: | ------------------: |
|                              0 |                              10 | Not applicable |                          4 |                4338 |

All ten source/check groups have captured explicit-blank violations. Their 32 raw semantic occurrences remain counted. Exact Network instance-to-emission mapping is a separate limit, not unknown TypeSpec validity.

## Why diagnostic counts differ

Groups use project + source file/line/column + blank check for TypeSpec; Swagger has no observed blank-diagnostic keys. The mapped production rule was evaluated, not omitted.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                                   |
| -------------------------------- | ------: | -------: | --------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |       0 |        0 | No Swagger diagnostic overlap. Empty-field evidence proves missed Swagger behavior, not equivalent emitted diagnostics.                       |
| Swagger False positives          |       0 |        - | Zero observed findings.                                                                                                                       |
| TypeSpec False Positives         |       - |        0 | Ten source/check buckets independently represent blank documentation under the actual source policy.                                          |
| Functional issues                |       0 |        4 | Four TypeSpec groups expose the Swagger truthy-selector false negative: one DataProtection operation and three RecoveryServicesBackup models. |
| TypeSpec Improvements            |       - |        1 | ResourceHealth's inherited-property blank augmentation is not emitted; one source-policy group.                                               |
| Grouped cases (all observations) |       0 |       10 | Four traced emitted groups + one source-only + five Network groups.                                                                           |
| Raw diagnostics                  |       0 |       32 | Zero configured + 32 captured suppressed; 27 Network instances remain individual diagnostics at five locations.                               |

Matching grouped totals do not imply individual diagnostics pair, and shared keys do not establish operation-level, path-level, or API-version-level parity.

## One-sided cases

There are zero Swagger-only, ten TypeSpec-only and zero shared observed groups.

| Disposition                                                                                                                                                  | Swagger-only |                                          TypeSpec-only |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------ | -----------: | -----------------------------------------------------: |
| **Swagger False positives**                                                                                                                                  |            0 |                                                      0 |
| **TypeSpec False Positives**                                                                                                                                 |            0 |                                                      0 |
| **Functional issues - Swagger**                                                                                                                              |            0 | [4](../../evidence-details.md#current-blank-witnesses) |
| &nbsp;&nbsp;One DataProtection operation and three RecoveryServicesBackup models have actual emitted `description: ""`, skipped before the Swagger function  |            0 |                                                      4 |
| **Functional issues - TypeSpec**                                                                                                                             |            0 |                                                      0 |
| **TypeSpec Improvements**                                                                                                                                    |            0 | [1](../../evidence-details.md#current-blank-witnesses) |
| &nbsp;&nbsp;ResourceHealth augments inherited AvailabilityStatus.name documentation; no blank field is emitted                                               |            0 |                                                      1 |
| **Needs investigation**                                                                                                                                      |            0 |     [5](../../runs/native-20261118/investigation.json) |
| &nbsp;&nbsp;Network's 27 instances at five locations have only two inventoried empty parameters; full emitted correspondence is pending, not source validity |            0 |                                                      5 |
| **Outside comparison scope**                                                                                                                                 |            0 |                                                      0 |
| **Total (unique observed cases)**                                                                                                                            |            0 |                                                     10 |

_Comparison limit (overlapping, not additional cases):_ repeated semantic instances and omitted emitted docs are different mechanisms. Network multiplicity is `1 + 1 + 10 + 6 + 9 = 27`, not five raw warnings. Historical Network compilation failure does not remove these newly retained November successful-program observations.

## Function-level coverage

| Swagger behavior                                       | TypeSpec outcome and limit                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| ------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| String-trim blank check                                | **Covered source predicate.** [Swagger function](https://github.com/Azure/azure-openapi-validator/blob/e1b8b207a196cf2fc288593efec22e6e38ab98d5/packages/rulesets/src/spectral/functions/descriptive-description-required.ts) rejects whitespace strings; its selector excludes `""`. [TypeSpec blank branch](https://github.com/Azure/typespec-azure/blob/2c6596126f281d78ca06fb23afc9ef8ab37684b8/packages/typespec-azure-core/src/rules/require-docs.ts#L152-L158) checks compiler docs without that false-negative precondition. |
| Missing versus meaningful versus explicitly empty docs | **Distinct tested outcomes.** [Canonical controls](https://github.com/Azure/typespec-azure/blob/2c6596126f281d78ca06fb23afc9ef8ab37684b8/packages/typespec-azure-core/test/rules/require-docs.test.ts#L98-L187) keep missing docs in another family and accept meaningful/punctuation-only content.                                                                                                                                                                                                                                  |
| Properties, parameters, members and template instances | **Captured source targets.** The semantic callbacks include enum members; do not add a duplicate manual loop or collapse template instances. Generated-only/uninstantiated shapes with unavailable metadata remain outside measured source targets.                                                                                                                                                                                                                                                                                  |
| Version/discriminator/status exemptions                | **Blank remains independently applicable.** The blank branch precedes the name and missing-doc exclusions. Canonical controls retain both violating and compliant cases.                                                                                                                                                                                                                                                                                                                                                             |
| Suppressions and source-only augmentation              | **Actual captured diagnostics.** [Direct/ancestor controls](../../runs/native-20261118/documentation-control-results.json) support pre-suppression observation on the same program; source-only ResourceHealth is not inferred from output absence alone.                                                                                                                                                                                                                                                                            |

## Notes

- **Count basis:** ten independently valid source/check buckets, 32 raw diagnostics. Exact emitted pairing is complete only for four documented blank cases.
- **TypeSpec impact and files:** four diagnostic-bearing projects; ten diagnostic source locations are not ten input files. Shared metadata recovers 4,338 unique spec-owned `.tsp` paths in all 490 frozen project snapshots. JSON/assets and unlisted library/shared compiler imports are excluded; this is not exhaustive compiler inputs. [Recovered basis](../../baseline-recovery.json).
- **Percentage:** Not applicable: zero valid observed Swagger baseline findings give a zero recall denominator.
- **Difference:** valid groups `0 - 10 = -10`; source groups and empty Swagger set are separately defined.
- **Raw difference:** `0 - 32 = -32`; four TypeSpec-higher projects, 486 equal. The five-group Network cause disposition corresponds to 27 raw instances, not five.
- **Population scope:** 490/490 ARM projects, no recorded failures; source versus selected-version Swagger. The previous 462-successful-project snapshot's five configured warnings is not added or used as the current total.
- **Revisions and run policy:** November detailed capture `2c6596126f281d78ca06fb23afc9ef8ab37684b8`, core `8574d5453f7bf9a07dc09bd41edac579af71d94b`, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`; immutable baseline `swagger-arm-20261117-6eeeaa99`. December source blobs match but its closure is not relabeled as this execution.
- **Validation:** retain assessed canonical/injected controls and saved selected-version field inspection; no controls newly executed. The upstream selector pin is source inspection, not a new Swagger run.
- **Evidence:** [member matrix](../../refresh-assessment.md), [recount](../../refresh-recount.json), [events](../../runs/native-20261118/native-quality.jsonl), [field/source inventory](../../runs/native-20261118/investigation.json), [historical investigation](https://github.com/Azure/typespec-azure/blob/72ab22394704fce1a1555c879ff7335da8debf42/packages/typespec-lintdiff/test/fixtures/DescriptiveDescriptionRequired/migration.md), and superseded [Azure/typespec-azure#5674](https://github.com/Azure/typespec-azure/pull/5674). Keep [Azure/azure-rest-api-specs#48090](https://github.com/Azure/azure-rest-api-specs/pull/48090) separate; it concerns name checks and is not refreshed here.
