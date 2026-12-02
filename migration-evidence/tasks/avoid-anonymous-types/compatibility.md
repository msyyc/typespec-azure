# Public response-naming compatibility proposal

## Latest completed CI

[External Integration / Azure REST API Specs](https://github.com/Azure/typespec-azure/actions/runs/46836111391/job/143304849905) completed with **failure** at linter head [`a96c4c6393604f834ff5d04bfbf43e651e5bff76`](https://github.com/Azure/typespec-azure/commit/a96c4c6393604f834ff5d04bfbf43e651e5bff76), after the documentation/suppression-test fixes and main-merge conflict resolution. The pinned compiler is `d27e499be722442be9a5b5332b11cb99324b924c`.

The public consumer run reports **602 passing / 9 failing / 611 projects**. Its 24 selected naming occurrences comprise 14 dictionary instances, 9 project-pageable instances, and 1 anonymous payload. They map to **23 suppression targets across 17 files**. [Every occurrence and target](compatibility.json) and the [complete sanitized diagnostic excerpt](ci-excerpt.txt) retain the evidence. These are fresh final-head CI observations, not the frozen Swagger comparison.

The [suite configuration](https://github.com/Azure/typespec-azure/blob/a96c4c6393604f834ff5d04bfbf43e651e5bff76/.typespec-integration/config.yaml) selects public `typespec-next`, discovers `specification/**/tspconfig.yaml`, excludes Foundry, and tries `client.tsp --no-emit` before `main.tsp`. The [runner](https://github.com/microsoft/typespec/blob/d27e499be722442be9a5b5332b11cb99324b924c/packages/tsp-integration/src/validate.ts) stops each project at its first failing entrypoint. Its [compile command](https://github.com/microsoft/typespec/blob/d27e499be722442be9a5b5332b11cb99324b924c/packages/tsp-integration/src/package-manager.ts) supplies `--warn-as-error`; naming warnings therefore fail this gate. No later entrypoint success is inferred.

## Consumer source reconciliation

The checkout log identifies the public repository and `typespec-next`, not its exact checkout SHA. The proposal base is separately pinned to freshly fetched [`c5d190523c9f90a98f195427e3f96c4cce5ac063`](https://github.com/Azure/azure-rest-api-specs/commit/c5d190523c9f90a98f195427e3f96c4cce5ac063); it is not claimed to be the unlogged CI checkout.

Every included diagnostic's reported file, line, message, operation and payload reconciles to that base. Target-file blobs match the retained causal evidence. Supporting declaration excerpts were re-located and verified: HDInsight's file has unrelated documentation-rule annotations, but its dictionary alias is unchanged. Source/declaration inspection confirms each annotation boundary; this does not establish whole-checkout equivalence or local compilation.

## Why these findings are PR-caused

Compared with merged canonical main [`81775f5db2ec4d8ef5bc87eaf3b0dca5d310a46b`](https://github.com/Azure/typespec-azure/commit/81775f5db2ec4d8ef5bc87eaf3b0dca5d310a46b), PR #5551 adds actual HTTP-response traversal, concrete generic-response naming and authored-target recovery in [the existing rule](https://github.com/Azure/typespec-azure/blob/a96c4c6393604f834ff5d04bfbf43e651e5bff76/packages/typespec-azure-core/src/rules/no-unnamed-types.ts). Its production source remains byte-identical to frozen assessed `af1c08da26`; recent review fixes affect only documentation, tests and a test-only merge conflict. Existing request/property checks and naming-rule activation are unchanged.

| Response family                                            | Confirmed source mechanism                                                                                                                                                                                                                                  |
| ---------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Purview, Network, HDInsight, Developer Hub, API Management | Direct or aliased `Record<T>` response payloads lack concrete model names, including behind standard envelopes. HDInsight's `ClusterConfiguration` aliases `Record<string>`.                                                                                |
| Cosmos DB Tables                                           | `TableEntityProperties` aliases `Record<unknown>`. Named HTTP envelopes do not name that dictionary payload; the actual `TablesJsonOperation` declaration also receives an instantiated-template diagnostic.                                                |
| OpenAI Inference and Assistants                            | Project-owned `OpenAIPageableListOf<T>` has payload properties without a friendly name. Namespace spelling does not confer the Core/ARM declaration exception.                                                                                              |
| CustomLocations                                            | The JavaScript override's anonymous return alternative has undecorated `statusCode`, `body`, `azureAsyncOperation` and `retryAfter` properties, so it is an implicit payload. Its named/scalar property types were not covered by the unchanged old checks. |

The response-specific generic message identifies the added path. CustomLocations uses the shared anonymous message, so its causality is established from source shape, not rule ID alone. These findings follow the user-selected dictionary naming policy; they are compatibility annotations, not exemptions in the linter or proposed API restructuring.

## Accounting and annotation scope

| Project                                                                                      | Diagnostic occurrences | Suppressions |
| -------------------------------------------------------------------------------------------- | ---------------------: | -----------: |
| `specification/purview/data-plane/datamap`                                                   |                      6 |            5 |
| `specification/network/resource-manager/Microsoft.Network/Network`                           |                      2 |            2 |
| `specification/hdinsight/resource-manager/Microsoft.HDInsight/HDInsight`                     |                      1 |            1 |
| `specification/extendedlocation/resource-manager/Microsoft.ExtendedLocation/CustomLocations` |                      1 |            1 |
| `specification/developerhub/resource-manager/Microsoft.DevHub/DeveloperHub`                  |                      1 |            1 |
| `specification/cosmos-db/data-plane/Tables`                                                  |                      3 |            3 |
| `specification/cognitiveservices/data-plane/OpenAIInference`                                 |                      2 |            2 |
| `specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement`         |                      1 |            1 |
| `specification/ai/data-plane/OpenAIAssistants`                                               |                      7 |            7 |
| **Total**                                                                                    |                 **24** |       **23** |

All included occurrences are confirmed PR-caused compatibility findings. The receipt separately retains 0 excluded unrelated occurrences; no stale/unresolved targets or confirmed native false positives were found. Equal historical/current counts are not used as proof: diagnostic identities, current source blobs and authored targets were reconciled.

Purview's two dictionary-instantiation messages at `AtlasOperation` share one declaration annotation. In total, **2 template-declaration annotations** apply to instances of those declarations, not only the observed instantiations; that wider scope is explicit. The other 21 annotations attach to individual operations. CustomLocations uses its enclosing operation because the [compiler suppression lookup](https://github.com/microsoft/typespec/blob/d27e499be722442be9a5b5332b11cb99324b924c/packages/compiler/src/core/suppression-tracking.ts) walks node parents.

Each added directive names only `@azure-tools/typespec-azure-core/no-unnamed-types` and preserves the existing response contract for backward compatibility. Existing annotations, API declarations, dependencies, generated Swagger and CI settings remain unchanged.

## Refreshed proposal and readiness

The same Azure-hosted draft [#48088](https://github.com/Azure/azure-rest-api-specs/pull/48088) and source branch `users/msyyc/suppress-pr5551-no-unnamed-types` were retained. The PR was reopened after automatic age-policy closure, then its proposal was rebuilt from current `typespec-next` `c5d190523c9f90a98f195427e3f96c4cce5ac063` to [`1cc6892462c218a0281905361f9f82a74b98dc6d`](https://github.com/Azure/azure-rest-api-specs/commit/1cc6892462c218a0281905361f9f82a74b98dc6d). Previous head `7b13805fedd2ac205bad530be3c4f7a7af80224b`, its patch and [historical report](https://github.com/msyyc/typespec-azure/blob/e542c50fb2b9a498588f56ec1dbf5a09e557f399/migration-evidence/tasks/avoid-anonymous-types/compatibility.md) were retained. Publication used that fixed captured SHA as the source-ref lease; no old proposal patch or commit was applied.

The complete base-to-head diff adds **23 rule-specific suppression lines in 17 TypeSpec files, with zero deletions or other changes**. Removing those new lines reproduces the base files exactly.

**No local consumer compilation, build, tests, lint, formatting, integration, emission or dependency setup was run.** No suppression CI was requested, rerun, awaited or repaired, and neither PR was merged. This is a source-inspected, CI-derived draft proposal, not proof of green consumer CI. The failed external gate still requires landing approved suppressions and a later green run before linter merge.

Private acquisition was not rerun by this public-only refresh; the prior private disposition remains scoped to its assessed inputs. The frozen 487-project paired comparison stays separate at **32 Swagger / 5 included TypeSpec diagnostics**.
