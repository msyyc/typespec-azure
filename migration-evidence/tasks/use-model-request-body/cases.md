# Request-body comparison evidence

Reader-facing report: [migration.md](migration.md). Verified excerpt bytes and
source-file hashes: [source-excerpts.json](runs/refresh-20261228-pr6484/source-excerpts.json).

## Differing project summary

Only source-scope count differences are listed here. The
[complete exact operation/body ledger](runs/refresh-20261228-pr6484/analysis.json)
retains all 18 Swagger checks, all 42 captured source events, actual selected
counterparts, retained schema witnesses and both count scopes. Matching controls
are not additional differing projects.

| Project                 | Swagger raw | TypeSpec source raw | TypeSpec selected-API raw | Cause and disposition                                                                          |
| ----------------------- | ----------: | ------------------: | ------------------------: | ---------------------------------------------------------------------------------------------- |
| DataFactory             |           0 |                   5 |                         5 | Five [indexer-model bodies](#indexer-model-bodies); valid additional source enforcement.       |
| DeveloperHub            |           0 |                   1 |                         1 | One [Record body](#indexer-model-bodies); valid additional source enforcement.                 |
| HDInsight               |           1 |                   2 |                         2 | One matched array body plus one [Record body](#indexer-model-bodies).                          |
| MachineLearningServices |           4 |                   5 |                         5 | Four matched arrays plus one [Record update body](#indexer-model-bodies).                      |
| OffAzure                |           0 |                  12 |                        12 | Eleven [unknown bodies](#unknown-bodies) plus one [Record update body](#indexer-model-bodies). |
| Network                 |           0 |                   2 |                         2 | Two [unknown bodies](#unknown-bodies).                                                         |
| Resources/deployments   |           0 |                   1 |                         1 | One [unknown body](#unknown-bodies).                                                           |
| ResourceConnector       |           0 |                   1 |                         0 | One [SDK-only override](#sdk-only-override); outside API comparison, applicability pending.    |

Selected-API raw difference is `18 - 41 = -23`, with zero opposing Swagger excess.
Full source difference is `18 - 42 = -24`. Those numbers do not mean 23/24
Swagger code bugs: the source policy is deliberately stronger, and one source
operation has no selected API counterpart.

## Additional selected API enforcement

The 23 additional groups are disjoint by actual project/operation/path/method:
14 intrinsic unknown bodies and nine root indexer models. Each has a selected
operation with the same body signature and an actual retained API operation.
No source-only operation is inserted into these counts.

### Unknown bodies

- **Classification:** TypeSpec-linter-only.
- **Status:** Additional source plain-model policy, not an approved retirement of broader guideline intent.
- **Project/API version:** `Microsoft.OffAzure/OffAzure` / `2024-12-01-preview`.
- **Exact operation:** `Microsoft.OffAzure.ImportSites.deleteImportedMachines`.
- **Source:** Retained project snapshot `ImportSite.tsp:69`; captured suppressed warning at that operation.

**TypeSpec source**

```typespec
deleteImportedMachines is ArmResourceActionSync<
  ImportSite,
  unknown,
  ArmResponse<SasUriResponse>
>;
```

**Retained Swagger body schema**

```json
{}
```

| Engine          | Observed result                                                                  |
| --------------- | -------------------------------------------------------------------------------- |
| Swagger linter  | No finding: the selector requires an existing non-object `schema.type`.          |
| TypeSpec linter | One captured suppressed warning: an intrinsic unknown body is not a plain model. |

**Coverage status:** The current source requirement is enforced. This does not
prove missing-schema-type or arbitrary external JSON is fully covered by the
original rule. The mechanism accounts for eleven OffAzure operations, Network's
`NspAccessRules.reconcile` and `NspAssociations.reconcile`, and
`DeploymentsOperationGroup.calculateTemplateHash`.

**Gap analysis and decision:** Preserve the existing source check and captured
suppressions. An API owner must weigh changing an established arbitrary payload
against preserving compatibility. This report does not change the payload,
approve a suppression or label the original selector as automatically defective.

### Indexer model bodies

- **Classification:** TypeSpec-linter-only.
- **Status:** Stronger source plain-model policy.
- **Project/API version:** `Microsoft.DevHub/DeveloperHub` / `2025-03-01-preview`.
- **Exact operation:** `Microsoft.DevHub.VersionedTemplates.generate`.
- **Source:** Retained `VersionedTemplate.tsp:58`.

**TypeSpec source**

```typespec
generate is ArmResourceActionSync<
  VersionedTemplate,
  Record<string>,
  ArmResponse<GenerateVersionedTemplateResponse>,
  BaseParameters = Azure.ResourceManager.Foundations.SubscriptionBaseParameters
>;
```

**Retained Swagger body schema**

```json
{
  "type": "object",
  "additionalProperties": {
    "type": "string"
  }
}
```

| Engine          | Observed result                                                        |
| --------------- | ---------------------------------------------------------------------- |
| Swagger linter  | No finding: the emitted root type is object.                           |
| TypeSpec linter | One captured suppressed warning: the actual root model has an indexer. |

**Coverage status:** The check targets the root body, not every Record-valued
property. A plain model containing a map property is compliant. The nine API
groups are DataFactory's `Factories.createOrUpdate`, `Factories.addDataFlow`,
`PipelineResources.createOrUpdate`, `PipelineResources.createRun`,
`ChangeDataCaptureResources.createOrUpdate`; DeveloperHub's `generate`;
HDInsight's `Configurations.update`; MachineLearningServices'
`InferenceEndpoints.update`; OffAzure's `TomcatWebApplicationsController.update`.
Named DataFactory models are included because their actual bodies have indexers,
not because their names resemble `Record`.

**Gap analysis and decision:** Keep source-policy and wire-type conclusions
separate. The original selector accepts these object schemas; the TypeSpec
requirement rejects root indexers to support extensible model-shaped payloads.
Existing API compatibility may justify retaining authored suppressions after
owner review. Do not wrap or redesign established bodies solely to equalize totals.

## SDK-only override

- **Classification:** TypeSpec-linter-only, outside selected API comparison.
- **Status:** Applicability pending.
- **Project/API version:** `Microsoft.ResourceConnector/ResourceConnector` / `2025-03-01-preview`.
- **Source:** Retained `client.tsp:19-39`; warning targets `tags` at line 37.

**Verified source statements**

```typespec
@body
tags?: Record<string>,
```

```typespec
@@override(Appliances.update, AppliancesUpdateCustomized, "javascript,python");
```

The captured source operation is the global `AppliancesUpdateCustomized`.
Its inferred HTTP metadata is POST
`/{subscriptionId}/{resourceGroupName}/{provider}/{resourceName}`, with a single
Record body. There is no same-path/method selected operation and no such
operation in any retained Swagger document. The actual ARM update operation must
not be substituted merely because both concern an appliance.

| Engine          | Observed result                                                            |
| --------------- | -------------------------------------------------------------------------- |
| Swagger linter  | No corresponding API operation or body check exists.                       |
| TypeSpec linter | One captured suppressed source warning; the Record predicate is confirmed. |

**Coverage status:** Outside original API comparison. The predicate is known,
but whether the ARM body requirement applies to this SDK-only representation
remains pending. It is excluded from the 41-warning selected-API raw comparison
and from the baseline recall denominator; it remains in all 42 observations.

**Gap analysis and decision:** ARM lint and SDK owners must decide the applicable
source scope. Do not infer an ARM API-body defect, declare a false positive,
approve an exclusion or implement a service-graph filter from this report alone.

## Same-check correspondence and template repair

The ledger's eighteen relations require **all** of: same project, actual selected
version, case-preserved full path, method, one captured source event, one selected
operation/source-ID association, matching body signature and a retained non-object
body parameter. Unrelated AST/source associations are not made equivalent.

Primitive source bodies map to primitive emitted bodies. Array displays and
named array aliases are verified in the actual source. For example:

```typespec
model RaiBlocklistItemsBulkAddRequest is Array<RaiBlocklistItemBulkRequest>;
```

The Marketplace `Operation` union contains a free string branch and string
literals; its two captured body warnings correspond to two emitted string
body checks. These are exact same-body relations, not project-overlap credit
or a minimum chosen from endpoint totals.

The new owning source has both template guards, unwraps model-property types,
and targets a project-owned body property or the operation. The actual
[positive control](runs/refresh-20261228-pr6484/controls/positive.tsp) contains:

```typespec
@post
@route("/providers/Microsoft.Refresh/upload")
op Upload<T>(@body body: T): void;
op upload is Upload<bytes>;
```

Both canonical and instrumented workers report one warning, not a warning for
the generic declaration plus its alias. The corresponding
[plain-model control](runs/refresh-20261228-pr6484/controls/compliant.tsp) reports
zero; the [suppressed control](runs/refresh-20261228-pr6484/controls/suppressed.tsp)
reports zero configured plus one suppressed. The six compiled controls preserve
diagnostic and source/HTTP/AST invariants. Fourteen owning tests also cover
independent endpoints sharing a body target, inherited concrete endpoints,
primitives, arrays, Records, File, model-property wrappers, plain nested
collections, void and multipart boundaries.

Automation's current `Runbooks.replaceContent` has a real string body at
`Runbook.tsp:141` and one warning matching one Swagger check. The historical
aggregate has two warnings for Automation; all other project aggregate counts
are unchanged. The new code/tests support the existing repair tracked by
[Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438) and
[Azure/typespec-azure#6484](https://github.com/Azure/typespec-azure/pull/6484).
The old individual producer/closure trace is not admissibly recovered, and the
compiler/library/worker closure changed. This is **not** proof that every aspect
of the `43 -> 42` delta is caused only by the rule edit.

## Gap analysis and decision

The assessed original non-object-body predicate is covered in all eighteen
captured API contexts. There are 23 additional valid selected-API source
violations, and one SDK-only applicability-pending observation. No production
change is recommended merely to match counts. Preserve compatibility decisions
and current suppressions for owner review.

The measured compiler-input inventory is 4,342 spec-owned `.tsp` files. It differs
from the 4,338 project-source snapshots by 57 actual-only and 53 snapshot-only
paths, not four simple additions. Installed libraries are excluded from both
report file counts; the compiler-input count includes shared spec imports.

The [sealed local manifest](runs/refresh-20261228-pr6484/manifest.json),
[validation](runs/refresh-20261228-pr6484/validation.json) and
[complete counted ledger](runs/refresh-20261228-pr6484/analysis.json) retain the
exact head/core/closure, suppressed events and scope distinctions. Public asset
download/replay, PR-wide CI, release/enablement and migration acceptance remain
pending or not assessed. Source excerpts above are verified retained snapshot
bytes, not invented standalone examples or an assertion of raw Git-blob replay.
