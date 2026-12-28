# PR6485: same-check and one-sided assessment

## Differing-project summary

Only six projects have unequal raw totals. Full 490-project population and matching controls remain in the [CSV](runs/refresh-20261228-pr6485/project-accounting.csv) and [accounting](runs/refresh-20261228-pr6485/accounting.json), not this difference table.

| Project     | Swagger raw / valid contexts | TypeSpec raw / valid targets | After-analysis cause, coverage status and proposed action                                                                                                         |
| ----------- | ---------------------------: | ---------------------------: | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Network     |                      91 / 12 |                      13 / 13 | 12 exact corresponding contexts; +79 repeated Swagger observations and one removed-version source warning. Preserve both mechanisms; no count-driven code change. |
| AppService  |                      20 / 20 |                      22 / 22 | 20 exact matches plus two SDK-only override operations. Valid source-policy findings, outside selected-service comparison.                                        |
| NetApp      |                        2 / 2 |                        5 / 5 | Two exact matches plus three removed SubvolumeInfo operations. Preserve source/version boundary.                                                                  |
| Search      |                        2 / 2 |                        4 / 4 | Two exact matches plus two SDK-only overrides. Do not credit overrides as emitted counterparts.                                                                   |
| DataBoxEdge |                        1 / 1 |                        2 / 2 | One exact match plus one SDK-only feasibility override. Keep its actual post/route/header facts separate.                                                         |
| Kusto       |                        0 / 0 |                        1 / 1 | Selected shared-route 202 is emitted under `x-ms-paths`; valid additional TypeSpec coverage, not original recall.                                                 |

Signed raw difference: `78 - 2 - 3 - 2 - 1 - 1 = 69`; positive 78, negative 9, absolute 87. Every differing group and both directions are accounted for.

## Validity and correspondence method

The source is [PR6485 candidate903e34](https://github.com/Azure/typespec-azure/blob/903e34ac784620601691e3341ef47d93afded981/packages/typespec-azure-resource-manager/src/rules/lro-location-header.ts), not the historical source216ccf. The [sealed manifest](runs/refresh-20261228-pr6485/manifest.json) binds exact source/core/worker/package inputs; [validation](runs/refresh-20261228-pr6485/validation.json) records complete execution and original graph/event invariants.

For each of 166 events, the actual recorded operation—not merely a source-node association—has a numeric 202 variant without case-insensitive Location. All event diagnostics exactly match the original captured suppressed multiset; configured total is zero. Distinct operation targets remain distinct even when an SDK path or declaration is shared.

Independently, all 156 original project/path/method/202 contexts have retained emitted response witnesses lacking Location. Swagger's [function](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/packages/rulesets/src/spectral/functions/has-header.ts) is case-insensitive. Original raw 235 observations remain unchanged.

A pair additionally requires an actual source/selected AST-origin association, exact project/HTTP route/verb, bad numeric 202 in both source and selected operations, and the same bad retained wire response. All 156 original contexts pass; exactly 156 TypeSpec events pair. AST candidates alone, shared counts, source locations or header names do not establish correspondence. No fuzzy case/path or placeholder normalization is used.

## Network repetition

The 91 Network observations occupy 12 original response contexts. Source/selected/wire predicates match each context exactly once. Repeated input-associated observations contribute 79 raw occurrences, not 79 defects or false positives. Source attribution limits are preserved by the original observations; no guessed input-origin file is substituted.

The thirteenth source event is the old `BastionHosts.updateTags`, separately removed before selected `2026-03-01`. It does not “cancel” a missing original Location check; the original twelve are all paired.

**Gap analysis and decision:** keep raw multiplicity and the different source/version population separate. No production change is justified by the +78 project net.

## Kusto x-ms-paths

Project/version: Kusto / `2025-02-14`. Exact source `routes.tsp:90` includes:

```typespec
@route("/subscriptions/{subscriptionId}/providers/Microsoft.Kusto/locations/{location}/operationResults/{operationId}?operationResultResponseType=Location")
@get
@sharedRoute
getLocation(
  ...ApiVersionParameter,
  ...SubscriptionIdParameter,
  ...LocationResourceParameter,
  @path operationId: string,
  @query operationResultResponseType: "Location",
):
  | OkResponse
  | (AcceptedResponse & {
      @header("Azure-AsyncOperation")
      azureAsyncOperation: string;
    })
  | ErrorResponse;
```

This is a shortened excerpt of the verified declaration; documentation/constraints are omitted, not changed. The exact selected operation has 202 with only `Azure-AsyncOperation`. The saved `x-ms-paths` operation has the same missing Location; Swagger's [selector](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/packages/rulesets/src/spectral/az-arm.ts#L164-L178) only visits `paths`, so it reports zero.

| Engine          | Observed result                                                                                           |
| --------------- | --------------------------------------------------------------------------------------------------------- |
| Swagger linter  | 0: the selected route is outside its `paths` selector.                                                    |
| TypeSpec linter | 1 captured suppressed event at the actual `getLocation` operation; source and selected 202 lack Location. |

**Gap analysis and decision:** one valid selected-route improvement, not an original-equivalent case. Retain existing source traversal; service owners should review the authored suppression/header contract. No policy retirement or change to the existing API is approved here.

## SDK-only overrides

All five captured operations have explicit `@@override`/`@@Azure.ClientGenerator.Core.override` annotations in the frozen source and no selected HTTP operation. Their actual bad 202 responses establish source-policy validity, not selected-service matches.

| Project / source              | Captured operation                                             | Swagger | TypeSpec | Actual 202 headers                |
| ----------------------------- | -------------------------------------------------------------- | ------: | -------: | --------------------------------- |
| DataBoxEdge `client.tsp:2413` | `DataBoxEdgeDevicesCheckResourceCreationFeasibilityCustomized` |       0 |        1 | Azure-AsyncOperation, Retry-After |
| Search `client.tsp:654`       | `SharedPrivateLinkResourcesCreateOrUpdateCustomization`        |       0 |        1 | Azure-AsyncOperation              |
| Search `client.tsp:703`       | `SharedPrivateLinkResourcesDeleteCustomization`                |       0 |        1 | none                              |
| AppService `client.tsp:2044`  | `webAppsGetNetworkTraceOperationSlotCustomized`                |       0 |        1 | none                              |
| AppService `client.tsp:2081`  | `webAppsGetNetworkTraceOperationSlotV2Customized`              |       0 |        1 | none                              |

Zero means no original observation for that source target in the selected comparison; the excluded SDK source population has no Swagger compliance measurement.

Search's verified source binds:

```typespec
@@Azure.ClientGenerator.Core.override(
  SharedPrivateLinkResources.createOrUpdate,
  SharedPrivateLinkResourcesCreateOrUpdateCustomization,
  "go,csharp,javascript"
);
@@Azure.ClientGenerator.Core.override(
  SharedPrivateLinkResources.delete,
  SharedPrivateLinkResourcesDeleteCustomization,
  "go,csharp,javascript"
);
```

The captured create source uses `@put`; delete uses `@delete`. Their actual routes omit the `sharedPrivateLinkResources` literal segment, and both have zero selected candidates. DataBoxEdge and AppService overrides have their own actual POST/source routes and must not be matched to a differently shaped primary service operation. AppService's two source operations share a route but remain separate targets.

**Gap analysis and decision:** five valid source-only findings, outside original comparison. Keep source scope and actual suppressions visible; a comparison repair must not delete them as noise or claim another emitted match. SDK/API owners retain any source-model/header decisions.

## Removed-version declarations

NetApp's `SubvolumeInfos` interface and SubvolumeInfo model are annotated `@removed(Versions.v2026_09_01)`; selected version is `2026-09-15-preview`. Its update (`SubvolumeInfo.tsp:238`), delete (`:252`) and getMetadata (`:276`) operations have no selected candidates, but each actual source 202 has Azure-AsyncOperation/Retry-After and no Location.

| Project / selected version  | Exact source target                                   | Swagger | TypeSpec | After-analysis disposition                                          |
| --------------------------- | ----------------------------------------------------- | ------: | -------: | ------------------------------------------------------------------- |
| NetApp / 2026-09-15-preview | `SubvolumeInfos.update`, `SubvolumeInfo.tsp:238`      |       0 |        1 | Removed-version source, not a current emitted counterpart.          |
| NetApp / 2026-09-15-preview | `SubvolumeInfos.delete`, `SubvolumeInfo.tsp:252`      |       0 |        1 | Removed-version source, not a current emitted counterpart.          |
| NetApp / 2026-09-15-preview | `SubvolumeInfos.getMetadata`, `SubvolumeInfo.tsp:276` |       0 |        1 | Removed-version source, not a current emitted counterpart.          |
| Network / 2026-03-01        | `BastionHosts.updateTags`, `BastionHost.tsp:97`       |       0 |        1 | Removed-version source, separate from the current update operation. |

Network's old declaration has:

```typespec
@removed(Versions.v2026_01_01)
@sharedRoute
@patch(#{ implicitOptionality: false })
updateTags is ArmCustomPatchAsync<
  BastionHost,
  PatchModel = TagsObject,
  LroHeaders = ArmAsyncOperationHeader<FinalResult = BastionHost> &
    Azure.Core.Foundations.RetryAfterHeader,
  Error = CloudError
>;
```

Selected Network `2026-03-01` no longer exposes that declaration. The newer update operation is a separate retained selected counterpart; an equal path does not make the removed source operation the same versioned target.

**Gap analysis and decision:** four valid source-policy findings outside the selected-version comparison. Preserve the boundary, not a fabricated missing Swagger check. No version filtering or production change is approved solely to equalize totals.

## Template repair and historical delta

Actual candidate tests cover one exposed template alias, an inherited generic-interface endpoint, two independent aliases, mixed-case compliant Location and non-202 compliance. Six installed canonical/instrumented positive/compliant/suppressed compilations passed with identical diagnostics and unchanged original source/AST/HTTP invariants. [Controls](runs/refresh-20261228-pr6485/controls.json).

The new 166 versus old 168 aggregate is **not** an isolated two-warning code effect. Historical supporting evidence records source216ccf/corec2b/compiler1.18.1 and even a different configured/suppressed partition from the old main report. Current source903e34/coreb2a/compiler1.19.0, source retention and package closure are separately sealed. Without a same-closure old/new per-event ledger, do not label both removed occurrences template artifacts. The controls establish the guard behavior; the new full capture establishes the new population.

## Assessment and publication boundary

All 156 observed original checks are correspondingly detected; 166 valid source targets consist of those 156 plus one selected `x-ms-paths` improvement and nine source-population findings. This quantified result does not establish general template/range, data-plane, raw-emission or migration equivalence.

All 490 programs succeeded; 15 archives/3,005 members and full baseline integrity were verified. Actual spec-owned compiler inputs are 4,342, a different inventory from 4,338 frozen project snapshots. The original sanitized metadata stream remains in the coordinator's sealed packet; large-asset publication and public replay are pending. No PR-wide CI, release URL or migration acceptance is claimed.
