# Evidence details: no-empty-post-response

> These are the retained C `55820832` run-2 examples and historical execution
> notes. The [current three-rule assessment](combined-assessment/README.md) and
> [current code-backed cases](combined-assessment/cases.md) supersede these counts
> for the refreshed report. The [singleton reassessment](report-authoring/README.md)
> remains frozen historical evidence. Later public asset/source recovery completed; old pending
> publication statements below are historical, not current receipt status.
> Counts remain bound to assessed C `55820832`, not the later PR-head guard/core
> changes. No captured diagnostic or source-policy finding is rewritten.

## Difference summary

Only differing scoped projects and broader check groups appear here; exact matching controls and the complete 490-project inventory follow in linked data. The scorecard retains all 145 TypeSpec warnings. Selected-graph membership below explains source/wire population; it is **not** a new projected-lint total or permission to replace 145 with 140.

| Scoped differing project                                                                                           | Owned Swagger body checks | TypeSpec source warnings | All PostResponseCodes Swagger diagnostics | Scoped absolute / relative difference | Cause and analysis                                                                                                                                                     |
| ------------------------------------------------------------------------------------------------------------------ | ------------------------: | -----------------------: | ----------------------------------------: | ------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `specification/advisor/resource-manager/Microsoft.Advisor/Advisor`                                                 |                         0 |                        3 |                                         1 | 3 / 1.00                              | [earlier-version source entity absent from selected graph](#earlier-version-source-warnings); keep raw observations and the existing source policy.                    |
| `specification/app/resource-manager/Microsoft.App/ContainerApps`                                                   |                         3 |                        4 |                                         5 | 1 / 0.25                              | [earlier-version source entity absent from selected graph](#earlier-version-source-warnings); keep raw observations and the existing source policy.                    |
| `specification/domainregistration/resource-manager/Microsoft.DomainRegistration/DomainRegistration`                |                         0 |                        1 |                                         1 | 1 / 1.00                              | [missing-marker early return; independent body warning](#domainregistration-independent-checks-at-equal-counts); keep raw observations and the existing source policy. |
| `specification/servicefabricmanagedclusters/resource-manager/Microsoft.ServiceFabric/ServiceFabricManagedClusters` |                         1 |                        2 |                                        18 | 1 / 0.50                              | [earlier-version source entity absent from selected graph](#earlier-version-source-warnings); keep raw observations and the existing source policy.                    |

The remaining differing groups are 401 async-selector body findings and 647 status/marker/202/204 findings, outside the selected rule. They are **unassessed for broader TypeSpec enforcement**, not declared covered merely because another rule exists. [All project signed/absolute/relative counts](runs/run-2-20261221-55820832/analysis/per-project-analysis.json), [complete branch inventory](runs/run-2-20261221-55820832/analysis/correspondence-summary.json), and [74 project dispositions](runs/run-2-20261221-55820832/analysis/broad-swagger-only-disposition.json) retain both directions.

## Owned-check correspondence

All **139 / 139** saved synchronous missing-body occurrences are linked to **139 distinct captured TypeSpec warnings**, with no unresolved or many-to-one assignment. Every saved occurrence is a distinct source-document/API-version/operation/check context; repeated input collapsing does not alter this 139 count. The other six TypeSpec warnings are retained separately. No message/name/count-only matching was used.

The [139-row ledger](runs/run-2-20261221-55820832/analysis/owned-swagger-correspondence.json) records the exact saved operation JSON path/document hash, API version, source attribution and missing `200` schema, plus the corresponding selected-version HTTP operation and missing/void body. The [145-row ledger](runs/run-2-20261221-55820832/analysis/native-operation-correspondence.json) retains each actual operation target, source range, HTTP variants, LRO metadata, ARM scope and selected-version linkage. All 139 paths are `paths` POST operations, with no conditional-query paths and no source-document/selected-version mismatch ([scope check](runs/run-2-20261221-55820832/analysis/saved-api-scope-check.json)).

The assessed [rule predicate/guards/target](https://github.com/Azure/typespec-azure/blob/55820832e75f11c63c12a12469c6d4a15b561b47/packages/typespec-azure-resource-manager/src/rules/no-empty-post-response.ts#L23-L50) and [canonical violation/compliance controls](https://github.com/Azure/typespec-azure/blob/55820832e75f11c63c12a12469c6d4a15b561b47/packages/typespec-azure-resource-manager/test/rules/no-empty-post-response.test.ts#L55-L272) have the exact bytes recorded in the source/test proof; function-level claims are not inferred from counts.

### Probe validity and source identity

Exactly 42 firing source programs were compiled in isolated processes, with the original worker's resolved options, target-only target settings, `emit: []`, `noEmit: true` and `warningAsError: false`. Configured and pre-suppression diagnostic **multisets** both reconcile exactly to the full 145 configured + 0 suppressed findings. The separately declared 1,800-second metadata budget used **239.641 seconds**; this did not extend the earlier full-run budget or rerun 490 projects. Runtime entrypoint hashes/compiler instances were checked, and original source entities/HTTP metadata were invariant after selected-version snapshots.

Version snapshots use the same installed `getVersioningMutators` / `unsafe_mutateSubgraphWithNamespace` / `getHttpService` contract as the pinned worker's alignment code. Linkage requires the **same actual compiler operation AST node and containing-interface AST node**, then exact selected-version POST path and body metadata. This is snapshot membership, not a lint rerun on projected types. Raw processes, options, hashes and primitive records are preserved in [probe summary](runs/run-2-20261221-55820832/analysis/probe-summary.json); [independent JSON crosscheck](runs/run-2-20261221-55820832/analysis/independent-correspondence-crosscheck.json) independently verifies completeness.

The current `isResourceOperation(program, op)` association classification is **137 associated / 8 unassociated**. It was collected after the actual diagnostic records and does not replay deprecated `getArmResources` traversal. Neither that classification nor `145 - 82` measures a pure PR gain: the earlier 82-warning report used different source/compiler inputs (`1.18.1` versus this `1.19.0` closure).

## Earlier-version source warnings

**Classification:** source-population differences. **Coverage status:** all five satisfy the unchanged source-program body predicate; actual selected-version snapshots exclude those original entities. **Analysis:** retain the source policy and raw warnings; no version filtering or source change is proposed by this repair. Reviewers retain any broader alignment/policy decision.

### Advisor: three removed triage actions

| Source target                                                                                                                                                                                                                                  | Selected API | Actual HTTP route                                                                                                                                                            | Exclusion witness                                                                           |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------- |
| [TriageRecommendations.approveTriageRecommendation](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/advisor/resource-manager/Microsoft.Advisor/Advisor/TriageRecommendation.tsp#L96) | `2026-10-01` | `POST /subscriptions/{subscriptionId}/providers/Microsoft.Advisor/resiliencyReviews/{reviewId}/providers/Microsoft.Advisor/triageRecommendations/{recommendationId}/approve` | interface availability `Unavailable`; zero selected-clone matches for this original entity. |
| [TriageRecommendations.rejectTriageRecommendation](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/advisor/resource-manager/Microsoft.Advisor/Advisor/TriageRecommendation.tsp#L108) | `2026-10-01` | `POST /subscriptions/{subscriptionId}/providers/Microsoft.Advisor/resiliencyReviews/{reviewId}/providers/Microsoft.Advisor/triageRecommendations/{recommendationId}/reject`  | interface availability `Unavailable`; zero selected-clone matches for this original entity. |
| [TriageRecommendations.resetTriageRecommendation](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/advisor/resource-manager/Microsoft.Advisor/Advisor/TriageRecommendation.tsp#L120)  | `2026-10-01` | `POST /subscriptions/{subscriptionId}/providers/Microsoft.Advisor/resiliencyReviews/{reviewId}/providers/Microsoft.Advisor/triageRecommendations/{recommendationId}/reset`   | interface availability `Unavailable`; zero selected-clone matches for this original entity. |

**TypeSpec source (verbatim excerpts; incomplete enclosing context is intentional):**

```text
@removed(Versions.v2026_03_01_preview)
interface TriageRecommendations {

  approveTriageRecommendation is TriageRecommendationOps.ActionSync<
    TriageRecommendation,
    void,
    OkResponse
  >;
```

**Explanation:** The containing interface is removed at `2026-03-01-preview`; selected `2026-10-01` marks it unavailable. All three source actions return `200` without a body and have no recognized LRO metadata, but none has a corresponding POST path in the retained selected Swagger files. One representative action plus the actual interface annotation is shown; the same proven parent-removal cause covers all three.

**Saved Swagger evidence:** no same-path POST node exists in the project's retained selected Swagger files. Source removal and actual selected-version membership, rather than a guessed schema excerpt, explain the absence. [Document identities](runs/run-2-20261221-55820832/analysis/retained-swagger-documents-read.json) and [all six witnesses](runs/run-2-20261221-55820832/analysis/source-only-witnesses.json) retain the checks.

**Proposed action:** no source repair from this evidence. Preserve raw counts; any change to source-versus-versioned comparison policy requires a separate reviewed decision.

### ContainerApps: removed and re-added Logic App action

| Source target                                                                                                                                                                                                     | Selected API | Actual HTTP route                                                                                                                                                                                           | Exclusion witness                                                                       |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| [LogicApps.deployWorkflowArtifacts](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/app/resource-manager/Microsoft.App/ContainerApps/LogicApp.tsp#L101) | `2026-07-01` | `POST /subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.App/containerApps/{containerAppName}/providers/Microsoft.App/logicApps/{logicAppName}/deployWorkflowArtifacts` | operation availability `Removed`; zero selected-clone matches for this original entity. |

**TypeSpec source (verbatim excerpts; incomplete enclosing context is intentional):**

```text
  @removed(Versions.v2026_01_01)
  @added(Versions.v2026_03_02_preview)
  @removed(Versions.v2026_07_01)
  deployWorkflowArtifacts is ArmResourceActionSync<
    LogicApp,
    WorkflowArtifacts,
    OkResponse,
    LogicAppParentParameter,
    OptionalRequestBody = true,
    Error = DefaultErrorResponse
  >;
```

**Explanation:** The operation's removal/re-addition/removal sequence ends with removal at selected `2026-07-01`. The selected snapshot excludes this operation; the retained selected Swagger has no same POST path. The other three Revision body warnings have exact saved counterparts.

**Saved Swagger evidence:** no same-path POST node exists in the project's retained selected Swagger files. Source removal and actual selected-version membership, rather than a guessed schema excerpt, explain the absence. [Document identities](runs/run-2-20261221-55820832/analysis/retained-swagger-documents-read.json) and [all six witnesses](runs/run-2-20261221-55820832/analysis/source-only-witnesses.json) retain the checks.

**Proposed action:** no source repair from this evidence. Preserve raw counts; any change to source-versus-versioned comparison policy requires a separate reviewed decision.

### Service Fabric: two independently versioned operations share one route

| Source target                                                                                                                                                                                                                                                                    | Selected API         | Actual HTTP route                                                                                                                                                | Exclusion witness                                                                       |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| [ManagedApplyMaintenanceWindow.postNoBody](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/servicefabricmanagedclusters/resource-manager/Microsoft.ServiceFabric/ServiceFabricManagedClusters/ManagedCluster.tsp#L179) | `2026-05-01-preview` | `POST /subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.ServiceFabric/managedClusters/{clusterName}/applyMaintenanceWindow` | operation availability `Removed`; zero selected-clone matches for this original entity. |

**TypeSpec source (verbatim excerpts; incomplete enclosing context is intentional):**

```text
  @removed(Versions.v2026_05_01_preview)
  @action("applyMaintenanceWindow")
  @sharedRoute
  @operationId("managedApplyMaintenanceWindow_Post")
  postNoBody is ArmResourceActionSync<ManagedCluster, void, OkResponse>;


  @added(Versions.v2026_05_01_preview)
  @action("applyMaintenanceWindow")
  @sharedRoute
  @operationId("managedApplyMaintenanceWindow_Post")
  post is ArmResourceActionSync<
    ManagedCluster,
    ApplyMaintenanceWindowRequest,
    OkResponse,
    OptionalRequestBody = true
  >;
}
```

**Explanation:** `postNoBody` is removed at selected `2026-05-01-preview`; `post` is added at that same boundary. Both retain independent source warnings and deliberately share the wire path and explicit operation ID. The selected graph contains only `post`, and the saved check maps to `N-461-1`, not to both definitions. This is not a duplicate-warning fix or a route-based deduplication opportunity.

**Retained Swagger excerpt for the current replacement operation:**

```json
{
  "operationId": "managedApplyMaintenanceWindow_Post",
  "bodyParameters": [
    {
      "name": "body",
      "in": "body",
      "description": "The content of the action request",
      "required": false,
      "schema": {
        "$ref": "#/definitions/ApplyMaintenanceWindowRequest"
      }
    }
  ],
  "response200": {
    "description": "The request has succeeded."
  }
}
```

The request body of the current replacement and selected AST identity distinguish it from the earlier `void` request; name/route equality alone is not used.

**Proposed action:** no source repair from this evidence. Preserve raw counts; any change to source-versus-versioned comparison policy requires a separate reviewed decision.

## DomainRegistration: independent checks at equal counts

**Classification:** check-sequencing/selector difference. **Coverage status:** the selected TypeSpec body policy executes; the different legacy-marker requirement is not covered by this rule. This is not classified as an approved retirement, a TypeSpec false positive, or a confirmed source defect.

Project `specification/domainregistration/resource-manager/Microsoft.DomainRegistration/DomainRegistration`, selected API `2024-11-01`; [actual authored operation](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/domainregistration/resource-manager/Microsoft.DomainRegistration/DomainRegistration/Domain.tsp#L117), `N-230-0`. Both engines have one raw finding in this project, but **not for the same check**.

**TypeSpec source (verbatim):**

```text
  #suppress "@azure-tools/typespec-azure-resource-manager/arm-post-operation-response-codes" "FIXME: Update justification, follow aka.ms/tsp/conversion-fix for details"
  #suppress "@azure-tools/typespec-azure-resource-manager/lro-location-header" "FIXME: Update justification, follow aka.ms/tsp/conversion-fix for details"
  @summary("Renew a domain.")
  renew is ArmResourceActionSync<
    Domain,
    void,
    OkResponse | AcceptedResponse | NoContentResponse,
    Error = DefaultErrorResponse
  >;
```

**Retained Swagger excerpt:**

```json
{
  "operationId": "Domains_Renew",
  "responses": {
    "200": {
      "description": "The request has succeeded."
    },
    "202": {
      "description": "The request has been accepted for processing, but processing has not yet completed."
    },
    "204": {
      "description": "There is no content to send for this request, but the headers may be useful."
    },
    "default": {
      "description": "An unexpected error response.",
      "schema": {
        "$ref": "#/definitions/DefaultErrorResponse"
      }
    }
  }
}
```

The legacy marker property is present: `false`; it is true: `false`. Actual HTTP metadata has a `200` response without a body, and `getLroMetadata` returns no LRO metadata. The operation remains in the selected HTTP graph.

| Engine          | Observed result                                                                              |
| --------------- | -------------------------------------------------------------------------------------------- |
| Swagger linter  | One missing-async-marker finding; the `200` body branch is not reached.                      |
| TypeSpec linter | One missing `200` body warning, configured and unsuppressed; no legacy-marker check claimed. |

**Code-backed cause:** retained `PostResponseCodes` version `2.2.6` sets its async selector from `202`, the literal true marker, or options. When selected but the marker is not true, it pushes the marker message and immediately returns. Its later `200` schema test therefore cannot fire for this node. The exact compiled function SHA256 is `8513848870ea780506625dba663f3e258b97311397671320cc0481066949d556`; the upstream source identity is [retained separately](runs/run-2-20261221-55820832/analysis/validation-inventory.json). No Swagger function was re-executed.

The source's suppressions target different ARM rule IDs, not this warning. Exhaustive selected-target capture records no suppressed diagnostic here. **Analysis:** retain the independent body warning; do not copy the early return merely to equalize counts. Whether to change upstream error priority or broader LRO modeling remains a separate maintainer decision. No unrelated source fix or suppression is proposed.

## Broader checks and all 74 Swagger-only projects

The complete Swagger member has six observed check families (plus an empty-response branch with no saved hit). The repaired rule is not a replacement for all of them. The 647 non-body-`200` observations have 379 independent check contexts; async-selector missing `200` schemas add 401 observations / 248 contexts. Their sum is 1,048 observations / 627 contexts, separate from the 139 owned contexts.

| Original check                   | Raw / independent check contexts | Related TypeSpec responsibility inspected                                                 | Assessed corpus status                                                       |
| -------------------------------- | -------------------------------: | ----------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| Async-selector200 missing schema |                        401 / 248 | ARM `arm-post-operation-response-codes` has a related resource-scoped async200-body check | Outside selected target; other-rule captured counts/completeness unassessed. |
| Async allowed statuses           |                        362 / 291 | ARM `arm-post-operation-response-codes`                                                   | Outside selected target; other-rule captured counts/completeness unassessed. |
| Sync allowed statuses            |                          34 / 34 | ARM `arm-post-operation-response-codes`                                                   | Outside selected target; other-rule captured counts/completeness unassessed. |
| Legacy async marker              |                          15 / 15 | Different metadata/polling-guidance responsibility, not marker parity                     | Outside selected target; other-rule captured counts/completeness unassessed. |
| 202 must not carry schema        |                         235 / 38 | ARM `no-response-body` plus overlapping resource-scoped ARM POST validation               | Outside selected target; other-rule captured counts/completeness unassessed. |
| 204 must not carry schema        |                            1 / 1 | ARM `no-response-body`                                                                    | Outside selected target; other-rule captured counts/completeness unassessed. |

`no-response-body` is in **`@azure-tools/typespec-azure-resource-manager`**, not Azure Core. Its operation listener explicitly exempts `POST 200` and checks forbidden bodies on `202`/`204` responses. The ARM POST status rule still iterates `getArmResources` lifecycle/actions; its async status policy is not identical to the Swagger policy (for example its allowed-code sets do not reproduce the Swagger `204` LRO form). The generic/template boundaries of these rules matter. Source inspection and passing sibling unit tests do **not** prove all custom/provider endpoints or all saved LRO checks are covered. No counts are credited to unexecuted siblings.

Assessed source references: [ARM POST status/body responsibility](https://github.com/Azure/typespec-azure/blob/55820832e75f11c63c12a12469c6d4a15b561b47/packages/typespec-azure-resource-manager/src/rules/arm-post-response-codes.ts#L35-L106) and [ARM response-body responsibility](https://github.com/Azure/typespec-azure/blob/55820832e75f11c63c12a12469c6d4a15b561b47/packages/typespec-azure-resource-manager/src/rules/no-response-body.ts#L23-L65). These are related ownership facts, not measured sibling corpus coverage.

The [74-project ledger](runs/run-2-20261221-55820832/analysis/broad-swagger-only-disposition.json) attributes every broad Swagger-only project to saved branches and retains all observation ordinals. Every row below has **0 owned synchronous missing-`200` findings** and **0 captured selected-rule warnings**; this is a scope disposition, not a full-policy waiver or a sibling-coverage claim.

| Broad Swagger-only project                                                                                | Swagger raw | Saved check families                                                  |
| --------------------------------------------------------------------------------------------------------- | ----------: | --------------------------------------------------------------------- |
| `specification/apicenter/resource-manager/Microsoft.ApiCenter/ApiCenter`                                  |           1 | async-selector200 schema=1                                            |
| `specification/appconfiguration/resource-manager/Microsoft.AppConfiguration/AppConfiguration`             |           2 | async status set=1, async-selector200 schema=1                        |
| `specification/applicationinsights/resource-manager/Microsoft.Insights/ApplicationInsights/ComponentAPIs` |           3 | sync status set=3                                                     |
| `specification/applicationinsights/resource-manager/Microsoft.Insights/ApplicationInsights/Components`    |           1 | legacy async marker=1                                                 |
| `specification/authorization/resource-manager/Microsoft.Authorization/Authorization/RoleManagementAlerts` |           4 | 202 schema=2, async status set=2                                      |
| `specification/azure-kusto/resource-manager/Microsoft.Kusto/Kusto`                                        |           8 | async-selector200 schema=8                                            |
| `specification/azure-native-integrations/resource-manager/Kore.AgentPlatform/AgentPlatform`               |           1 | async status set=1                                                    |
| `specification/azurearcdata/resource-manager/Microsoft.AzureArcData/AzureArcData`                         |           1 | async status set=1                                                    |
| `specification/azuredependencymap/resource-manager/Microsoft.DependencyMap/DependencyMap`                 |           3 | async status set=3                                                    |
| `specification/azurestackhci/resource-manager/Microsoft.AzureStackHCI/StackHCI`                           |           4 | async status set=2, async-selector200 schema=2                        |
| `specification/azurestackhci/resource-manager/Microsoft.AzureStackHCI/StackHCIVM`                         |           5 | async status set=5                                                    |
| `specification/batch/resource-manager/Microsoft.Batch/Batch`                                              |           1 | async status set=1                                                    |
| `specification/billing/resource-manager/Microsoft.Billing/Billing`                                        |           2 | async status set=2                                                    |
| `specification/cdn/resource-manager/Microsoft.Cdn/Cdn`                                                    |          12 | 202 schema=6, async status set=1, async-selector200 schema=5          |
| `specification/chaos/resource-manager/Microsoft.Chaos/Chaos`                                              |           6 | async status set=6                                                    |
| `specification/communication/resource-manager/Microsoft.Communication/Communication`                      |           2 | async status set=2                                                    |
| `specification/compute/resource-manager/Microsoft.Compute/Bulkactions`                                    |           4 | async status set=4                                                    |
| `specification/compute/resource-manager/Microsoft.Compute/Compute/ComputeDisk`                            |           3 | async-selector200 schema=3                                            |
| `specification/compute/resource-manager/Microsoft.Compute/Compute/ComputeGallery`                         |           1 | 202 schema=1                                                          |
| `specification/computebulkactions/ComputeBulkActions.Management`                                          |           1 | async status set=1                                                    |
| `specification/containerinstance/resource-manager/Microsoft.ContainerInstance/ContainerInstance`          |           3 | async status set=3                                                    |
| `specification/containerregistry/resource-manager/Microsoft.ContainerRegistry/Registry`                   |           2 | async-selector200 schema=2                                            |
| `specification/containerservice/resource-manager/Microsoft.ContainerService/aks`                          |           5 | 202 schema=1, async status set=1, async-selector200 schema=3          |
| `specification/cosmos-db/resource-manager/Microsoft.DocumentDB/DocumentDB`                                |           9 | 202 schema=1, async status set=3, async-selector200 schema=5          |
| `specification/dashboard/resource-manager/Microsoft.Dashboard/Dashboard`                                  |           1 | async-selector200 schema=1                                            |
| `specification/databasefleetmanager/resource-manager/Microsoft.DatabaseFleetManager/DatabaseFleetManager` |           5 | async status set=5                                                    |
| `specification/databoxedge/resource-manager/Microsoft.DataBoxEdge/DataBoxEdge`                            |           7 | async-selector200 schema=7                                            |
| `specification/datamigration/resource-manager/Microsoft.DataMigration/DataMigration`                      |           9 | 202 schema=1, async status set=1, async-selector200 schema=7          |
| `specification/dataprotection/resource-manager/Microsoft.DataProtection/DataProtection`                   |           7 | async status set=1, async-selector200 schema=6                        |
| `specification/devcenter/resource-manager/Microsoft.DevCenter/DevCenter`                                  |          10 | async status set=10                                                   |
| `specification/dynatrace/resource-manager/Dynatrace.Observability/DynatraceObservability`                 |           1 | async status set=1                                                    |
| `specification/edge/resource-manager/Microsoft.Edge/configurationmanager`                                 |           9 | async status set=9                                                    |
| `specification/extendedlocation/resource-manager/Microsoft.ExtendedLocation/CustomLocations`              |           1 | sync status set=1                                                     |
| `specification/fabric/resource-manager/Microsoft.Fabric/Fabric`                                           |           2 | async-selector200 schema=2                                            |
| `specification/frontdoor/resource-manager/Microsoft.Network/FrontDoor`                                    |           3 | async-selector200 schema=3                                            |
| `specification/hybridcompute/resource-manager/Microsoft.HybridCompute/HybridCompute`                      |           2 | async status set=1, async-selector200 schema=1                        |
| `specification/imagebuilder/resource-manager/Microsoft.VirtualMachineImages/ImageBuilder`                 |           4 | async status set=2, async-selector200 schema=2                        |
| `specification/iothub/resource-manager/Microsoft.Devices/IoTHub`                                          |           1 | async-selector200 schema=1                                            |
| `specification/keyvault/resource-manager/Microsoft.KeyVault/KeyVault`                                     |           2 | async status set=1, async-selector200 schema=1                        |
| `specification/migrate/resource-manager/Microsoft.OffAzure/OffAzure`                                      |           1 | async status set=1                                                    |
| `specification/mongocluster/resource-manager/Microsoft.DocumentDB/MongoCluster`                           |           1 | async status set=1                                                    |
| `specification/monitor/resource-manager/Microsoft.Insights/Insights/NetworkSecurityPerimeterApi`          |           3 | async status set=3                                                    |
| `specification/mysql/resource-manager/Microsoft.DBforMySQL/FlexibleServers`                               |           5 | async-selector200 schema=5                                            |
| `specification/netapp/resource-manager/Microsoft.NetApp/NetApp`                                           |          26 | async status set=13, async-selector200 schema=13                      |
| `specification/network/resource-manager/Microsoft.Network/Network/Network`                                |         458 | 202 schema=211, async status set=81, async-selector200 schema=166     |
| `specification/networkcloud/resource-manager/Microsoft.NetworkCloud/NetworkCloud`                         |          27 | async status set=27                                                   |
| `specification/newrelic/resource-manager/NewRelic.Observability/NewRelicObservability`                    |           1 | legacy async marker=1                                                 |
| `specification/oracle/resource-manager/Oracle.Database/OracleDatabase`                                    |           1 | async status set=1                                                    |
| `specification/paloaltonetworks/resource-manager/PaloAltoNetworks.Cloudngfw/Cloudngfw`                    |           3 | async status set=2, sync status set=1                                 |
| `specification/policyinsights/resource-manager/Microsoft.PolicyInsights/PolicyInsights/PolicyInsightsApi` |           2 | async-selector200 schema=2                                            |
| `specification/postgresql/resource-manager/Microsoft.DBforPostgreSQL/PostgreSql`                          |           3 | async status set=3                                                    |
| `specification/postgresqlhsc/resource-manager/Microsoft.DBforPostgreSQL/PostgresqlHsc`                    |           4 | async status set=2, async-selector200 schema=2                        |
| `specification/powerbidedicated/resource-manager/Microsoft.PowerBIdedicated/PowerBIDedicated`             |           2 | async-selector200 schema=2                                            |
| `specification/purestorage/resource-manager/PureStorage.Block/PureStorageBlock`                           |           6 | async status set=6                                                    |
| `specification/recoveryservicesbackup/resource-manager/Microsoft.RecoveryServices/RecoveryServicesBackup` |          12 | legacy async marker=7, async status set=3, async-selector200 schema=2 |
| `specification/recoveryservicessiterecovery/resource-manager/Microsoft.RecoveryServices/SiteRecovery`     |          46 | async status set=46                                                   |
| `specification/redhatopenshift/resource-manager/Microsoft.RedHatOpenShift/hcpopenshiftclusters`           |           1 | async status set=1                                                    |
| `specification/redisenterprise/resource-manager/Microsoft.Cache/RedisEnterprise`                          |           9 | async status set=5, async-selector200 schema=4                        |
| `specification/resources/resource-manager/Microsoft.Resources/deploymentStacks`                           |           3 | async status set=3                                                    |
| `specification/resources/resource-manager/Microsoft.Resources/deployments`                                |           5 | async status set=5                                                    |
| `specification/scvmm/resource-manager/Microsoft.ScVmm/ScVmm`                                              |           6 | async status set=6                                                    |
| `specification/search/resource-manager/Microsoft.Search/Search`                                           |           1 | async status set=1                                                    |
| `specification/security/resource-manager/Microsoft.Security/Security/AlertsAPI`                           |           1 | async status set=1                                                    |
| `specification/security/resource-manager/Microsoft.Security/Security/GovernanceAPI`                       |           1 | async status set=1                                                    |
| `specification/security/resource-manager/Microsoft.Security/Security/SecurityConnectorsDevOpsAPI`         |           1 | async status set=1                                                    |
| `specification/security/resource-manager/Microsoft.Security/Security/SecuritySolutionsAPI`                |           1 | legacy async marker=1                                                 |
| `specification/serialconsole/resource-manager/Microsoft.SerialConsole/SerialConsole`                      |           2 | sync status set=2                                                     |
| `specification/signalr/resource-manager/Microsoft.SignalRService/SignalRService`                          |           1 | 202 schema=1                                                          |
| `specification/solutions/resource-manager/Microsoft.Solutions/Solutions`                                  |           3 | 202 schema=1, async-selector200 schema=2                              |
| `specification/sphere/resource-manager/Microsoft.AzureSphere/AzureSphere`                                 |           2 | async status set=2                                                    |
| `specification/sqlvirtualmachine/resource-manager/Microsoft.SqlVirtualMachine/SqlVirtualMachine`          |           3 | async status set=3                                                    |
| `specification/subscription/resource-manager/Microsoft.Subscription/Subscription`                         |           1 | async status set=1                                                    |
| `specification/vmware/resource-manager/Microsoft.AVS/AVS`                                                 |           2 | async status set=2                                                    |
| `specification/webpubsub/resource-manager/Microsoft.SignalRService/SignalRService`                        |           1 | 202 schema=1                                                          |

### Representative retained branch witnesses

These are six already-attributed saved operation excerpts, not a schema/refclosure reassessment or a new Swagger execution. They demonstrate the checks outside the selected predicate. They do not establish corresponding TypeSpec sibling execution. [Exact messages, nodes and hashes](runs/run-2-20261221-55820832/analysis/broader-branch-samples.json) retain each witness.

#### missing-200-schema

Project `specification/apicenter/resource-manager/Microsoft.ApiCenter/ApiCenter` / `2024-06-01-preview`; saved ordinal `1`, exact `POST /subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.ApiCenter/services/{serviceName}/workspaces/{workspaceName}/apis/{apiName}/versions/{versionName}/definitions/{definitionName}/importSpecification` in `projects/specification/apicenter/resource-manager/Microsoft.ApiCenter/ApiCenter/swagger/preview/2024-06-01-preview/apicenter.json`.

```json
{
  "operationId": "ApiDefinitions_ImportSpecification",
  "responses": {
    "200": {
      "description": "The request has succeeded."
    },
    "202": {
      "description": "Resource operation accepted.",
      "headers": {
        "Location": {
          "type": "string",
          "description": "The Location header contains the URL where the status of the long running operation can be checked."
        },
        "Retry-After": {
          "type": "integer",
          "format": "int32",
          "description": "The Retry-After header can indicate how long the client should wait before polling the operation status."
        }
      }
    },
    "default": {
      "description": "An unexpected error response.",
      "schema": {
        "$ref": "../../../../../../../../../common-types/resource-management/v5/types.json#/definitions/ErrorResponse"
      }
    }
  },
  "x-ms-long-running-operation": true,
  "x-ms-long-running-operation-options": {
    "final-state-via": "location"
  }
}
```

Swagger observed: `200 return code does not have a schema specified. LRO POST must have a 200 return code if only if the final response is intended to have a schema, if not the 200 return code must not be specified.`. **Coverage status:** outside the repaired predicate; broader TypeSpec coverage unassessed. **Analysis:** retain this observation and seek separately scoped evidence before crediting an owning rule or proposing another source change.

#### async-status-set

Project `specification/appconfiguration/resource-manager/Microsoft.AppConfiguration/AppConfiguration` / `2025-08-01-preview`; saved ordinal `10`, exact `POST /subscriptions/{subscriptionId}/providers/Microsoft.AppConfiguration/locations/{location}/deletedConfigurationStores/{configStoreName}/purge` in `projects/specification/appconfiguration/resource-manager/Microsoft.AppConfiguration/AppConfiguration/swagger/preview/2025-08-01-preview/appconfiguration.json`.

```json
{
  "operationId": "ConfigurationStores_PurgeDeleted",
  "responses": {
    "200": {
      "description": "The request has succeeded."
    },
    "202": {
      "description": "Resource operation accepted.",
      "headers": {
        "Location": {
          "type": "string",
          "description": "The Location header contains the URL where the status of the long running operation can be checked."
        },
        "Retry-After": {
          "type": "integer",
          "format": "int32",
          "description": "The Retry-After header can indicate how long the client should wait before polling the operation status."
        }
      }
    },
    "204": {
      "description": "There is no content to send for this request, but the headers may be useful."
    },
    "default": {
      "description": "An unexpected error response.",
      "schema": {
        "$ref": "../../../../../../../../../common-types/resource-management/v5/types.json#/definitions/ErrorResponse"
      }
    }
  },
  "x-ms-long-running-operation": true,
  "x-ms-long-running-operation-options": {
    "final-state-via": "location"
  }
}
```

Swagger observed: `Long-running POST operations must initially return 202 with a default response and no schema. The final response must be 200 with a schema if one is required, or 204 with no schema if not. No other response codes are permitted.`. **Coverage status:** outside the repaired predicate; broader TypeSpec coverage unassessed. **Analysis:** retain this observation and seek separately scoped evidence before crediting an owning rule or proposing another source change.

#### sync-status-set

Project `specification/applicationinsights/resource-manager/Microsoft.Insights/ApplicationInsights/ComponentAPIs` / `2015-05-01`; saved ordinal `12`, exact `POST /subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Insights/components/{resourceName}/ApiKeys` in `projects/specification/applicationinsights/resource-manager/Microsoft.Insights/ApplicationInsights/ComponentAPIs/swagger/stable/2015-05-01/openapi.json`.

```json
{
  "operationId": "APIKeys_Create",
  "responses": {
    "200": {
      "description": "Azure operation completed successfully.",
      "schema": {
        "$ref": "#/definitions/ApplicationInsightsComponentAPIKey"
      }
    }
  }
}
```

Swagger observed: `Synchronous POST operations must have one of the following combinations of responses - 200 and default ; 204 and default. No other response codes are permitted.`. **Coverage status:** outside the repaired predicate; broader TypeSpec coverage unassessed. **Analysis:** retain this observation and seek separately scoped evidence before crediting an owning rule or proposing another source change.

#### async-marker

Project `specification/applicationinsights/resource-manager/Microsoft.Insights/ApplicationInsights/Components` / `2025-01-23-preview`; saved ordinal `15`, exact `POST /subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Insights/components/{resourceName}/purge` in `projects/specification/applicationinsights/resource-manager/Microsoft.Insights/ApplicationInsights/Components/swagger/preview/2025-01-23-preview/components_API.json`.

```json
{
  "operationId": "Components_Purge",
  "responses": {
    "202": {
      "description": "Azure operation completed successfully.",
      "schema": {
        "$ref": "#/definitions/ComponentPurgeResponse"
      }
    },
    "default": {
      "description": "An unexpected error response.",
      "schema": {
        "$ref": "#/definitions/ErrorResponseComponents"
      }
    }
  }
}
```

Swagger observed: `An async POST operation must set '"x-ms-long-running-operation" : true'.`. **Coverage status:** outside the repaired predicate; broader TypeSpec coverage unassessed. **Analysis:** retain this observation and seek separately scoped evidence before crediting an owning rule or proposing another source change.

#### 202-schema

Project `specification/authorization/resource-manager/Microsoft.Authorization/Authorization/RoleManagementAlerts` / `2022-08-01-preview`; saved ordinal `20`, exact `POST /{scope}/providers/Microsoft.Authorization/roleManagementAlerts/{alertId}/refresh` in `projects/specification/authorization/resource-manager/Microsoft.Authorization/Authorization/RoleManagementAlerts/swagger/preview/2022-08-01-preview/RoleManagementAlerts.json`.

```json
{
  "operationId": "Alerts_Refresh",
  "responses": {
    "202": {
      "description": "The request has been accepted for processing, but processing has not yet completed.",
      "schema": {
        "$ref": "#/definitions/AlertOperationResult"
      },
      "headers": {
        "Location": {
          "type": "string",
          "description": "The Location header contains the URL where the status of the long running operation can be checked."
        },
        "Retry-After": {
          "type": "integer",
          "format": "int32",
          "description": "The Retry-After header can indicate how long the client should wait before polling the operation status."
        }
      }
    },
    "default": {
      "description": "An unexpected error response.",
      "schema": {
        "$ref": "#/definitions/Microsoft.Common.CloudError"
      }
    }
  },
  "x-ms-long-running-operation": true,
  "x-ms-long-running-operation-options": {
    "final-state-via": "location",
    "final-state-schema": "#/definitions/AlertOperationResult"
  }
}
```

Swagger observed: `202 response for a LRO POST operation must not have a response schema specified.`. **Coverage status:** outside the repaired predicate; broader TypeSpec coverage unassessed. **Analysis:** retain this observation and seek separately scoped evidence before crediting an owning rule or proposing another source change.

#### 204-schema

Project `specification/securityinsights/resource-manager/Microsoft.SecurityInsights/SecurityInsights` / `2025-10-01-preview`; saved ordinal `989`, exact `POST /subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.OperationalInsights/workspaces/{workspaceName}/providers/Microsoft.SecurityInsights/incidents/{incidentIdentifier}/runPlaybook` in `projects/specification/securityinsights/resource-manager/Microsoft.SecurityInsights/SecurityInsights/swagger/preview/2025-10-01-preview/openapi.json`.

```json
{
  "operationId": "Incidents_RunPlaybook",
  "responses": {
    "204": {
      "description": "Azure operation completed successfully.",
      "schema": {}
    },
    "default": {
      "description": "An unexpected error response.",
      "schema": {
        "$ref": "#/definitions/CloudError"
      }
    }
  }
}
```

Swagger observed: `204 response for a Sync/LRO POST operation must not have a response schema specified.`. **Coverage status:** outside the repaired predicate; broader TypeSpec coverage unassessed. **Analysis:** retain this observation and seek separately scoped evidence before crediting an owning rule or proposing another source change.

## Provenance and counting limits

- The executed comparison is source-scope over 490 successful projects, with no filter/limit and no new Swagger generation. The original member and approved synchronous repair contract remain frozen; no broader responsibility was silently admitted.

- Scorecard arithmetic is `1187-145=(139-139)+401+647-5-1=1042`. Scoped signed excess is Swagger 0 / TypeSpec 6, absolute 6, with 486 equal-count projects; full-member signed excess is Swagger 1,044 / TypeSpec 2, absolute 1,046, with 388 equal-count projects. These are counts, not equivalence percentages. All 490 signed/absolute/relative rows are retained.

- Grouping uses source Swagger document, API version, exact operation path and independent full check message: 766 contexts versus 726 operation sites. Forty sites carry an additional independent check. The 421 repeat/input occurrences remain in raw counts. Separately, 421 reported-input fallback observations were attributed in the earlier saved-only assessment; those are different accounting dimensions, not an assumed identical set. That source-attribution work was not repeated here.

- The full-run wrapper took 9,912.281 seconds; actual TypeSpec execution ran `2026-12-21T10:39:22.044Z` through `11:34:44.228Z` within 10,800 seconds, with no budget overrun. Input verification/copy/final integrity overhead is not mislabeled as execution time. The later 42-project metadata probe used a separate 1,800-second budget and completed in 239.641 seconds.

- Fifteen official package payloads are attested, and 1,960 full-run entrypoint fingerprints matched the attested versions/hashes. Additional AutoRest/Swagger-tool packages identified by the worker are not claimed fully transitive-locked. Supported integration used `--no-lockfile`; source manifests/lock were restored, and no new runtime lock was emitted.

- Source snapshot S is `a2403f2cbb7a916e2eeb7c68478a36b4a620b6e9`, tree `a2e76c0bd03bbf84502ab8d154edc090b294109c`, snapshot parent / capture-time public source head `78229c4d642d651f9e737cf638c1a9af17fb2952`; core `0c32d530fe090044ad1361ab6bc032e042c2b27a`, compiler `1.19.0`, frozen specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`. The raw snapshot manifest's origin is a local publisher checkout. Canonical Azure binding comes from the approved parent, source/tree proof and an eventual equal-tree C; the raw origin was not overwritten. Current canonical C `55820832e75f11c63c12a12469c6d4a15b561b47` is now verified to have exactly that tested tree.

- Saved Swagger baseline `swagger-arm-20261117-6eeeaa99`, identity `7eebd1aed4f40d8305c29be3ecbf6b4ee4585db2f4b3b1b4fe5c800fac7583d8`, metadata commit `2c35e1f6a7139768b03234983ad201d8fefa4d0b`, uses frozen-reference compatibility assumptions. This is not proof of identical emission or blanket semantic equivalence.

- The previous report's 82 warnings / compiler 1.18.1 and incorrect 35/116 owned-policy denominator are superseded, not relabeled as this run or subtracted as a pure PR gain. The current 40 owned Swagger projects and 42 TypeSpec source projects must be kept distinct from 116 full-member Swagger projects.

## Validation and test-claim matrix

No tests/builds/installs/full coverage were repeated in this report phase. Existing source/test bytes match the public approved implementation; a targeted semantic metadata probe is separately labeled. [Detailed machine inventory](runs/run-2-20261221-55820832/analysis/validation-inventory.json) and [test-claim matrix](runs/run-2-20261221-55820832/analysis/test-claim-matrix.json) retain exact evidence responsibilities.

| Claim                                                                                                              | Executed evidence / limit                                                                                                                                                                                |
| ------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Absent/headers-only/one-empty200variant and explicitvoid are violations; scalar/empty-model payloads remain bodies | 24 canonical cases retained at approved source; focused54/54 plus full1483/1483; layer: canonical rule behavior.                                                                                         |
| Custom namespace/provider and arbitrary-interface POST coverage with ARM ancestry, not data-plane scope expansion  | 10new expanded canonical scenarios,8actual-package controls; layer: canonical rule behavior and injected package.                                                                                        |
| Concrete operation aliases are checked once; exposed templated-interface operations are not blanket-skipped        | 54/54 coupled and1483full package pass; source/test bytes identical; layer: canonical rule behavior.                                                                                                     |
| Bodyless204/payload200 and otherwise-offending getLroMetadata-recognized LRO are compliant/exempt                  | 8target controls passed; layer: canonical plus actual injected package.                                                                                                                                  |
| Independent operation findings are not merged by shared response                                                   | Two canonical operation targets; injected configured1+suppressed1=pre2, unmatched0; layer: canonical and injected suppression interaction.                                                               |
| Published resource/provider examples have actual diagnostic contrast                                               | 8/8 controls: each incorrect1/correct0, identical semantic snippets in both pages; exact target spans and document hashes retained; layer: actual authored/generated example compilation.                |
| Actual package activation boundaries                                                                               | Default configured library-all1 versus preset0; comparison opt-in still1; object metadata true/false separately checked; layer: injected registration/default integration.                               |
| All145 full observations are from tested inputs, with complete suppression capture                                 | 490success/0failed,145configured/0suppressed; all490unmatchedConfigured0;1960attested entrypoint fingerprints;42probe configured/pre-suppression multisets match; layer: full490 plus targeted metadata. |
| Every139owned Swagger occurrence has the same selected-version operation/body check                                | 139unique exact project/API/POSTpath matches, selected clone AST entity linkage, absent200schema/body on both sides; independent JSON crosscheck; layer: real-service correspondence.                    |
| Shared wire path does not collapse independently versioned operations                                              | Source postNoBody and post warn separately; selected-version clone removes the former and links the one saved check to the latter; layer: ServiceFabricManagedClusters real-service evidence.            |
| Equal project counts do not prove same-check coverage                                                              | Swagger1async-marker versus TypeSpec1missing200body; exact same route, different independent checks and upstream early return; layer: DomainRegistration negative control from real data.                |

The canonical suite retains 14 existing + 10 new expanded cases (24 total), with exact warning code/message/severity/authored-operation locations. Required coupled suites passed 54/54; the owning package passed 107 files / 1,483 tests at unchanged 10,000 ms test/hook limits and one worker. That serial pass used the single separately authorized diagnostic after the initial mixed timeout result; initial timing causes are unproven and the extra 1/1 allowance is exhausted. No timeout or source/assertion was changed.

Published examples passed 8/8; actual-package target controls passed 8/8; portable controls passed 41, while 6 unrelated unregistered resource-group fixtures were declared nonapplicable before running and are not counted as passes. Library-all/preset controls establish the activation boundary, but default activation remains unassessed for each of the 490 corpus projects. Suppression capture is exhaustive for the selected target, not for unexecuted sibling rules.

The supplemental full source/test typecheck remains red with 30 identical pre-existing test/config diagnostics and 0 task-file errors; it is not represented as a passing gate. Old-head public external-integration CI at `78229c4d6` is not green: 10 unchanged-base `use-operation-decorator` HEAD errors and 4 SchemaRegistry example output differences, with 0 observed target-rule diagnostics. This is historical causal evidence, not a CI waiver. The coordinator subsequently verified public integration SUCCESS at current C `55820832e75f11c63c12a12469c6d4a15b561b47`; this worker made no CI query and does not infer that every current-C gate is green. No unrelated source fix, local consumer suppression validation, CI rerun or private workflow was performed.

## Assessment and pending publication

All 139 owned saved contexts have exact captured counterparts; five source-version findings and one independent short-circuit finding explain the additional warnings. No unexplained owned-policy mismatch or supported source defect was found. Full PostResponseCodes coverage remains partial and unexecuted sibling/LRO completeness remains unassessed.

Canonical C `55820832e75f11c63c12a12469c6d4a15b561b47` is committed/pushed and exactly matches S/tree; its applicable public integration run `50814957678` succeeded per coordinator verification; cancelled predecessor `50814852945` is not used as the current result. This evidence version is identified by its enclosing commit, not a circular self-hash. Remote evidence/asset publication, remaining current-C CI/review decisions, distinct A/B checkpoints and independent fresh published-checkout recovery remain pending. Private companion: not created.

The [explicit asset allowlist](runs/run-2-20261221-55820832/assets.json) contains planned release URLs and hashes, not a claim that upload/download verification has occurred. Frozen archive C/E-pending fields remain capture-time facts; [the final source binding](runs/run-2-20261221-55820832/provenance/canonical-source-binding.json) supplies actual C without rewriting sealed TGZs or archives.

The report remains on `msyyc/typespec-azure`, branch `evidence/no-empty-post-response`, path `migration-evidence/tasks/no-empty-post-response/migration.md`. Historical `runs/run-1` is preserved. [Portable recovery and JSON reanalysis](RECOVER.md) requires no original machine/session directory and distinguishes reading, reanalysis and a fresh full regeneration.
