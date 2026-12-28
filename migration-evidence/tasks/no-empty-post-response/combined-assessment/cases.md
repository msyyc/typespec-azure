# Code-backed combined response-check cases

All counts refer to the fresh three-rule run, not the historical singleton. The [complete ledger](case-ledger.json.gz) preserves every original key, native group, warning, edge and disposition. Group totals are not independent code-bug totals. [All differing projects](projects.md) retain both directions.

## Confirmed coverage gaps

330 original check groups lack required captured warnings in the assessed collection. The mechanisms below explain all 330; a callback discarded before diagnostic retention is not counted as coverage or as an authored suppression.

<a id="library-owned-targets"></a>

## LRO body reports filtered at library-owned targets

**Classification:** Functional issues - TypeSpec; 186 grouped Swagger checks / 186 raw observations; zero captured TypeSpec counterparts for these checks.

**Exact example key:** `swagger-b677eb0aef4888957241`; API `2024-06-01-preview`; `POST /subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.ApiCenter/services/{serviceName}/workspaces/{workspaceName}/apis/{apiName}/versions/{versionName}/definitions/{definitionName}/importSpecification`.

- **Project:** `specification/apicenter/resource-manager/Microsoft.ApiCenter/ApiCenter`
- **Source:** `Microsoft.ApiCenter.ApiDefinitions.importSpecification`, `ApiDefinition.tsp:44:3`.
- **Observed metadata:** recognized LRO `true`, final result `void`, visited by resource root `true`.

**Actual TypeSpec declaration**

```typespec
@doc("Imports the API specification.")
  importSpecification is ArmResourceActionAsync<
    ApiDefinition,
    ApiSpecImportRequest,
    OkResponse,
    LroHeaders = ArmLroLocationHeader<FinalResult = void> &
      Azure.Core.Foundations.RetryAfterHeader
  >
```

**Retained Swagger predicate fields** (descriptions/headers unrelated to this check omitted; absence of `schema` is preserved):

```json
{
  "operationId": "ApiDefinitions_ImportSpecification",
  "x-ms-long-running-operation": true,
  "x-ms-long-running-operation-options": {
    "final-state-via": "location"
  },
  "responses": {
    "200": {},
    "202": {},
    "default": {
      "schema": {
        "$ref": "../../../../../../../../../common-types/resource-management/v5/types.json#/definitions/ErrorResponse"
      }
    }
  }
}
```

| Engine/evidence                                     | Observed result for this check                                                                                            |
| --------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------- |
| Swagger linter                                      | 1 captured occurrence(s); exact predicate confirmed.                                                                      |
| TypeSpec linter                                     | 0 configured or captured suppressed counterparts for this check.                                                          |
| Actual `arm-post-operation-response-codes` callback | Check `missing-200-schema-async`, target `Union`, location context `library`. A library target is not a retained warning. |

**Cause:** the owning root rule does execute the missing-200-body predicate, but reports against `operation.returnType`. The compiler linter retains only project-owned diagnostic targets. The actual callback provenance and canonical pre-suppression reconciliation establish the loss; this is not a source suppression.

**Coverage/action:** missing required warning. Report the violation at an appropriate project-owned operation/customization target and add a real inherited-template violation plus payload-compliant control. Keep response-rule ownership/duplicate effects separate; [#6149](https://github.com/Azure/typespec-azure/issues/6149) is broader redesign context, not a verified fix.

<a id="custom-lro-body"></a>

## Custom/provider LRO body checks outside the resource root

**Classification:** Functional issues - TypeSpec; 62 grouped Swagger checks / 215 raw observations; zero captured TypeSpec counterparts for these checks.

**Exact example key:** `swagger-9a8b48567b83b24d1f58`; API `2026-03-02`; `POST /subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Compute/restorePointCollections/{restorePointCollectionName}/restorePoints/{vmRestorePointName}/diskRestorePoints/{diskRestorePointName}/endGetAccess`.

- **Project:** `specification/compute/resource-manager/Microsoft.Compute/Compute/ComputeDisk`
- **Source:** `ComputeDisk.DiskRestorePoints.revokeAccess`, `DiskRestorePoint.tsp:103:3`.
- **Observed metadata:** recognized LRO `true`, final result `void`, visited by resource root `false`.

**Actual TypeSpec declaration**

```typespec
/**
   * Revokes access to a diskRestorePoint.
   */
  #suppress "@azure-tools/typespec-azure-core/no-openapi" "non-standard operations"
  @tag("IncrementalRestorePoints")
  @operationId("DiskRestorePoint_RevokeAccess")
  @action("endGetAccess")
  revokeAccess is DiskRestorePointsOps.ActionAsync<
    DiskRestorePoint,
    void,
    OkResponse,
    LroHeaders = ArmLroLocationHeader & Azure.Core.Foundations.RetryAfterHeader
  >
```

**Retained Swagger predicate fields** (descriptions/headers unrelated to this check omitted; absence of `schema` is preserved):

```json
{
  "operationId": "DiskRestorePoint_RevokeAccess",
  "x-ms-long-running-operation": true,
  "x-ms-long-running-operation-options": {
    "final-state-via": "location"
  },
  "responses": {
    "200": {},
    "202": {},
    "default": {
      "schema": {
        "$ref": "../../common-types/v1/common.json#/definitions/CloudError"
      }
    }
  }
}
```

| Engine/evidence | Observed result for this check                                   |
| --------------- | ---------------------------------------------------------------- |
| Swagger linter  | 1 captured occurrence(s); exact predicate confirmed.             |
| TypeSpec linter | 0 configured or captured suppressed counterparts for this check. |

**Cause:** the actual selected POST has a missing 200 body and recognized source LRO metadata, but is absent from the root rule's registered-resource operation list. `no-empty-post-response` excludes recognized LROs, and `no-response-body` exempts POST 200 from its general body requirement.

**Coverage/action:** missing required warning in the assessed collection. Extend the responsible ARM POST traversal to applicable exposed operations, with custom/provider LRO violation and valid-payload controls. Do not equate `isResourceOperation` association with actual root visitation.

<a id="custom-status"></a>

## Custom/provider status checks outside the resource root

**Classification:** Functional issues - TypeSpec; 43 grouped Swagger checks / 51 raw observations; zero captured TypeSpec counterparts for these checks.

**Exact example key:** `swagger-271c97c71c0b585e0997`; API `2015-05-01`; `POST /subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Insights/components/{resourceName}/ApiKeys`.

- **Project:** `specification/applicationinsights/resource-manager/Microsoft.Insights/ApplicationInsights/ComponentAPIs`
- **Source:** `ComponentAPIs.APIKeysOperationGroup.create`, `routes.tsp:148:3`.
- **Observed metadata:** recognized LRO `false`, final result `None`, visited by resource root `false`.

**Actual TypeSpec declaration**

```typespec
/**
   * Create an API Key of an Application Insights component.
   */
  @route("/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Insights/components/{resourceName}/ApiKeys")
  @post
  create(
    ...ApiVersionParameter,
    ...SubscriptionIdParameter,
    ...ResourceGroupParameter,

    /**
     * The name of the Application Insights component resource.
     */
    @path
    resourceName: string,

    /** Properties that need to be specified to create an API Key of an Application Insights component. */
    @bodyRoot
    body: APIKeyRequest,
  ): ArmResponse<ApplicationInsightsComponentAPIKey> | never
```

**Retained Swagger predicate fields** (descriptions/headers unrelated to this check omitted; absence of `schema` is preserved):

```json
{
  "operationId": "APIKeys_Create",
  "responses": {
    "200": {
      "schema": {
        "$ref": "#/definitions/ApplicationInsightsComponentAPIKey"
      }
    }
  }
}
```

| Engine/evidence | Observed result for this check                                   |
| --------------- | ---------------------------------------------------------------- |
| Swagger linter  | 1 captured occurrence(s); exact predicate confirmed.             |
| TypeSpec linter | 0 configured or captured suppressed counterparts for this check. |

**Cause:** status validation iterates registered resource lifecycle/actions, not every exposed ARM POST. The other two assessed rules do not supply a status-set check. The example's 200 response already has a payload; a missing default is not an empty-body-rule defect.

**Coverage/action:** missing required status warning. Add an owning-rule custom/provider status violation and a compliant status-set control; do not broaden the synchronous-body rule to duplicate status policy.

<a id="payload-result-condition"></a>

## The final-payload condition is not enforced

**Classification:** Functional issues - TypeSpec; 39 grouped Swagger checks / 39 raw observations; zero captured TypeSpec counterparts for these checks.

**Exact example key:** `swagger-70a432e7a33e2f913251`; API `2022-08-01-preview`; `POST /{scope}/providers/Microsoft.Authorization/roleManagementAlerts/{alertId}/refresh`.

- **Project:** `specification/authorization/resource-manager/Microsoft.Authorization/Authorization/RoleManagementAlerts`
- **Source:** `Microsoft.RoleManagementAlerts.Alerts.refresh`, `Alert.tsp:61:3`.
- **Observed metadata:** recognized LRO `true`, final result `Microsoft.RoleManagementAlerts.AlertOperationResult`, visited by resource root `true`.

**Actual TypeSpec declaration**

```typespec
/**
   * Refresh an alert.
   */
  #suppress "@azure-tools/typespec-azure-resource-manager/no-response-body" "FIXME: Update justification, follow aka.ms/tsp/conversion-fix for details"
  refresh is Extension.ActionAsyncBase<
    Extension.ScopeParameter,
    Alert,
    void,
    Response = ArmAcceptedLroResponse<LroHeaders = ArmLroLocationHeader<FinalResult = AlertOperationResult>> &
      Azure.Core.Foundations.RetryAfterHeader & {
        @bodyRoot
        _: AlertOperationResult;
      },
    Error = CloudError
  >
```

**Retained Swagger predicate fields** (descriptions/headers unrelated to this check omitted; absence of `schema` is preserved):

```json
{
  "operationId": "Alerts_Refresh",
  "x-ms-long-running-operation": true,
  "x-ms-long-running-operation-options": {
    "final-state-via": "location",
    "final-state-schema": "#/definitions/AlertOperationResult"
  },
  "responses": {
    "202": {
      "schema": {
        "$ref": "#/definitions/AlertOperationResult"
      }
    },
    "default": {
      "schema": {
        "$ref": "#/definitions/Microsoft.Common.CloudError"
      }
    }
  }
}
```

| Engine/evidence | Observed result for this check                                   |
| --------------- | ---------------------------------------------------------------- |
| Swagger linter  | 1 captured occurrence(s); exact predicate confirmed.             |
| TypeSpec linter | 0 configured or captured suppressed counterparts for this check. |

**Cause:** the actual source LRO final result is a payload type, but the operation exposes only 202 and default. The native documentation requires 200 when a final payload schema is intended. `validateAsyncPost` instead chooses its expected set from the number of response codes and accepts the two-code set without inspecting that condition. A separate 202-body warning is not this missing-status check.

**Coverage/action:** missing conditional status enforcement. Use final-result metadata for the declared condition and add payload-result/no-200 violation, payload-result/200 compliance, and void-result/202-default compliance controls. No production edit is included here.

<a id="void-lro-policy"></a>

## Documented void-LRO contract versus the frozen Swagger set

**Classification:** Needs investigation; 169 grouped Swagger checks / 232 raw observations; zero captured TypeSpec counterparts for these checks.

**Exact example key:** `swagger-060e4eac20631a282a92`; API `2025-09-01-preview`; `POST /subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.ApiManagement/gateways/{gatewayName}/hostnameBindings/{hostnameBindingName}/refreshSecret`.

- **Project:** `specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement`
- **Source:** `Microsoft.ApiManagement.GatewayHostnameBindingResources.refreshSecret`, `GatewayHostnameBindingResource.tsp:94:3`.
- **Observed metadata:** recognized LRO `true`, final result `void`, visited by resource root `true`.

**Actual TypeSpec declaration**

```typespec
/**
   * Refresh the secret for an API Management gateway hostname binding.
   */
  @Azure.Core.useFinalStateVia("azure-async-operation")
  refreshSecret is ArmResourceActionAsyncBase<
    GatewayHostnameBindingResource,
    void,
    Response = ArmAcceptedLroResponse<LroHeaders = ArmCombinedLroHeaders &
      Azure.Core.Foundations.RetryAfterHeader>,
    BaseParameters = Azure.ResourceManager.Foundations.DefaultBaseParameters<GatewayHostnameBindingResource>
  >
```

**Retained Swagger predicate fields** (descriptions/headers unrelated to this check omitted; absence of `schema` is preserved):

```json
{
  "operationId": "ApiGatewayHostnameBinding_RefreshSecret",
  "x-ms-long-running-operation": true,
  "x-ms-long-running-operation-options": {
    "final-state-via": "azure-async-operation"
  },
  "responses": {
    "202": {},
    "default": {
      "schema": {
        "$ref": "../../../../../../../../../common-types/resource-management/v5/types.json#/definitions/ErrorResponse"
      }
    }
  }
}
```

| Engine/evidence | Observed result for this check                                   |
| --------------- | ---------------------------------------------------------------- |
| Swagger linter  | 1 captured occurrence(s); exact predicate confirmed.             |
| TypeSpec linter | 0 configured or captured suppressed counterparts for this check. |

**Cause:** source metadata confirms `finalResult: void`. The TypeSpec contract accepts 202 + default, while the frozen Swagger function requires an additional 200 or 204. [Prior maintainer guidance](https://github.com/Azure/typespec-azure/issues/857#issuecomment-2138277638) supports the native no-final-body behavior. It does not approve rewriting this frozen baseline or dropping the 200 condition for payload results.

**Coverage/action:** documented contract difference, not an unexplained non-execution. ARM/API owners must decide the migration disposition of the legacy combination requirement. Preserve these valid-under-original-contract keys until that decision; do not automatically mark them Swagger false positives or TypeSpec implementation bugs.

<a id="legacy-marker"></a>

## Legacy marker versus independent source response checks

**Classification:** Swagger False positives under the explicit 2026-12-28 review decision; 15 grouped Swagger checks / 15 retained raw observations. These keys are excluded from the valid Swagger total and are not credited as TypeSpec matches.

**Exact example key:** `swagger-ec199cd7352f5b9da848`; API `2024-11-01`; `POST /subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.DomainRegistration/domains/{domainName}/renew`.

- **Project:** `specification/domainregistration/resource-manager/Microsoft.DomainRegistration/DomainRegistration`
- **Source:** `Microsoft.DomainRegistration.Domains.renew`, `Domain.tsp:117:3`.
- **Observed metadata:** recognized LRO `false`, final result `None`, visited by resource root `true`.

**Actual TypeSpec declaration**

```typespec
/**
   * Description for Renew a domain.
   */
  #suppress "@azure-tools/typespec-azure-resource-manager/arm-post-operation-response-codes" "FIXME: Update justification, follow aka.ms/tsp/conversion-fix for details"
  #suppress "@azure-tools/typespec-azure-resource-manager/lro-location-header" "FIXME: Update justification, follow aka.ms/tsp/conversion-fix for details"
  @summary("Renew a domain.")
  renew is ArmResourceActionSync<
    Domain,
    void,
    OkResponse | AcceptedResponse | NoContentResponse,
    Error = DefaultErrorResponse
  >
```

**Retained Swagger predicate fields** (descriptions/headers unrelated to this check omitted; absence of `schema` is preserved):

```json
{
  "operationId": "Domains_Renew",
  "responses": {
    "200": {},
    "202": {},
    "204": {},
    "default": {
      "schema": {
        "$ref": "#/definitions/DefaultErrorResponse"
      }
    }
  }
}
```

| Engine/evidence                          | Observed result for this check                                                                                               |
| ---------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| Swagger linter                           | 1 captured occurrence(s); exact predicate confirmed.                                                                         |
| TypeSpec linter                          | 0 configured or captured suppressed counterparts for this check.                                                             |
| Actual `no-empty-post-response` callback | Check `missing-200-schema-sync`, target `Operation`, location context `project`. A library target is not a retained warning. |

**Cause:** the original selector treats 202/legacy options as async and reports a missing literal marker before returning. None of the three assessed rules directly enforces that wire-marker representation. Actual source LRO recognition and a body/status warning are different facts.

**Review decision:** for this assessment, the reviewer rejects inferring an LRO marker requirement from 202 alone when the captured source has no recognized LRO. The [decision and exact 15-key membership](adjudications.json) classify these findings as Swagger false positives, reducing the valid Swagger count from 766 to 751. This is the selected report policy, not newly verified deployed-API behavior. The original function still selects the async branch from 202/true-marker/options; it does not simply enter that branch whenever the synchronous set fails.

**Coverage/action:** no new TypeSpec marker check is required for these false-positive findings under the review decision. Keep all original Swagger observations and the source/modeling limits. Independent valid body/status warnings on the same operation remain unchanged; do not turn them into marker matches or declare the whole response contract compliant.

<a id="independent-response-checks"></a>

## Independent response checks after the marker early return

**Classification:** TypeSpec Improvements; 13 source operation/check groups and 13 captured warnings.

- **Project:** `specification/domainregistration/resource-manager/Microsoft.DomainRegistration/DomainRegistration`
- **Source:** `Microsoft.DomainRegistration.Domains.renew`, `Domain.tsp:117:3`.
- **Observed metadata:** recognized LRO `false`, final result `None`, visited by resource root `true`.

**Actual TypeSpec declaration**

```typespec
/**
   * Description for Renew a domain.
   */
  #suppress "@azure-tools/typespec-azure-resource-manager/arm-post-operation-response-codes" "FIXME: Update justification, follow aka.ms/tsp/conversion-fix for details"
  #suppress "@azure-tools/typespec-azure-resource-manager/lro-location-header" "FIXME: Update justification, follow aka.ms/tsp/conversion-fix for details"
  @summary("Renew a domain.")
  renew is ArmResourceActionSync<
    Domain,
    void,
    OkResponse | AcceptedResponse | NoContentResponse,
    Error = DefaultErrorResponse
  >
```

**Retained Swagger predicate fields** (descriptions/headers unrelated to this check omitted; absence of `schema` is preserved):

```json
{
  "operationId": "Domains_Renew",
  "responses": {
    "200": {},
    "202": {},
    "204": {},
    "default": {
      "schema": {
        "$ref": "#/definitions/DefaultErrorResponse"
      }
    }
  }
}
```

| Engine          | Observed result                                                                                                                                         |
| --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Swagger linter  | No corresponding captured warning for this native check.                                                                                                |
| TypeSpec linter | `@azure-tools/typespec-azure-resource-manager/no-empty-post-response`: A synchronous POST 200 response must have a body. Use 204 for an empty response. |

**Cause:** Swagger's missing-marker branch returns before its remaining response checks. The captured source warnings diagnose separate body/status violations. Their validity does not turn them into marker matches.

**Coverage/action:** additional valid execution, not assumed proof of a Swagger implementation bug. The 13 groups are 1 synchronous body, 9 status and 3 forbidden-body checks; retain the distinct checks and warning identities.

<a id="opposing-status-policy"></a>

## Opposing allowed-status policy observations

**Classification:** Needs investigation; 50 source operation/check groups and 50 captured warnings.

- **Project:** `specification/azureresiliencemanagement/resource-manager/Microsoft.AzureResilienceManagement/AzureResilienceManagement`
- **Source:** `Microsoft.AzureResilienceManagement.Drills.addOrUpdateResources`, `drill.tsp:298:3`.
- **Observed metadata:** recognized LRO `true`, final result `void`, visited by resource root `true`.

**Actual TypeSpec declaration**

```typespec
#suppress "@azure-tools/typespec-azure-resource-manager/arm-post-operation-response-codes" "Per Azure REST API guidelines and the Spectral PostResponseCodes rule, LRO POST operations with no final body must return 202 + 204 + default. This TSP ARM library rule conflicts with that requirement; we follow the official guideline."
  @route(ServiceGroupRoute)
  @sharedRoute
  @armResourceAction(Drill)
  @post
  @doc("This enables the user to include, exclude or update resources from their Drill.")
  addOrUpdateResources is ArmResourceActionAsync<
    Drill,
    AddOrUpdateResourcesRequest,
    ArmNoContentResponse,
    ServiceGroupAndRequestHeadersParameters,
    LroHeaders = ArmAsyncOperationHeader &
      ArmLroLocationHeader &
      Azure.Core.Foundations.RetryAfterHeader
  >
```

**Retained Swagger predicate fields** (descriptions/headers unrelated to this check omitted; absence of `schema` is preserved):

```json
{
  "operationId": "Drills_AddOrUpdateResources",
  "x-ms-long-running-operation": true,
  "x-ms-long-running-operation-options": {
    "final-state-via": "location"
  },
  "responses": {
    "202": {},
    "204": {},
    "default": {
      "schema": {
        "$ref": "../../../../../../../../../common-types/resource-management/v6/types.json#/definitions/ErrorResponse"
      }
    }
  }
}
```

| Engine          | Observed result                                                                                                                                                                                                                                                    |
| --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Swagger linter  | No corresponding captured warning for this native check.                                                                                                                                                                                                           |
| TypeSpec linter | `@azure-tools/typespec-azure-resource-manager/arm-post-operation-response-codes`: Long-running post operations must have 202 and default responses. They must also have a 200 response if the final response has a schema. They must not have any other responses. |

**Cause:** these source operations contain 202 + 204 + default. The frozen Swagger set allows that combination; the TypeSpec documentation/implementation disallow the extra 204. The source suppression explicitly cites the opposing guideline. The predicate execution is proven, but the applicable requirement is not resolved by that fact. Forty-nine final results are void; one is a payload.

**Coverage/action:** keep these 50 current-version groups validity-pending until the governing contract is confirmed. Six older/source-population groups have the same validity question. Retain all observations, source final-result facts, conflicting documentation and both literal sets. Do not declare validity, false positives or approved retirement merely from code, a historical comment or totals.

<a id="source-population"></a>

## Source versus selected-version population

**Classification:** Outside comparison scope; 19 source operation/check groups and 19 captured warnings.

- **Project:** `specification/advisor/resource-manager/Microsoft.Advisor/Advisor`
- **Source:** `Microsoft.Advisor.TriageRecommendations.approveTriageRecommendation`, `TriageRecommendation.tsp:96:3`.
- **Observed metadata:** recognized LRO `false`, final result `None`, visited by resource root `false`.

**Actual TypeSpec declaration**

```typespec
#suppress "@azure-tools/typespec-azure-core/no-openapi" "Compatibility: preserves the legacy approve action wire shape in API versions 2025-05-01-preview and 2026-02-01-preview; changing it would alter the triageRecommendations_ApproveTriageRecommendation operation."
  #deprecated "This operation is no longer supported. The Azure Advisor triage workflow has been retired and there is no replacement API. Clients should stop calling this operation."
  @doc("Deprecated: This operation is no longer supported. The Azure Advisor triage workflow has been retired and there is no replacement API. Clients should stop calling this operation.")
  @summary("Approve triage recommendation by id.")
  @operationId("triageRecommendations_ApproveTriageRecommendation")
  @action("approve")
  approveTriageRecommendation is TriageRecommendationOps.ActionSync<
    TriageRecommendation,
    void,
    OkResponse
  >
```

| Engine          | Observed result                                                                                                                                         |
| --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Swagger linter  | No corresponding captured warning for this native check.                                                                                                |
| TypeSpec linter | `@azure-tools/typespec-azure-resource-manager/no-empty-post-response`: A synchronous POST 200 response must have a body. Use 204 for an empty response. |

**Selected-snapshot linkage:** original AST/interface matches `[]`; represented violation matches `[]`. This is snapshot membership, not a projected lint run.

**Cause:** these source operation/check contexts are absent or no longer violating in the selected API. Body/unambiguous source findings retain confirmed validity; six older status groups independently remain contract-pending. Actual operation/interface AST identity and selected metadata determine common-population membership.

**Coverage/action:** outside the selected emitted comparison, not automatically false positives and not silently removed from source-policy counts. Population membership does not settle validity. A route/name match to a different versioned operation is not correspondence.

<a id="sdk-only-operation"></a>

## SDK-only scoped operation with a copied source position

**Classification:** Outside comparison scope; 1 source operation/check groups and 1 captured warnings.

- **Project:** `specification/resources/resource-manager/Microsoft.Resources/deploymentStacks`
- **Source:** `Microsoft.Resources.DeploymentStacks.DeploymentStacksAtScope.validateStack`, `routes.tsp:41:3`.
- **Observed metadata:** recognized LRO `true`, final result `Microsoft.Resources.DeploymentStacks.DeploymentStackValidateResult`, visited by resource root `true`.

**Actual TypeSpec declaration**

```typespec
/** Runs preflight validation on the Deployment stack template at the specified scope to verify its acceptance to Azure Resource Manager. */
  #suppress "@azure-tools/typespec-azure-resource-manager/arm-post-operation-response-codes" "Back compat. There's a 400 response for validation failures."
  @added(Versions.v2024_03_01)
  @action("validate")
  validateStack is Extension.ActionAsync<
    Scope,
    DeploymentStack,
    DeploymentStack,
    DeploymentStackValidateResult,
    OverrideResourceName = ResourceName,
    Error =
      | ErrorResponse
      | ValidationBadRequestResponse<DeploymentStackValidateResult>
  >
```

| Engine          | Observed result                                                                                                                                                                                                                                                    |
| --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Swagger linter  | No corresponding captured warning for this native check.                                                                                                                                                                                                           |
| TypeSpec linter | `@azure-tools/typespec-azure-resource-manager/arm-post-operation-response-codes`: Long-running post operations must have 202 and default responses. They must also have a 200 response if the final response has a schema. They must not have any other responses. |

**Cause:** the actual owner is the C# client customization `DeploymentStacksAtScope.validateStack`, not merely the shared `routes.tsp` position. Frozen `client.tsp:20-55` creates that concrete interface and scopes it to C#. Its generic-scope path is absent from every retained Swagger document, despite appearing in the HTTP snapshot.

**Coverage/action:** this particular source-policy occurrence is outside the emitted comparison. Do not exclude all inherited operations, copied locations, or SDK customization files. [Reviewed binding](adjudications.json) preserves the exact owner and scope decision.

**Actual SDK-only declaration**

```typespec
@@armResourceOperations(DeploymentStacksAtScope);
interface DeploymentStacksAtScope
  extends DeploymentStackCommonOps<Extension.ScopeParameter, "DeploymentStack"> {}

@@scope(DeploymentStacksAtScope.get, "csharp");
@@scope(DeploymentStacksAtScope.list, "csharp");
@@scope(DeploymentStacksAtScope.validateStack, "csharp");
@@scope(DeploymentStacksAtScope.createOrUpdate, "csharp");
@@scope(DeploymentStacksAtScope.exportTemplate, "csharp");
@@scope(DeploymentStacksAtScope.delete, "csharp");
```
