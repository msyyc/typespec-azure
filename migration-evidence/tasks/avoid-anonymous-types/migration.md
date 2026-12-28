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
|                             19 |                            6-46 | Not assessed |                         18 |                4338 |

## Why diagnostic counts differ

Swagger groups retain `(member, project, schema/parameter JSON path)`; 37 raw
occurrences form 19 file-independent keys. The two members inspect separate
request/response/property predicates, so their identities must not be merged
merely because a schema name matches. TypeSpec validity follows source naming:
five documented response targets and the SDK-only anonymous target are confirmed;
the 40 suppressed anonymous model/union occurrences still need a complete
source/check grouping inventory. Their existence is known, not discarded.

| Comparison                       |      Swagger |     TypeSpec | Explanation                                                                                                                                                                                                  |
| -------------------------------- | -----------: | -----------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Equivalent cases                 | Not assessed | Not assessed | Five response correspondences are documented in the historical selected-response assessment, but its source/closure and 487-project population must not be relabeled as an exact 490-project pairing ledger. |
| Swagger False positives          |            0 |            - | Named TypeSpec dictionaries do not make the actual inline Swagger dictionary predicates false positives.                                                                                                     |
| TypeSpec False Positives         |            - |            0 | No confirmed false positive; zero is a known subtotal, not complete adjudication of the 40 suppressed occurrences.                                                                                           |
| Functional issues                |           14 |            0 | Five request-body and nine dictionary-property keys lack the selected Core predicate. Related ARM checks do not by themselves prove captured same-check coverage; data-plane ownership remains missing.      |
| TypeSpec Improvements            |            - |            1 | Confirmed SDK-only anonymous model under Core's source naming policy; additional suppressed source groups remain uncounted until independently grouped.                                                      |
| Grouped cases (all observations) |           19 | Not assessed | Swagger: five parameter keys plus 14 type keys. TypeSpec has 46 occurrences, not a proven count of 46 distinct groups.                                                                                       |
| Raw diagnostics                  |           37 |           46 | Correct retained batch split is six configured plus 40 suppressed, not the old main report's zero plus 46. The selected Core check is counted once.                                                          |

Matching grouped totals do not imply individual diagnostics pair, and shared keys
do not establish operation-level, path-level, or API-version-level parity.

## One-sided cases

The five request dictionary and nine property dictionary keys are absent from
the selected Core check. Other exact one-sided sets remain unassessed. A source
dictionary warning is not interchangeable with every anonymous-schema predicate.

| Disposition                                                                                               |                                                               Swagger-only |                                                                                                                                                                                TypeSpec-only |
| --------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------: | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------: |
| **Swagger False positives**                                                                               |                                                                          0 |                                                                                                                                                                                            0 |
| **TypeSpec False Positives**                                                                              |                                                                          0 |                                                                                                                                                                                            0 |
| **Functional issues - Swagger**                                                                           |                                                                          0 |                                                                                                                                                                                            0 |
| **Functional issues - TypeSpec**                                                                          |                                                                         14 |                                                                                                                                                                                            0 |
| &nbsp;&nbsp;Named Record request parameters and dictionary properties not rejected by selected Core check | [14](members/AvoidAnonymousParameter/migration.md#function-level-coverage) |                                                                                                                                                                                            0 |
| **TypeSpec Improvements**                                                                                 |                                                                          0 |                                                                                                                                                                                            1 |
| &nbsp;&nbsp;SDK-only anonymous HTTP payload in CustomLocations                                            |                                                                          0 | [1](https://github.com/msyyc/typespec-azure/blob/c344e9e8f1ba740b243b3e3b0f13295682588969/migration-evidence/tasks/avoid-anonymous-types/evidence-details.md#sdk-override-and-compatibility) |
| **Needs investigation**                                                                                   |                                                               Not assessed |                                                                                                                                                                                 Not assessed |
| &nbsp;&nbsp;Latest-batch exact response correspondence and suppressed target/check inventory              |                                                               Not assessed |                                                                                                                                                                                 Not assessed |
| **Outside comparison scope**                                                                              |                                                                          0 |                                                                                                                                                                                            0 |
| **Total (unique observed cases)**                                                                         |                                                           **Not assessed** |                                                                                                                                                                             **Not assessed** |

DeveloperHub's retained `generatePreviewArtifacts` response is
`ArmResponse<Record<string>> | ErrorResponse`; Swagger emits
`{"type":"object","additionalProperties":{"type":"string"}}`. It is an actual
anonymous Swagger dictionary, while the selected Core response policy requires
a concrete response declaration or friendly name. The historical assessment
verifies five such response contexts, including two Network dictionaries repeated
as 20 Swagger occurrences. Preserve that source/schema relation and all 20
reports; do not infer every input repetition is one raw-owner pair.

Request-body dictionaries in DataFactory, DeveloperHub, HDInsight,
MachineLearningServices and OffAzure instead reach `modelProperty` under
`arm-no-record`. At the assessed source it tests a model named `Record`, plus
`extends`/`is` bases and union variants. A direct property, spread model or array
is not interchangeable with every wrapped/nullable dictionary shape.
Existing suppressions establish author intent, not exact captured contributions.
The previously quoted project totals `60,4,10,37,23` are whole-owner observations,
not five attributed parameter detections.

CustomLocations' JavaScript override has an implicit anonymous response with
`statusCode`, `body`, `azureAsyncOperation`, and `retryAfter` lacking HTTP metadata.
The service Swagger instead uses a named resource response. Its Core finding is
valid under source HTTP semantics, but outside selected ARM emission; count it
as added source enforcement, not Swagger recall or a Swagger defect.

## Function-level coverage

| Swagger behavior                                                   | TypeSpec outcome and limit                                                                                                                                                                                                                                                                     |
| ------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Anonymous request-body object or template argument                 | **Covered for supported source expressions.** Core's property/body-template checks and canonical controls cover unnamed models. All five corpus parameter hits are named Record dictionaries, not anonymous `{...}` source models.                                                             |
| Anonymous response object/dictionary                               | **Covered in the historical selected response controls; latest exact correspondence limited.** Concrete generic responses need a declaration/friendly name. Compiler-library location metadata provides trusted-package exceptions; namespace/base-model names alone do not.                   |
| Definition dictionary properties                                   | **Not supplied by the selected Core predicate.** `arm-no-record` is related ARM ownership only; exact observed/suppressed member contributions remain unmeasured. Keep [Azure/typespec-azure#6441](https://github.com/Azure/typespec-azure/issues/6441) and its assessed shape limits visible. |
| Data-plane Record parameters/properties and inline `allOf` objects | **Missing or untested boundary.** ARM's Record rule is not enabled for data-plane services; `bad-record-type` is limited to unknown-valued dictionaries. Core naming tests do not prove every emitted inline `allOf` branch.                                                                   |
| Inline source models/unions/enums/scalars and SDK overrides        | **Additional source policy.** Return-envelope unions, nullable unions, HTTP metadata and template boundaries have distinct exceptions; do not treat the 40 suppressed occurrences as one response member.                                                                                      |

## Notes

- **Count basis:** 19 valid Swagger member/location groups: five parameters, five response contexts and nine dictionary-property contexts. TypeSpec has six confirmed distinct documented source targets, with at most 46 valid groups from 46 occurrences; the remaining grouping/adjudication is bounded but incomplete.
- **TypeSpec impact and files:** 18 suppression-inclusive impacted projects out of 490, from `nativeInclusiveProjects`. [4,338 unique current project-source snapshot `.tsp` inputs](report-recount.json) recovered from the pinned 490-project archive, not the historical 487-project catalog. Include captured client/back-compat inputs; exclude installed libraries and outside-snapshot shared imports. Not a complete compiler-input closure or diagnostic-file subset.
- **Percentage:** Not assessed. No complete latest-batch correspondence ledger; neither total ratios nor project overlap measure recall. ARM-related predicates are not extra measured members.
- **Difference:** With independent bounds, `19 - [6,46] = [-27,+13]`; not the old exact raw difference.
- **Raw difference:** Selected Core occurrence difference `37 - 46 = -9`. Preserve six configured/40 suppressed and all member occurrences. Historic November response-only comparison is separately `32 - 5 = +27` after one SDK-only exclusion, not an alternative total for this batch.
- **Population scope:** 490 successful ARM projects, zero failures; source program versus selected-version baseline `swagger-arm-20261117-6eeeaa99`. Data-plane corpus recall remains unassessed.
- **Revisions and run policy:** Batch source `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, compiler `1.18.1`; specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`, `frozen-reference`, exhaustive suppression capture. Historical response source `af1c08da26fdbd4c9932b56124de0e11e896dccc` and later CI head/closure remain separate.
- **Validation:** Assessed [Core tests](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-core/test/rules/no-unnamed-types.test.ts) and [ARM Record source](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/arm-no-record.ts) were inspected. Parameter work also came from [Azure/typespec-azure#5522](https://github.com/Azure/typespec-azure/pull/5522). The historical 116 Core/7 ARM/19 ruleset tests and injected controls are not new batch executions. Latest recorded public External Integration fails nine of 611 projects at head `a96c4c6393604f834ff5d04bfbf43e651e5bff76`; it is not frozen-corpus validation.
- **Evidence:** [Batch observations](https://github.com/msyyc/typespec-azure/blob/c344e9e8f1ba740b243b3e3b0f13295682588969/migration-evidence/tasks/avoid-anonymous-types/runs/batch-20261215/coverage.json), [historical response assessment](https://github.com/msyyc/typespec-azure/blob/c344e9e8f1ba740b243b3e3b0f13295682588969/migration-evidence/tasks/avoid-anonymous-types/assessment.json), [policy examples](https://github.com/msyyc/typespec-azure/blob/c344e9e8f1ba740b243b3e3b0f13295682588969/migration-evidence/tasks/avoid-anonymous-types/policy-evidence.md), and [compatibility limits](https://github.com/msyyc/typespec-azure/blob/c344e9e8f1ba740b243b3e3b0f13295682588969/migration-evidence/tasks/avoid-anonymous-types/compatibility.md). The [draft companion Azure/azure-rest-api-specs#48088](https://github.com/Azure/azure-rest-api-specs/pull/48088) is a suppression proposal, not verified enablement or green rollout. The [pinned AvoidAdditionalProperties assessment](https://github.com/msyyc/typespec-azure/blob/fda83b21c7563161203e354f6bdeb8b78dc46868/migration-evidence/tasks/avoid-additional-properties/migration.md) has another source/closure and predicate scope; its totals are not imported. Private consumer evidence remains private and was not revalidated here.
