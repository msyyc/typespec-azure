# Migration report: `ParametersSchemaAsTypeObject`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/9e03f00be50eb31a81c14cd9a86315883698bde5/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`ParametersSchemaAsTypeObject`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/packages/rulesets/src/spectral/az-arm.ts#L808-L824).
- **TypeSpec rules:** [`use-model-request-body`](https://github.com/Azure/typespec-azure/blob/6d1dd37b8c3ed16cb3605a280b231693809cf7b6/packages/typespec-azure-resource-manager/src/rules/use-model-request-body.ts).
- **Implementation PR:** [Azure/typespec-azure#6484](https://github.com/Azure/typespec-azure/pull/6484)

This is the separately captured original PR6484 head, not a combined candidate
or a relabeled December 16 run. The original rule came from
[Azure/typespec-azure#5361](https://github.com/Azure/typespec-azure/pull/5361).

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |                                   Percentage | TypeSpec impacted projects | TypeSpec spec files |
| -----------------------------: | ------------------------------: | -------------------------------------------: | -------------------------: | ------------------: |
|                             18 |         41 confirmed; 1 pending | 100% (selected non-object-body check recall) |                         15 |                4342 |

## Why diagnostic counts differ

Swagger groups are `(project, selected API version, exact path, method, body-type
check)`. TypeSpec groups retain actual source operation identity, path and method;
shared source positions are not deduplicated. Independent validity establishes
18 non-object Swagger bodies and 41 plain-model violations on selected API
operations. One additional SDK-only source operation has a confirmed predicate
but pending applicability. Matching then verifies one exact source/selected/wire
body-check relation for each of the 18 baseline groups.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                                                                                                                                                                                                  |
| -------------------------------- | ------: | -------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Equivalent cases                 |      18 |       18 | Each actual emitted non-object body has one captured source event and one selected operation with the same project/version/path/method/body shape. Array source expressions and named array aliases, primitive bodies and the Marketplace string union are verified; AST association alone is not the proof. |
| Swagger False positives          |       0 |        - | All 18 observed groups have a real body parameter and a non-object emitted type under the original selector.                                                                                                                                                                                                 |
| TypeSpec False Positives         |       - |        0 | Zero confirmed false positives among the 41 selected-API findings; the SDK-only case remains applicability-pending, not silently accepted or called false positive.                                                                                                                                          |
| Functional issues                |       0 |        0 | No confirmed missing original non-object-body predicate in the 18 comparable cases. Broader documentation and SDK applicability remain separately limited below.                                                                                                                                             |
| TypeSpec Improvements            |       - |       23 | [14 unknown bodies and 9 top-level indexer models](cases.md#additional-selected-api-enforcement) violate the documented source plain-model policy. Swagger respectively sees no `type` field or `type: "object"`. These valid additions do not inflate baseline recall.                                      |
| Grouped cases (all observations) |      18 |       42 | Swagger 18 shared + 0 one-sided. TypeSpec 18 shared + 23 additional selected-API groups + 1 SDK-only group. The last is not a confirmed valid API finding.                                                                                                                                                   |
| Raw diagnostics                  |      18 |       41 | Comparable selected-API slice: zero configured plus 41 captured suppressed warnings. Preserve the original unfiltered capture of zero configured plus 42 suppressed; one SDK-only occurrence is excluded only from this comparison row.                                                                      |

Matching grouped totals do not imply individual diagnostics pair, and shared keys
do not establish operation-level, path-level, or API-version-level parity beyond
the 18 proven body-check relations.

## One-sided cases

There are **0 Swagger-only** and **24 TypeSpec-only** observed source groups.
Bold parents are primary dispositions; child rows are breakdowns, not extra
groups. Suppression explains configured visibility, not absence of the check.

| Disposition                                                                                           | Swagger-only |                      TypeSpec-only |
| ----------------------------------------------------------------------------------------------------- | -----------: | ---------------------------------: |
| **Swagger False positives**                                                                           |            0 |                                  0 |
| **TypeSpec False Positives**                                                                          |            0 |                                  0 |
| **Functional issues - Swagger**                                                                       |            0 |                                  0 |
| **Functional issues - TypeSpec**                                                                      |            0 |                                  0 |
| **TypeSpec Improvements**                                                                             |            0 |                                 23 |
| &nbsp;&nbsp;Unknown source bodies emit schemas without a type field                                   |            0 |      [14](cases.md#unknown-bodies) |
| &nbsp;&nbsp;Top-level Record and other indexer models emit object schemas                             |            0 | [9](cases.md#indexer-model-bodies) |
| **Needs investigation**                                                                               |            0 |                                  0 |
| **Outside comparison scope**                                                                          |            0 |                                  1 |
| &nbsp;&nbsp;SDK-only override has no selected or emitted API operation; applicability remains pending |            0 |    [1](cases.md#sdk-only-override) |
| **Total (unique observed cases)**                                                                     |        **0** |                             **24** |

OffAzure's `deleteImportedMachines` supplies `unknown` to
`ArmResourceActionSync`. Its emitted body schema is `{}`. The Swagger selector
requires an existing non-object `schema.type` property, so it does not fire;
TypeSpec rejects the intrinsic unknown body. The same mechanism accounts for
11 OffAzure operations, two Network operations and one deployment operation.

DeveloperHub's `VersionedTemplates.generate` uses `Record<string>`, which emits
an object dictionary. Swagger's type check passes; TypeSpec rejects the root
indexer. The nine selected-API indexer additions include four other named
DataFactory models. A model name alone does not make a body plain: the actual
body's indexer is the relevant predicate.

ResourceConnector's `AppliancesUpdateCustomized` is explicitly an override for
JavaScript/Python. Its inferred source POST path is
`/{subscriptionId}/{resourceGroupName}/{provider}/{resourceName}`, not an emitted
API path. Its Record body triggers the source predicate, but this does not prove
the ARM API body violates the requirement. ARM/SDK owners must decide whether
the rule should assess that SDK-only representation. This is one outside-scope
observation with pending validity, not an additional baseline match.

## Function-level coverage

| Swagger behavior                                                               | TypeSpec outcome and limit                                                                                                                                                                                                                                                                                                                                                                                                            |
| ------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Existing non-object body schema type                                           | **Covered in 18 actual selected-version checks.** Primitive, array and string-union bodies fail the source plain-model predicate; every captured original check has an exact same-body correspondence in the ledger.                                                                                                                                                                                                                  |
| Object dictionaries and unknown bodies                                         | **Stronger source policy.** The rule requires a model without an indexer, not merely emitted `type: "object"`. It also rejects unknown, bytes, File, primitives and unions. Only 23 selected-API additions are credited here; no guessed post-fix gains.                                                                                                                                                                              |
| Named, inline and property-referenced plain model bodies                       | **Allowed in canonical tests.** A model can contain array/Record-valued properties; only a root indexer is rejected. `getUnderlyingType` follows model-property wrappers. This is not a model-naming or literal `$ref` requirement.                                                                                                                                                                                                   |
| Bodyless, void and multipart operations                                        | **Exempt.** Actual source and focused controls cover these boundaries. File/binary bodies do not share multipart's exemption. No blanket special-case allowance is inferred.                                                                                                                                                                                                                                                          |
| Project templates and inherited concrete endpoints                             | **Repair present in the captured head.** Declaration/instance and generic-interface guards avoid reporting the generic declaration; concrete aliases/inherited endpoints remain checked. Independent endpoints sharing an authored body target still retain distinct warnings. [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438) remains the existing tracking link, not a claim of merge or approval. |
| Reference-model documentation, external emission overrides and SDK-only shapes | **Limited/unassessed beyond the selected check.** The original registration does not independently test a literal schema reference; TypeSpec accepts inline plain models. No general emitted-schema equivalence or approved SDK exclusion is claimed.                                                                                                                                                                                 |

## Notes

- **Count basis:** 18 independently valid wire body-type groups; 41 independently valid selected-API source groups and one SDK-only applicability-pending source group. All 42 source warnings have captured event/operation provenance; the pending case is not counted as automatically valid. [Analysis ledger](runs/refresh-20261228-pr6484/analysis.json).
- **TypeSpec impact and files:** 15 projects have observed suppression-inclusive diagnostics, including the SDK-only project; 14 remain in the selected-API comparison, versus 9 Swagger-affected projects. The measured file count is **4,342 actual spec-owned `.tsp` compiler inputs**, including shared imports, excluding installed libraries/escaping inputs. The project-snapshot catalog is separately **4,338** files. Their intersection is 4,285, with 57 actual-input-only and 53 snapshot-only files; the net four is not four extra shared files. [Actual input inventory](runs/refresh-20261228-pr6484/input-files.json).
- **Percentage:** Proposed selected-version **non-object-body check recall** is `18 / (18 + 0) = 100%`, based on independent validity and exact operation/body matching. The 23 additional source findings and SDK-only pending case do not enter this fraction. It is not whole-library, naming/reference-policy or migration acceptance.
- **Difference:** Valid grouped difference is `18 - [41,42] = [-24,-23]`, under the explicitly different source/selected group domains. It is not a count of missing Swagger checks.
- **Raw difference:** Comparable selected-API `18 - 41 = -23`; zero Swagger-higher excess, TypeSpec-higher excess 23, 483 equal projects. Unfiltered source capture `18 - 42 = -24`, TypeSpec-higher excess 24, 482 equal projects. The packet's configured-only equality/excess fields use zero configured diagnostics and must not replace this suppression-inclusive recount.
- **Population scope:** All 490 frozen ARM projects succeeded, with zero metadata/version/HTTP errors. Swagger is the retained selected-version baseline; TypeSpec is an unprojected source program with actual selected-version HTTP metadata. One SDK-only source operation is outside API comparison. No Swagger generation.
- **Revisions and run policy:** Candidate `6d1dd37b8c3ed16cb3605a280b231693809cf7b6`, core `b2a2faf41ffed43c2cb790c14691709c2b090c2a`, compiler `1.19.0`, ARM `0.75.1`; specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`, baseline identity `7eebd1aed4f40d8305c29be3ecbf6b4ee4585db2f4b3b1b4fe5c800fac7583d8`, frozen-reference/source/target-only with suppression capture. Runtime 1,882.11 seconds within 3,600 seconds. Normal default activation is **not assessed** by this capture.
- **Validation:** 14 focused owning tests and six canonical/instrumented positive/compliant/suppressed compilations passed. Controls preserve diagnostic multisets and source/HTTP/AST invariants; all 15 installed package payloads were checked. The shared baseline's 99,960 indexed files passed before/after-first-pair integrity checks. Report recount and presentation validation are separate. **Public download/replay and PR-wide CI remain pending/not assessed**; no green rollout or migration acceptance claim. [Local validation receipt](runs/refresh-20261228-pr6484/validation.json).
- **Evidence:** [Sealed manifest](runs/refresh-20261228-pr6484/manifest.json), [coverage](runs/refresh-20261228-pr6484/coverage.json), [controls](runs/refresh-20261228-pr6484/controls.json), [source-backed cases and decisions](cases.md), and [assessed tests](https://github.com/Azure/typespec-azure/blob/6d1dd37b8c3ed16cb3605a280b231693809cf7b6/packages/typespec-azure-resource-manager/test/rules/use-model-request-body.test.ts). The [historical report](https://github.com/msyyc/typespec-azure/blob/fe78e759d908d5a472b903cf5c6063f1b181bf03/migration-evidence/tasks/use-model-request-body/migration.md) has 43 suppressed warnings; only Automation's aggregate changes from two to one. The source guard/tests support the repair, but the old compiler/library/worker closure differs and no admissible old individual trace proves the full causal delta. Full compressed observations and source archive belong to the coordinator's pending durable asset publication, not invented download links.
