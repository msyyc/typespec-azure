# Migration report: `OperationsAPIImplementation`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/9e03f00be50eb31a81c14cd9a86315883698bde5/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`OperationsAPIImplementation`](https://github.com/Azure/azure-openapi-validator/blob/e1b8b207a196cf2fc288593efec22e6e38ab98d5/docs/operations-api-implementation.md).
- **TypeSpec rules:** [`missing-operations-endpoint`](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/operations-interface-missing.ts).
- **Implementation PR:**

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |   Percentage | TypeSpec impacted projects | TypeSpec spec files |
| -----------------------------: | ------------------------------: | -----------: | -------------------------: | ------------------: |
|                            244 |                             250 | Not assessed |                        250 |                4338 |

## Why diagnostic counts differ

The group is `(project, ARM provider service)`. Swagger validity requires an
absent operations endpoint; TypeSpec validity under its documented source policy
requires absence of an interface marked as `Azure.ResourceManager.Operations`.
These independent requirements agree for absent endpoints but differ for custom
implementations. The affected-project intersection alone does not prove their
exact endpoint/version correspondence.

| Comparison                       |      Swagger |     TypeSpec | Explanation                                                                                                                                                          |
| -------------------------------- | -----------: | -----------: | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 | Not assessed | Not assessed | 244 affected projects overlap, but the saved run lacks the TypeSpec namespace/endpoint witnesses needed to turn every shared project into a same-check pair.         |
| Swagger False positives          |            2 |            - | SQL and Network implement the endpoint; 159 sibling-file reports become two invalid project groups.                                                                  |
| TypeSpec False Positives         |            - |            0 | Six custom interfaces fail the documented template-use predicate. Whether that stronger source policy replaces the wire requirement is a separate approval question. |
| Functional issues                |            0 |            0 | No confirmed missing-predicate case; a missing standard-template marker is not a missing HTTP endpoint.                                                              |
| TypeSpec Improvements            |            - |            6 | Six valid additional source-policy groups, not improved Swagger baseline recall.                                                                                     |
| Grouped cases (all observations) |          246 |          250 | Swagger: 244 endpoint-absence groups plus two false positives. TypeSpec: 244 shared project groups plus six custom-interface groups.                                 |
| Raw diagnostics                  |          404 |          250 | TypeSpec is zero configured plus 250 captured suppressed; no configured warning is implied.                                                                          |

Matching grouped totals do not imply individual diagnostics pair, and shared keys
do not establish operation-level, path-level, or API-version-level parity.

## One-sided cases

Observed project groups have two Swagger-only and six TypeSpec-only dispositions.
They are independent from the unproven exact correspondence of shared projects.

| Disposition                                                                    |                                                                                                                                                                                              Swagger-only |                                                                                                                                                                                             TypeSpec-only |
| ------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------: | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------: |
| **Swagger False positives**                                                    |                                                                                                                                                                                                         2 |                                                                                                                                                                                                         0 |
| &nbsp;&nbsp;Endpoint appears in one service file but not sibling Swagger files | [2](https://github.com/msyyc/typespec-azure/blob/d9f94d5d3f952a4da4397a472d628a1f15dc54fe/migration-evidence/tasks/operations-api-implementation/evidence-details.md#detailed-causal-notes-and-witnesses) |                                                                                                                                                                                                         0 |
| **TypeSpec False Positives**                                                   |                                                                                                                                                                                                         0 |                                                                                                                                                                                                         0 |
| **Functional issues - Swagger**                                                |                                                                                                                                                                                                         0 |                                                                                                                                                                                                         0 |
| **Functional issues - TypeSpec**                                               |                                                                                                                                                                                                         0 |                                                                                                                                                                                                         0 |
| **TypeSpec Improvements**                                                      |                                                                                                                                                                                                         0 |                                                                                                                                                                                                         6 |
| &nbsp;&nbsp;Custom Operations interface without the standard template marker   |                                                                                                                                                                                                         0 | [6](https://github.com/msyyc/typespec-azure/blob/d9f94d5d3f952a4da4397a472d628a1f15dc54fe/migration-evidence/tasks/operations-api-implementation/evidence-details.md#detailed-causal-notes-and-witnesses) |
| **Needs investigation**                                                        |                                                                                                                                                                                                         0 |                                                                                                                                                                                                         0 |
| **Outside comparison scope**                                                   |                                                                                                                                                                                                         0 |                                                                                                                                                                                                         0 |
| **Total (unique observed cases)**                                              |                                                                                                                                                                                                     **2** |                                                                                                                                                                                                     **6** |

SQL defines `interface Operations extends Azure.ResourceManager.Operations {}`.
Its 141 sibling Swagger files nevertheless report missing `/operations`; Network
does the same in 18 files. These are two false-positive groups and 159 raw false
positives, not 159 distinct missing endpoints.

DeveloperHub, DevTestLabs, Quota, Reservations, ResourceHealth and
ServiceFabricManagedClusters instead author custom `interface Operations`
definitions. Their emitted provider operations route satisfies the Swagger
linter. `isArmOperationsListInterface` rejects the unmarked interfaces; all six
warnings were captured before authored suppression. This maps to Improvements
only under the TypeSpec template-use policy. An API/ARM owner still must decide
whether that stronger requirement is intended for these legacy services.

BatchPricingsAPI is a separate count-only example: two emitted files report one
missing endpoint, and TypeSpec reports one namespace. Its `2 / 1` raw count does
not change the valid project-group count.

## Function-level coverage

| Swagger behavior                                            | TypeSpec outcome and limit                                                                                                                                                                                                                         |
| ----------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| ARM provider must implement its operations API              | **Related but not identical.** The rule visits service namespaces with provider metadata, then searches their interfaces for `isArmOperationsListInterface`; it does not inspect a custom route's actual shape.                                    |
| Multi-file services                                         | **Avoids the demonstrated Swagger false positives.** Namespace-level inspection does not require `/operations` in every emitted file.                                                                                                              |
| Standard Operations interface and missing-interface control | **Covered by canonical controls.** The assessed tests include a standard interface that passes and absence of the standard interface that warns. Custom-interface behavior follows the source predicate, not a universal wire-compatibility claim. |

## Notes

- **Count basis:** `244 / 250` valid groups under separately named policies.
- **Difference:** `244 - 250 = -6` is a source-policy bookkeeping difference, not six Swagger defects.
- **Raw difference:** `404 - 250 = +154 = 159 + 1 - 6`. The independently summed suppression-inclusive project rows give 481 equal projects, Swagger-higher excess 160 and TypeSpec-higher excess 6. The original JSON's configured-only excess/equality fields use another scope and must not replace this recount.
- **Percentage:** Not assessed. Neither 244/246 observed project overlap nor 244/244 after false-positive exclusion proves endpoint-level recall.
- **TypeSpec impact and files:** 250 pre-suppression impacted projects out of 490; [4,338 unique project-source snapshot `.tsp` files](report-recount.json), including captured client/back-compat inputs, excluding installed libraries and external shared imports. All assessed snapshots counted; not a complete compiler-input closure or diagnostic-file subset.
- **Population scope:** 490 successful ARM programs; specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`, selected-version Swagger versus unprojected source.
- **Revisions and run policy:** Candidate `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, Azure `0.74.0`, compiler `1.18.1`; baseline `swagger-arm-20261117-6eeeaa99`, `frozen-reference`, target-only, exhaustive suppression capture. Default-configured counts are not a suppression-inclusive assessment.
- **Validation:** Source/tests inspected and saved project counts independently summed. No tests, corpus, production changes or policy approval added.
- **Evidence:** [Historical capture](https://github.com/msyyc/typespec-azure/blob/d9f94d5d3f952a4da4397a472d628a1f15dc54fe/migration-evidence/tasks/operations-api-implementation/runs/batch-20261215/coverage.json), [detailed witnesses](https://github.com/msyyc/typespec-azure/blob/d9f94d5d3f952a4da4397a472d628a1f15dc54fe/migration-evidence/tasks/operations-api-implementation/evidence-details.md), and [assessed tests](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/test/rules/operations-interface-missing.test.ts).
