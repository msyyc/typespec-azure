# Public response-naming compatibility proposal

## Latest completed CI

[External Integration / Azure REST API Specs](https://github.com/Azure/typespec-azure/actions/runs/46368305362/job/141679035189) completed with **failure** on November 30, 2026, at linter head [`cb32eb3608481a478aba2c29ddb50f01b09c2472`](https://github.com/Azure/typespec-azure/commit/cb32eb3608481a478aba2c29ddb50f01b09c2472). Its compiler submodule is `0cd81c809eafeba001f15cb34a0d1dcf8f15bb37`. Repository [CI](https://github.com/Azure/typespec-azure/actions/runs/46368305456) and [Integration](https://github.com/Azure/typespec-azure/actions/runs/46368305389) passed at the same head.

The public consumer validation reported **601 passing / 9 failing / 610 projects**, with **24 diagnostic occurrences**, all from `@azure-tools/typespec-azure-core/no-unnamed-types`. Fourteen concern `Record<T>`, nine concern `OpenAIPageableListOf<T>`, and one concerns the CustomLocations anonymous response. See [every diagnostic and its authored target](compatibility.json) and the [sanitized CI excerpt](ci-excerpt.txt). All 24 occurrences have distinct file/location/rule/message identities; two Purview messages share one template declaration, leaving **23 suppression targets across 17 files**.

The complete captured UTF-8 CLI log is retained locally, not republished. Its SHA-256 is recorded in the machine-readable receipt. The excerpt removes ANSI colors, runner paths, setup/environment output, and CLI step/timestamp prefixes without removing any failed-project TypeSpec diagnostic.

The [suite configuration](https://github.com/Azure/typespec-azure/blob/cb32eb3608481a478aba2c29ddb50f01b09c2472/.typespec-integration/config.yaml) selects public `Azure/azure-rest-api-specs:typespec-next`, discovers `specification/**/tspconfig.yaml`, excludes Foundry, and tries `client.tsp --no-emit` before `main.tsp`. The [runner](https://github.com/microsoft/typespec/blob/0cd81c809eafeba001f15cb34a0d1dcf8f15bb37/packages/tsp-integration/src/validate.ts) stops a project at the first failing entrypoint. Its [compile command](https://github.com/microsoft/typespec/blob/0cd81c809eafeba001f15cb34a0d1dcf8f15bb37/packages/tsp-integration/src/package-manager.ts) supplies `--warn-as-error`, promoting the naming warning to an error. Successful later entrypoints in those failed projects are not inferred.

## Consumer source reconciliation

The full checkout step records the consumer repository and `typespec-next` branch, **not its checkout SHA**. The exact CI-tested consumer commit is therefore not independently established. The proposal base is pinned separately to freshly fetched [`64e690ae1b1d48a9f0084290f3fda4bb6f579682`](https://github.com/Azure/azure-rest-api-specs/commit/64e690ae1b1d48a9f0084290f3fda4bb6f579682); it is not relabeled as the logged CI checkout.

All 24 reported locations reconcile to current declarations and their response payloads at that base. The receipt retains each file's base Git blob, source excerpt, diagnostic message, declaration name, and proposed annotation location. CustomLocations' entire diagnosed expression matches the CI excerpt. Generic template targets are reconciled to their actual operation declarations, not to a namespace or an imagined separate instance declaration.

This is targeted source reconciliation, not proof of identical whole checkouts, a local replay, or exhaustive downstream diagnostics. The runner's first-failure behavior also limits claims about unexecuted entrypoints.

## Why these findings are PR-caused

Compare the current linter head with its merged canonical-main parent [`66a6bb59c32d807c7da39cef75dfb3ee6e6f7f62`](https://github.com/Azure/typespec-azure/commit/66a6bb59c32d807c7da39cef75dfb3ee6e6f7f62). PR #5551 adds actual HTTP-response traversal, concrete generic response naming, and authored-target recovery in [the existing rule](https://github.com/Azure/typespec-azure/blob/cb32eb3608481a478aba2c29ddb50f01b09c2472/packages/typespec-azure-core/src/rules/no-unnamed-types.ts). Existing request/property checks and rule activation are unchanged. The new generic-response message occurs only on the added response path; the shared anonymous-model message is attributed by its source semantics, not merely by its diagnostic code.

| Response family                                            | Confirmed source path and policy                                                                                                                                                                                                                                                                                                                                                                                              |
| ---------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Purview, Network, HDInsight, Developer Hub, API Management | Direct or aliased `Record<T>` responses, sometimes behind `OkResponse`/`ArmResponse` or a named asynchronous envelope. The actual dictionary payload lacks a concrete model declaration or resolved friendly name. HDInsight's `ClusterConfiguration` is an alias of `Record<string>`.                                                                                                                                        |
| Cosmos DB Tables                                           | `TableEntityProperties` aliases `Record<unknown>`. Both `queryEntityWithPartitionAndRowKey` and `InsertEntityEchoResponse` expose it with `@body`; `insertEntity` returns the latter. A named envelope does not name its dictionary payload. The instantiated `TablesJsonOperation` also has an authored template-node diagnostic.                                                                                            |
| OpenAI Inference and OpenAI Assistants                     | Their own `OpenAIPageableListOf<T>` declarations have payload properties and no friendly name. They are project generics, not declarations owned by the trusted Azure Core/ARM packages; an Azure-looking namespace does not grant that exception.                                                                                                                                                                            |
| CustomLocations                                            | The JavaScript `resourceSyncRulesUpdate` override contains an anonymous return alternative whose `statusCode`, `body`, `azureAsyncOperation`, and `retryAfter` properties have no HTTP decorators. HTTP semantics therefore treat it as an implicit payload; the added response traversal diagnoses it. Its property types are named/scalar and the unchanged operation check did not inspect that model in the return union. |

The retained `Record<T>` warnings match the chosen naming policy: an SDK dictionary is representable but is not a separately named response model. For Network, the original Swagger validator also reports the inline outer dictionary despite its named `PeerRoute` item reference. No dictionary exemption or API/model restructuring is proposed.

## Accounting and proposed declaration scope

| Project           | Diagnostic occurrences | Suppressions |
| ----------------- | ---------------------: | -----------: |
| Purview Data Map  |                      6 |            5 |
| Network           |                      2 |            2 |
| HDInsight         |                      1 |            1 |
| CustomLocations   |                      1 |            1 |
| Developer Hub     |                      1 |            1 |
| Cosmos DB Tables  |                      3 |            3 |
| OpenAI Inference  |                      2 |            2 |
| API Management    |                      1 |            1 |
| OpenAI Assistants |                      7 |            7 |
| **Total**         |                 **24** |       **23** |

All 24 are classified as confirmed PR-caused compatibility diagnostics. The failed-project output contains zero unrelated/pre-existing TypeSpec diagnostic occurrences, zero confirmed native false positives, and zero stale or unresolved targets. The missing whole-checkout SHA remains a separate, explicit provenance limitation.

Diagnostic identity includes source file, reported location, rule, and message. Edit identity is the supported authored declaration plus rule. Purview `AtlasOperation` has two different dictionary-instantiation messages at `routes.tsp:28`; neither is discarded, but one rule-specific annotation covers that declaration. Cosmos `TablesJsonOperation` is likewise an actual template declaration target. These **two template-level annotations apply to instances of those declarations**, not only to the particular observed instantiations. Their scope is broader than a single concrete operation and is disclosed explicitly; neither disables the rule on a namespace, interface, or project.

The other 21 annotations attach to the individual diagnosed operations, including client aliases and the CustomLocations enclosing operation. The [compiler suppression traversal](https://github.com/microsoft/typespec/blob/0cd81c809eafeba001f15cb34a0d1dcf8f15bb37/packages/compiler/src/core/suppression-tracking.ts) walks from a diagnosed node through its parents. The enclosing operation is the supported narrow declaration for CustomLocations' anonymous expression.

Each annotation identifies only `@azure-tools/typespec-azure-core/no-unnamed-types` and explains preservation of the existing response contract for backward compatibility. All existing annotations, model/operation declarations, API/SDK contracts, dependencies, common types, generated Swagger, and CI settings are preserved.

## Refreshed proposal and readiness

The existing Azure-hosted draft [Azure/azure-rest-api-specs#48088](https://github.com/Azure/azure-rest-api-specs/pull/48088) was explicitly refreshed, retaining its PR number and source branch `users/msyyc/suppress-pr5551-no-unnamed-types`.

The branch was recreated from base `64e690ae1b1d48a9f0084290f3fda4bb6f579682`, not incrementally patched from the previous proposal. Its rebuilt head is [`7b13805fedd2ac205bad530be3c4f7a7af80224b`](https://github.com/Azure/azure-rest-api-specs/commit/7b13805fedd2ac205bad530be3c4f7a7af80224b). The previous head `fbe0be8f26e7848a86b0938cb2cb6ab9f71c24e5`, patch, and historical report were retained; publication used that captured SHA as a fixed expected-SHA lease on the suppression source ref only. No old proposal commit or patch was carried over; the still-justified CustomLocations annotation was regenerated from current evidence.

The complete base-to-head diff contains **23 added suppression lines in 17 TypeSpec files, zero deletions, and no other changes**. Removing those new lines reproduces each base file's original text. Every addition maps to a confirmed authored target in the receipt.

**No local consumer compilation, build, tests, lint, formatting, integration, emission, or dependency installation was run.** This is an inspection-only, CI-derived proposal, not compilation proof. No suppression-CI run was requested, awaited, rerun, or repaired, and neither PR was merged.

The linter's external CI remains failed. Publishing this proposal does not prove green consumer CI or resolve rollout readiness. The frozen 487-project paired Swagger comparison remains separate at **32 Swagger / 5 included TypeSpec diagnostics**; this mixed 610-project latest-head CI is not a replacement native coverage run. Private diagnostic acquisition and private companion changes were not requested by this public refresh.
