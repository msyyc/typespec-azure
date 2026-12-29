# Complete current-source case assessment

## Scope and provenance

Assessed source `216ccf8e69c96faa956791399edc4fe648bd70d9` / core `c2b1bf62972de761df5aefe4337d611dc5e25c34`.
All490 source and metadata executions, original baseline-before/after and all-file/
package/source/channel audits are complete. No generic new-corpus or metadata-data gap remains.
The [published source packet](https://github.com/msyyc/typespec-azure/releases/download/migration-unassessed-20261229-native/historical-216-native-semantic.zip) retains raw/native/metadata/input/tools and
exact source/package closure. Downloaded saved-audit and representative controls passed;
this does not mean full regeneration, semantic acceptance or policy approval.

The grouping unit is original member/project/path/method/check and TypeSpec qualified
rule/actual semantic operation/actual target/check. Location/message summaries remain
separate. Matching uses actual isolated callback owners, actual mutator source mappings,
exact retained method/path/status/property/header witnesses and the scoped native predicate.
No project overlap, common-name, count or position-only matching is used.

## Difference-group summary

| Project                                                                           | Swagger raw | TypeSpec scoped raw | Signed cause contributions                 | Difference |
| --------------------------------------------------------------------------------- | ----------: | ------------------: | ------------------------------------------ | ---------: |
| `specification/management/resource-manager/Microsoft.Management/ManagementGroups` |           0 |                   1 | -1 Source-only/unpaired TypeSpec findings  |         -1 |
| `specification/network/resource-manager/Microsoft.Network/Network/Network`        |           9 |                   1 | +8 Repeated Swagger input/file occurrences |         +8 |
| `specification/postgresql/resource-manager/Microsoft.DBforPostgreSQL/PostgreSql`  |           0 |                   1 | -1 Source-only/unpaired TypeSpec findings  |         -1 |
| `specification/resources/resource-manager/Microsoft.Authorization/policy`         |           0 |                   1 | -1 Source-only/unpaired TypeSpec findings  |         -1 |
| `specification/search/resource-manager/Microsoft.Search/Search`                   |           0 |                   3 | -3 Source-only/unpaired TypeSpec findings  |         -3 |

## Same-check relations

87 original keys reach 87 distinct
warnings in 87 proven relation components.
Connected grouping preserves actual edges; it does not invent cross-pairs or merge
distinct original checks or raw warnings.

| Project                                                                                                    | Original checks | TypeSpec checks | Matched original keys | Distinct matched warnings |
| ---------------------------------------------------------------------------------------------------------- | --------------: | --------------: | --------------------: | ------------------------: |
| `specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement`                       |               3 |               3 |                     3 |                         3 |
| `specification/applicationinsights/resource-manager/Microsoft.Insights/ApplicationInsights/AnalyticsItems` |               1 |               1 |                     1 |                         1 |
| `specification/applicationinsights/resource-manager/Microsoft.Insights/ApplicationInsights/ComponentAPIs`  |               2 |               2 |                     2 |                         2 |
| `specification/authorization/resource-manager/Microsoft.Authorization/Authorization/RoleAssignment`        |               1 |               1 |                     1 |                         1 |
| `specification/automation/resource-manager/Microsoft.Automation/Automation`                                |               2 |               2 |                     2 |                         2 |
| `specification/dns/resource-manager/Microsoft.Network/Dns`                                                 |               1 |               1 |                     1 |                         1 |
| `specification/domainregistration/resource-manager/Microsoft.DomainRegistration/DomainRegistration`        |               1 |               1 |                     1 |                         1 |
| `specification/eventgrid/resource-manager/Microsoft.EventGrid/EventGrid`                                   |               1 |               1 |                     1 |                         1 |
| `specification/hdinsight/resource-manager/Microsoft.HDInsight/HDInsight`                                   |               3 |               3 |                     3 |                         3 |
| `specification/horizondb/resource-manager/Microsoft.HorizonDb/HorizonDb`                                   |               2 |               2 |                     2 |                         2 |
| `specification/management/resource-manager/Microsoft.Management/ManagementGroups`                          |               0 |               1 |                     0 |                         0 |
| `specification/monitor/resource-manager/Microsoft.Insights/Insights/ServiceDiagnosticsSettingsApi`         |               1 |               1 |                     1 |                         1 |
| `specification/network/resource-manager/Microsoft.Network/Network/Network`                                 |               1 |               1 |                     1 |                         1 |
| `specification/operationalinsights/resource-manager/Microsoft.OperationalInsights/OperationalInsights`     |               1 |               1 |                     1 |                         1 |
| `specification/postgresql/resource-manager/Microsoft.DBforPostgreSQL/PostgreSql`                           |               0 |               1 |                     0 |                         0 |
| `specification/privatedns/resource-manager/Microsoft.Network/PrivateDns`                                   |               1 |               1 |                     1 |                         1 |
| `specification/recoveryservices/resource-manager/Microsoft.RecoveryServices/RecoveryServices`              |               1 |               1 |                     1 |                         1 |
| `specification/recoveryservicesbackup/resource-manager/Microsoft.RecoveryServices/RecoveryServicesBackup`  |               3 |               3 |                     3 |                         3 |
| `specification/resources/resource-manager/Microsoft.Authorization/policy`                                  |               0 |               1 |                     0 |                         0 |
| `specification/resources/resource-manager/Microsoft.Resources/resources`                                   |               5 |               5 |                     5 |                         5 |
| `specification/search/resource-manager/Microsoft.Search/Search`                                            |               0 |               3 |                     0 |                         0 |
| `specification/security/resource-manager/Microsoft.Security/Security/SensitivitySettingsAPI`               |               1 |               1 |                     1 |                         1 |
| `specification/securityinsights/resource-manager/Microsoft.SecurityInsights/SecurityInsights`              |               1 |               1 |                     1 |                         1 |
| `specification/solutions/resource-manager/Microsoft.Solutions/Solutions`                                   |               2 |               2 |                     2 |                         2 |
| `specification/sql/resource-manager/Microsoft.Sql/SQL`                                                     |               3 |               3 |                     3 |                         3 |
| `specification/trafficmanager/resource-manager/Microsoft.Network/TrafficManager`                           |               1 |               1 |                     1 |                         1 |
| `specification/web/resource-manager/Microsoft.Web/AppService`                                              |              49 |              49 |                    49 |                        49 |

## One-sided causes

The ledger below accounts for every unpaired original/source check. Actual related
status-owner observations are not exact literal-marker pairs. Source-only validity
is separate from selected-version correspondence.

### Project: `specification/management/resource-manager/Microsoft.Management/ManagementGroups`

#### Case 1: Outside comparison scope

**Cause:** Source declaration is absent from the complete selected service/version operation inventory.

**Source warning:** `308:@azure-tools/typespec-azure-resource-manager/use-resource-path-for-put:0`.

**TypeSpec source**

```typespec
  Azure.ResourceManager.ArmResponse<Microsoft.Management.SubscriptionUnderManagementGroup>,
  Azure.ResourceManager.CommonTypes.ErrorResponse
>;

/**
 * Associates existing subscription with the management group.
 *
 */
@put
op putSubscriptionCustomized is Azure.ResourceManager.Legacy.CreateOperation<
  Azure.ResourceManager.Extension.ExtensionProviderNamespace<SubscriptionUnderManagementGroup> & {
    /**
     * The management group ID.
     */
    @path
```

**Actual metadata / retained selected response witness**

```json
{
  "sourceStatusCodes": [200, "*"],
  "completeSelectedInventory": [],
  "retainedWireWitnesses": []
}
```

| Retained wire section/path | Method | Response codes |
| -------------------------- | ------ | -------------- |

**Coverage status:** independently valid source check; selected comparison scope is recorded separately.

**Gap analysis and decision:** retain the source policy and exact selected/SDK/emission limit. No code change or additional recall is inferred from an unmatched source warning.

### Project: `specification/postgresql/resource-manager/Microsoft.DBforPostgreSQL/PostgreSql`

#### Case 2: Outside comparison scope

**Cause:** Source declaration is absent from the complete selected service/version operation inventory.

**Source warning:** `378:@azure-tools/typespec-azure-resource-manager/use-resource-path-for-put:0`.

**TypeSpec source**

```typespec
  get is ArmResourceRead<DbAgent>;

  #suppress "@azure-tools/typespec-azure-resource-manager/arm-put-operation-response-codes" "The implemented service contract returns HTTP 202 for every database agent write."
  #suppress "@azure-tools/typespec-azure-resource-manager/no-response-body" "The implemented service contract returns the in-progress database agent resource in the HTTP 202 response body."
  #suppress "@azure-tools/typespec-azure-core/no-openapi" "The service contract requires the DBAgent_CreateOrUpdate operation ID."
  @doc("Enables or disables the database agent for a flexible server.")
  @operationId("DBAgent_CreateOrUpdate")
  @Azure.Core.useFinalStateVia("azure-async-operation")
  @put
  createOrUpdate is Legacy.CreateOrReplaceAsync<
    DbAgent,
    Request = DbAgentForUpdate,
    Response = DbAgentAcceptedResponse
  >;
}
```

**Actual metadata / retained selected response witness**

```json
{
  "sourceStatusCodes": [202, "*"],
  "completeSelectedInventory": [],
  "retainedWireWitnesses": []
}
```

| Retained wire section/path | Method | Response codes |
| -------------------------- | ------ | -------------- |

**Coverage status:** independently valid source check; selected comparison scope is recorded separately.

**Gap analysis and decision:** retain the source policy and exact selected/SDK/emission limit. No code change or additional recall is inferred from an unmatched source warning.

### Project: `specification/resources/resource-manager/Microsoft.Authorization/policy`

#### Case 3: Outside comparison scope

**Cause:** Authored client/SDK endpoint is absent from every retained Swagger operation; selected HTTP presence does not establish emitted ownership.

**Source warning:** `410:@azure-tools/typespec-azure-resource-manager/use-resource-path-for-put:0`.

**TypeSpec source**

```typespec
   */
  #suppress "@azure-tools/typespec-azure-resource-manager/use-operation-decorator" "FIXME: review suppression and update justification"
  #suppress "@azure-tools/typespec-azure-resource-manager/use-api-version" "FIXME: review suppression and update justification"
  #suppress "@azure-tools/typespec-azure-resource-manager/use-interface" "For client"
  @summary("Creates or updates a policy assignment.")
  @scope("java,csharp,go,python")
  @clientLocation(PolicyAssignments)
  @put
  @route("/{+policyAssignmentId}")
  op createById(
    ...PolicyAssignmentIdParameter,

    /**
     * Parameters for policy assignment.
     */
```

**Actual metadata / retained selected response witness**

```json
{
  "sourceStatusCodes": [201, "*"],
  "completeSelectedInventory": [
    {
      "id": 1,
      "name": "Microsoft.Authorization.createById",
      "sourceFile": "client.tsp",
      "line": 48,
      "column": 6,
      "verb": "put",
      "path": "/{policyAssignmentId}",
      "responses": [
        {
          "statusCodes": 201,
          "variants": [
            {
              "bodyKind": "single",
              "bodyType": "Microsoft.Authorization.PolicyAssignment",
              "bodyTypeKind": "Model",
              "headers": []
            }
          ]
        },
        {
          "statusCodes": "*",
          "variants": [
            {
              "bodyKind": "single",
              "bodyType": "Azure.ResourceManager.CommonTypes.ErrorResponse",
              "bodyTypeKind": "Model",
              "headers": []
            }
          ]
        }
      ],
      "sourceInventoryId": 1,
      "richMetadataSelected": true
    }
  ],
  "retainedWireWitnesses": []
}
```

| Retained wire section/path | Method | Response codes |
| -------------------------- | ------ | -------------- |

**Coverage status:** independently valid source check; selected comparison scope is recorded separately.

**Gap analysis and decision:** retain the source policy and exact selected/SDK/emission limit. No code change or additional recall is inferred from an unmatched source warning.

### Project: `specification/search/resource-manager/Microsoft.Search/Search`

#### Case 4: Outside comparison scope

**Cause:** Source declaration is absent from the complete selected service/version operation inventory.

**Source warning:** `420:@azure-tools/typespec-azure-resource-manager/use-resource-path-for-put:0`.

**TypeSpec source**

```typespec
 * Creates or updates a search service in the given resource group. If the search service already exists, all properties will be updated with the given values.
 */
#suppress "@azure-tools/typespec-azure-resource-manager/use-operation-decorator" "FIXME: review suppression and update justification"
#suppress "@azure-tools/typespec-azure-resource-manager/use-api-version" "FIXME: review suppression and update justification"
#suppress "@azure-tools/typespec-azure-resource-manager/use-interface" "Client-only override, not an ARM resource operation."
#suppress "@azure-tools/typespec-azure-resource-manager/arm-resource-invalid-action-verb" "Client-only override: retains existing action verb."
@autoRoute
@put
@action("searchCreateOrUpdateCustomization")
op searchCreateOrUpdateCustomization(
  ...ApiVersionParameter,
  ...SubscriptionIdParameter,
  ...CommonTypes.ResourceGroupNameParameter,
  ...Azure.ResourceManager.Legacy.Provider,

```

**Actual metadata / retained selected response witness**

```json
{
  "sourceStatusCodes": [200, "*"],
  "completeSelectedInventory": [],
  "retainedWireWitnesses": []
}
```

| Retained wire section/path | Method | Response codes |
| -------------------------- | ------ | -------------- |

**Coverage status:** independently valid source check; selected comparison scope is recorded separately.

**Gap analysis and decision:** retain the source policy and exact selected/SDK/emission limit. No code change or additional recall is inferred from an unmatched source warning.

#### Case 5: Outside comparison scope

**Cause:** Source declaration is absent from the complete selected service/version operation inventory.

**Source warning:** `420:@azure-tools/typespec-azure-resource-manager/use-resource-path-for-put:1`.

**TypeSpec source**

```typespec

/**
 * Updates a private endpoint connection to the search service in the given resource group.
 */
#suppress "@azure-tools/typespec-azure-resource-manager/use-operation-decorator" "FIXME: review suppression and update justification"
#suppress "@azure-tools/typespec-azure-resource-manager/use-api-version" "FIXME: review suppression and update justification"
#suppress "@azure-tools/typespec-azure-resource-manager/use-interface" "Client-only override, not an ARM resource operation."
@autoRoute
@put
op privateEndpointConnectionsUpdateCustomization(
  ...ApiVersionParameter,
  ...SubscriptionIdParameter,
  ...CommonTypes.ResourceGroupNameParameter,
  ...Azure.ResourceManager.Legacy.Provider,

```

**Actual metadata / retained selected response witness**

```json
{
  "sourceStatusCodes": [200, "*"],
  "completeSelectedInventory": [],
  "retainedWireWitnesses": []
}
```

| Retained wire section/path | Method | Response codes |
| -------------------------- | ------ | -------------- |

**Coverage status:** independently valid source check; selected comparison scope is recorded separately.

**Gap analysis and decision:** retain the source policy and exact selected/SDK/emission limit. No code change or additional recall is inferred from an unmatched source warning.

#### Case 6: Outside comparison scope

**Cause:** Source declaration is absent from the complete selected service/version operation inventory.

**Source warning:** `420:@azure-tools/typespec-azure-resource-manager/use-resource-path-for-put:2`.

**TypeSpec source**

```typespec
 * Initiates the creation or update of a shared private link resource managed by the search service in the given resource group.
 */
#suppress "@azure-tools/typespec-azure-core/casing-style" "Client-only override: retains client method name."
#suppress "@azure-tools/typespec-azure-resource-manager/use-operation-decorator" "FIXME: review suppression and update justification"
#suppress "@azure-tools/typespec-azure-resource-manager/use-api-version" "FIXME: review suppression and update justification"
#suppress "@azure-tools/typespec-azure-resource-manager/use-interface" "Client-only override, not an ARM resource operation."
#suppress "@azure-tools/typespec-azure-resource-manager/lro-location-header" "Client-only override: retains async operation headers."
@autoRoute
@put
op SharedPrivateLinkResourcesCreateOrUpdateCustomization(
  ...ApiVersionParameter,
  ...SubscriptionIdParameter,
  ...CommonTypes.ResourceGroupNameParameter,
  ...Azure.ResourceManager.Legacy.Provider,

```

**Actual metadata / retained selected response witness**

```json
{
  "sourceStatusCodes": [200, 202, "*"],
  "completeSelectedInventory": [],
  "retainedWireWitnesses": []
}
```

| Retained wire section/path | Method | Response codes |
| -------------------------- | ------ | -------------- |

**Coverage status:** independently valid source check; selected comparison scope is recorded separately.

**Gap analysis and decision:** retain the source policy and exact selected/SDK/emission limit. No code change or additional recall is inferred from an unmatched source warning.

### Count-only overload/emission witness

Solutions `createOrUpdateById` declares `@sharedRoute` on the exact source URI
ending `?disambiguation_dummy`. Retained Swagger adds
`&_overload=createOrUpdateById`; AutoRest openapi.ts:3659-3672 appends that
operation-name discriminator when an x-ms-paths entry already exists.
Only this verified synthetic suffix is normalized. Network retains nine raw
input occurrences at one invalid sharedkey path and one source warning.

## Signed accounting

Raw equation: `95 - 93 = 2`.
Opposing per-project excesses: `+8 - 6`;
absolute sum `14`. Complete signed/absolute/relative
per-project rows, exclusions, original keys, raw warnings, matched endpoints and actual
relation components are in [the deterministic ledger](full-case-ledger.json).

## Semantic conclusion and remaining decisions

Observed counterpart coverage is quantified separately from full behavior equivalence.
No metadata/corpus/input gate remains missing. Required gaps and policy boundaries are
listed under the relevant behavior, not converted into blanket acceptance.
Other retained c162/71355/20261228 assessments keep their own source,
core, policy, raw totals and reviewer boundaries; they are not relabeled216 captures.
