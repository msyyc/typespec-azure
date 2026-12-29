# Complete query source/wire attribution

## Assessment and scope

All395 configured source warnings now have concrete endpoint/query identities.
The25-project authorized metadata recovery reproduced each original diagnostic
multiset:97 findings plus298 retained metadata findings =395. No shared AST
position was used to delete an occurrence. Source remains
`c06bde4f3d7dbd6e3a4f913283c257b9f728cab3`, core
`0c32d530fe090044ad1361ab6bc032e042c2b27a`, compiler/HTTP1.19.0,
ARM0.75.1 and Nodev26.5.0. Specs remain
`6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`.

[The complete relation](complete-query-correspondence.json) matches every one of
379 retained selected-wire point/query cases. All81 formerly pending wire cases
are now matched. The16 TypeSpec-only source cases are completely attributed:
six removed-version cases and ten C#-scoped endpoint/query cases. Neither finding
count equality nor a global emitter bijection established these edges.

Staging-2 completed with all490 projects/652 inputs successful. All654 data
payload hashes match the complete manifest, and all379 errors have independent
valid query declarations and exact TypeSpec matches. Full-member staging recall
is379/379=100%, not the former42-project subset. The coordinator's public publication and fresh-recovery gate passed; the
recovered packet reproduces every exact local query/declaration/target record. A genuine successful zero denominator
would be Not applicable; interrupted/missing execution would be Unavailable.

## Differing-project inventory

The [source-only cases](complete-query-correspondence.json) retain the exact
operation/path/verb/query, source-property chain, selected version, actual
compiled version states and original diagnostic multiset association.

| Project                       | Selected-wire grouped cases | TypeSpec source groups | Source-only cause                                         |
| ----------------------------- | --------------------------: | ---------------------: | --------------------------------------------------------- |
| ContainerApps                 |                           0 |                      2 | Two removed query declarations                            |
| Microsoft.Compute/Bulkactions |                           2 |                      3 | Removed LaunchBulkInstancesOperation interface            |
| Edge/configurationmanager     |                           1 |                      3 | Removed WorkflowTemplateVersions interface, PUT and PATCH |
| Microsoft.Monitor/Accounts    |                           1 |                      2 | Removed startInvestigation query                          |
| DeploymentStacks              |                          30 |                     40 | Two C#-scoped endpoints, each with five queries           |

Other query projects have no source/wire group-count difference. All395 source
keys and379 selected-wire keys are distinct endpoint/query identities. The
same-scoped selected-wire difference is379−379=0. The broader395−379=16 is an
explained source/wire scope difference, not a raw-count ratio or policy approval.
The production GET raw difference remains551−218=333, with the original Network
repeat/input attribution unchanged.

## Gap analysis and decision

| Scope                                         | Coverage status                        | Cause and evidence                                                                                                              | Analysis and proposed action                                                                                                                                      |
| --------------------------------------------- | -------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 379 retained selected-wire point/query checks | Confirmed complete same-check relation | Actual source/HTTP target and retained serialized query declarations; only14 prior source-proven GET placeholder labels aligned | Retain379/379 source-wire coverage and retain the completed379/379 staging recall without claiming full-policy equivalence                                        |
| Six additional source cases                   | Outside selected-version comparison    | Actual removed property/interface states remain in unprojected source                                                           | Preserve all six source warnings; no missing current-wire check or approved retirement is inferred                                                                |
| Ten DeploymentStacks source cases             | Outside selected-wire comparison       | Actual concrete C#-scoped interfaces declared in client.tsp, not unexposed generic templates                                    | Preserve all40 source groups, including ten at /{scope}; do not collapse to five source sites or declare a false positive without a separate lint-policy decision |
| Mixed-case api-version                        | Explicit source-policy mismatch        | Executed original-function/TypeSpec-rule controls distinguish the exact-string exception                                        | No mixed-case retained-wire case exists; do not claim full-policy equivalence or approve retiring Swagger's exact-string check                                    |
| Executed staging observation scope            | Completed local observation gate       | Staging1 never executed diagnostics; staging2 passed every input and all654 payload hashes                                      | Public staging and metadata packet publication/fresh recovery passed; policy and migration acceptance remain separate                                             |

## Gap example: removed query properties

- **Classification:** TypeSpec-linter-only source/wire scope case.
- **Status:** population mismatch explained.
- **Project/API version:** ContainerApps / `2026-07-01`.
- **Source:** `SourceControl.tsp`, `ContainerAppsSourceControls.delete`.

**TypeSpec source**

```typespec
@removed(Versions.v2026_01_01)
@removed(Versions.v2026_07_01)
@query("ignoreWorkflowDeletionFailure")
ignoreWorkflowDeletionFailure?: boolean;
```

**Selected wire:** the actual source-control DELETE has neither this query nor
`deleteWorkflow`. The compiled source metadata records both removed versions,
the concrete containerApps/sourcecontrols path and the public HTTP operation.
The Monitor `Issue.create` case similarly retains `startInvestigation` with
actual removed version `2025-10-03-preview`, not a guessed stable date.

| Engine          | Observed result                                                                                      |
| --------------- | ---------------------------------------------------------------------------------------------------- |
| Swagger linter  | 0 at the three removed query contexts; current-wire declarations independently confirm their absence |
| TypeSpec linter | Two captured concrete SourceControl DELETE query warnings; one analogous Monitor PUT source warning  |

**Explanation:** source programs are unprojected while retained Swagger selects
the stated version. No invented emitted-schema fragment is needed for an absent
query. Exact metadata and original source witnesses remain in the linked ledger.

**Coverage status:** no missing selected-wire query restriction is demonstrated.

**analysis:** retain the source observations and version boundary separately.
Whether to suppress historical source warnings is a different policy question.

## Gap example: removed concrete interfaces

- **Classification:** TypeSpec-linter-only source/wire scope case.
- **Status:** population mismatch explained.
- **Project/API version:** Edge / `2026-06-01`.
- **Source:** `WorkflowTemplateVersion.tsp`.

**TypeSpec source**

```typespec
  createOrUpdate is ArmResourceCreateOrReplaceAsync<
    WorkflowTemplateVersion,
    {
      ...BaseParameters<WorkflowTemplateVersion>;
      ...VersionUpdateQueryParameters;
    }
  >;
```

This is the literal PUT declaration at source lines70–76. The interface's actual preceding annotation is `@removed(Versions.v2025_06_01)`; the exact source file hash is `6f98ad93b4d69f4401659abd2bbc3d9f0a3363fd1ef1a0708cb22106a8382e6a`.
Its PATCH sibling uses the same query model. Compiled metadata records the
actual removed interface state and both concrete workflowTemplates/versions
routes. Neither route occurs in the selected current Swagger. BulkActions has
the same whole-interface mechanism, with an explicit added/removed cycle ending
at `2026-09-06-preview`, before selected `2026-10-06-preview`.

| Engine          | Observed result                                                                     |
| --------------- | ----------------------------------------------------------------------------------- |
| Swagger linter  | 0 at the three removed-interface query contexts; selected wire lacks the interfaces |
| TypeSpec linter | Two concrete Edge updateType warnings and one BulkActions deleteInstances warning   |

**Explanation:** a removed interface still participates in unprojected TypeSpec.

**Coverage status:** all existing current-wire checks match; these source cases
are not confirmed missing original requirements.

**analysis:** preserve the three source warnings and their actual version states,
without changing production logic to equalize a version-mismatched count.

## Gap example: concrete C#-scoped DeploymentStacks endpoints

- **Classification:** TypeSpec-linter-only source/wire scope case.
- **Status:** exact target attribution complete; broader SDK lint policy not approved.
- **Project/API version:** DeploymentStacks / `2025-07-01`.
- **Source:** `client.tsp` and `ActionOnUnmanageDeleteParameters`.

**TypeSpec source**

```typespec
@@armResourceOperations(DeploymentStacksAtScope);
interface DeploymentStacksAtScope
  extends DeploymentStackCommonOps<Extension.ScopeParameter, "DeploymentStack"> {}
@@scope(DeploymentStacksAtScope.delete, "csharp");
```

The second actual interface, `DeploymentStacksWhatIfAtScope`, has the analogous
`csharp` DELETE scope. Their concrete source routes are
`/{scope}/providers/Microsoft.Resources/deploymentStacks/{deploymentStackName}`
and the corresponding `deploymentStacksWhatIfResults` route.

**Actual retained Swagger parameter**

```json
{ "$ref": "#/parameters/ActionOnUnmanageDeleteParameters.unmanageActionResources" }
```

This exact reference belongs to the six ordinary scope endpoints, not the two
`/{scope}` client declarations. All five query declarations and each complete
wire path/operationId/parameter index/origin are preserved in the declaration
ledger. The two C#-scoped routes are absent from the selected Swagger.

| Engine          | Observed result                                                                                                    |
| --------------- | ------------------------------------------------------------------------------------------------------------------ |
| Swagger linter  | 30 valid executed query findings at six ordinary endpoints;0 at the two C#-scoped routes absent from selected wire |
| TypeSpec linter | 40 distinct source query groups at eight concrete public HTTP-service endpoints                                    |

**Explanation:** the recovered extra endpoints are concrete, public service
operations with both template flags false. They are not unexposed template
instantiations. The source expressly declares C# client scopes.

**Coverage status:** the ten additional source checks are outside selected-wire
matching. Every one of the30 ordinary wire cases matches.

**analysis:** keep all40 raw/source occurrences. Do not normalize by the five
shared property positions, invent false positives or approve an SDK lint-policy
change to remove the source-only count.

## Recovery controls and provenance

Only25 missing-metadata projects were compiled, with maximum concurrency2 and
a1200-second capture budget. Setup had an1800-second budget. Source preparation
copied18,026 files belonging to those25 projects;491 TypeSpec/configuration files
were verified against exact specs-commit Git blobs. All15 original package
archives and2,925 runtime payload files were verified before/after recovery.
No original/current store or shared source alias was changed.

The first runtime binding hit the original ruleset's import-only export.
The first one-project compile then found duplicate versioning decorators from
diverged virtual-store peer links. Both failures are retained. The successful
process-local binding selects the exact15 original physical package payloads for
JavaScript and TypeSpec resolution. It verifies65 dependency source bindings,
all compiler peers, and every actual loaded TypeSpec/JavaScript source file.
Normal ENOENT probing and innermost nested package resolution have regressions.
The successful preflight reproduced the original ContainerApps two-warning
multiset before the other24 projects were dispatched.

Original18 tests remain. Four runtime-binding controls and six recovered-target
controls cover the former failures, complete finite matching, concrete SDK scopes,
actual removed versions and shared-site multiplicity. Four additional completed-staging controls verify379 raw/valid/matched cases,
full input provenance, the signed16-case difference and production-scope separation.
No control approves a policy retirement.

## Impacted source files and conclusion

The main/production GET scope remains218 matched query groups,42 impacted
projects and130 unique project-qualified diagnostic source paths. The full
four-verb source member has395 groups,67 impacted projects and197 such paths.
The Coverage schema retains4,338 assessed snapshot input files. These are
different inventories; no total-input count is substituted for impacted files.

All395 source target identities, all379 selected-wire checks and all16 source-only
dispositions are now complete. No numerical target-attribution uncertainty
remains. Executed staging diagnostics are complete. Public publication and fresh immutable packet recovery passed. Broader
policy and migration acceptance remain with reviewers. Full-policy
equivalence and migration acceptance are not asserted.

## Executed staging provenance and signed accounting

The completed `arm-staging-spectral` packet contains379 errors, all379 valid and
matched to actual TypeSpec endpoint/query targets. Every original
validatorInputFile, sourceDocuments and sourceAttribution remains in
[the379-case staging ledger](staging-query-analysis.json). There is no pending
validity, source-document ambiguity, original-only case or current-wire
TypeSpec-only case. Full TypeSpec source scope still has16 additional cases.

Staging raw379−TypeSpec source395=−16. Swagger-higher excess0, TypeSpec-higher16,
absolute difference16; the complete490-project signed ledger is preserved.
Production GET's551−218=333 remains unchanged. Direct staged GET has218 raw
findings, not production's551: the old Network revalidation repeat mechanism is
not silently transferred between runtime profiles. The broad member already
contains those218 GET cases and must not be added to the main/production row.

The parent identity is
`7eebd1aed4f40d8305c29be3ecbf6b4ee4585db2f4b3b1b4fe5c800fac7583d8`;
the locally verified supplement identity is
`ee0bfdb3aa588f877f54ebb8fcdf6dce0fa447ab3ee3901b7552d77594b96f4b`.
Runtime is Nodev26.5.0, rulesets2.2.6 and Spectral1.23.1. Manifest/runtime/source/lock
identities and654 payload hashes are retained. No Swagger generation, TypeSpec
full490 rerun, new source or production-data mutation occurred.
The coordinator's [public release](https://github.com/msyyc/azure-rest-api-specs/releases/tag/migration-numeric-staging-20261229)
was freshly downloaded, safely extracted and verified:608,499 bytes, archiveSHA-256 `47857908493e1bde959e229ed487134eca3f9f861dee40a0b80d88cf08a2c0cb`, manifestSHA-256 `5652213a421026ca63612ef4fb3e1c534f8d0fa54f1fe95c6e923862980f3ce1`. All662 indexed files and three downloaded raw-input replays passed.
The author independently verified654 supplement payloads and exact equality of
all379 recovered query-case/declaration/source-target records. [Receipt](public-staging-recovery-receipt.json).

The [public metadata release](https://github.com/msyyc/typespec-azure/releases/tag/migration-numeric-query-metadata-20261229) and [archive](https://github.com/msyyc/typespec-azure/releases/download/migration-numeric-query-metadata-20261229/query-metadata-20261229-5.zip) are now freshly recovered:1,758,522 bytes, unchanged SHA-256 `a6529c21b5d0179f1e76d714f545fa0f2734ba83ded4282802ce2a1a4c98d484`, manifest `6d534b198eeb71cf217a7718cb43dd953162db441bf875f62858b462b3254898`. Safe extraction203/all202 indexed hashes, all25 original97 configured multisets, exact379 staging keys andnative-13=2/native-415=40 representatives passed without compilation. [Portable receipt](metadata-recovery.json).
