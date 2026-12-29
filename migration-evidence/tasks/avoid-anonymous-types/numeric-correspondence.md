# Completed anonymous-rule correspondence

## Gap analysis and decision

**Coverage status:** Five common response groups, fourteen uncovered original
dictionary groups and forty-one additional valid source naming groups.

**Cause and evidence:** Response matches use actual concrete source bodies,
source-to-selected-operation relationships and same-version retained Swagger
nodes. Named parameter/property dictionaries do not satisfy the selected Core
unnamed-type predicate. Default-family source findings occur in projects with
zero original-rule observations.

**Analysis and proposed action:** Measure selected-Core recall while preserving
the dictionary gaps and related ARM/data-plane scope issue. No production fix
or policy retirement is inferred. The missing correspondence was completed
from saved data; no new corpus or Swagger generation was needed.

## Response correspondences

| Project                                                                              | Original target                                                                                                                                                                    | Source operation/body IDs | Swagger raw | TypeSpec raw |
| ------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------- | ----------: | -----------: |
| `specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement` | `POST /subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.ApiManagement/service/{serviceName}/gateways/{gatewayId}/listTrace / 200`             | `7636 / 7655`             |           1 |            1 |
| `specification/developerhub/resource-manager/Microsoft.DevHub/DeveloperHub`          | `POST /subscriptions/{subscriptionId}/providers/Microsoft.DevHub/locations/{location}/generatePreviewArtifacts / 200`                                                              | `0 / 17`                  |           1 |            1 |
| `specification/hdinsight/resource-manager/Microsoft.HDInsight/HDInsight`             | `GET /subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.HDInsight/clusters/{clusterName}/configurations/{configurationName} / 200`             | `733 / 726`               |           1 |            1 |
| `specification/network/resource-manager/Microsoft.Network/Network/Network`           | `POST /subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Network/virtualHubs/{hubName}/bgpConnections/{connectionName}/learnedRoutes / 200`    | `14943 / 14957`           |          10 |            1 |
| `specification/network/resource-manager/Microsoft.Network/Network/Network`           | `POST /subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Network/virtualHubs/{hubName}/bgpConnections/{connectionName}/advertisedRoutes / 200` | `14962 / 14957`           |          10 |            1 |

Each pair's source/selected operation, payload and actual schema are
retained in [numeric-correspondence.json](numeric-correspondence.json).
The five concrete Record bodies have unknown, string or PeerRoute-array
dictionary values matching their actual original response schemas.
The captured naming warnings establish unnamed concrete-body violations;
the original observations establish inline response-schema violations.
One concrete Network model supplies two distinct operation checks.

## Known uncovered original cases

| Original member           | Project                                                                                                            | JSON target                                                                                                                                                                                                                                         | Raw |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --: |
| `AvoidAnonymousParameter` | `specification/datafactory/resource-manager/Microsoft.DataFactory/DataFactory`                                     | `["paths", "/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.DataFactory/factories/{factoryName}/pipelines/{pipelineName}/createRun", "post", "parameters", "9", "schema"]`                                   |   1 |
| `AvoidAnonymousParameter` | `specification/developerhub/resource-manager/Microsoft.DevHub/DeveloperHub`                                        | `["paths", "/subscriptions/{subscriptionId}/providers/Microsoft.DevHub/templates/{templateName}/versions/{templateVersion}/generate", "post", "parameters", "4", "schema"]`                                                                         |   1 |
| `AvoidAnonymousParameter` | `specification/hdinsight/resource-manager/Microsoft.HDInsight/HDInsight`                                           | `["paths", "/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.HDInsight/clusters/{clusterName}/configurations/{configurationName}", "post", "parameters", "5", "schema"]`                                      |   1 |
| `AvoidAnonymousParameter` | `specification/machinelearningservices/resource-manager/Microsoft.MachineLearningServices/MachineLearningServices` | `["paths", "/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.MachineLearningServices/workspaces/{workspaceName}/inferencePools/{poolName}/endpoints/{endpointName}", "patch", "parameters", "6", "schema"]`   |   1 |
| `AvoidAnonymousParameter` | `specification/migrate/resource-manager/Microsoft.OffAzure/OffAzure`                                               | `["paths", "/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.OffAzure/masterSites/{siteName}/webAppSites/{webAppSiteName}/tomcatWebApplications/{webApplicationName}", "patch", "parameters", "6", "schema"]` |   1 |
| `AvoidAnonymousTypes`     | `specification/datafactory/resource-manager/Microsoft.DataFactory/DataFactory`                                     | `["definitions", "ExecuteSSISPackageActivityTypeProperties", "properties", "projectConnectionManagers", "additionalProperties"]`                                                                                                                    |   1 |
| `AvoidAnonymousTypes`     | `specification/datafactory/resource-manager/Microsoft.DataFactory/DataFactory`                                     | `["definitions", "ExecuteSSISPackageActivityTypeProperties", "properties", "packageConnectionManagers", "additionalProperties"]`                                                                                                                    |   1 |
| `AvoidAnonymousTypes`     | `specification/datamigration/resource-manager/Microsoft.DataMigration/DataMigration`                               | `["definitions", "NodeMonitoringData", "properties", "additionalProperties"]`                                                                                                                                                                       |   1 |
| `AvoidAnonymousTypes`     | `specification/hdinsight/resource-manager/Microsoft.HDInsight/HDInsight`                                           | `["definitions", "ClusterConfigurations", "properties", "configurations", "additionalProperties"]`                                                                                                                                                  |   1 |
| `AvoidAnonymousTypes`     | `specification/impact/resource-manager/Microsoft.Impact/Impact`                                                    | `["definitions", "WorkloadImpactProperties", "properties", "additionalProperties"]`                                                                                                                                                                 |   1 |
| `AvoidAnonymousTypes`     | `specification/network/resource-manager/Microsoft.Network/Network/Network`                                         | `["definitions", "AzureFirewallPropertiesFormat", "properties", "additionalProperties"]`                                                                                                                                                            |   1 |
| `AvoidAnonymousTypes`     | `specification/resources/resource-manager/Microsoft.Resources/deployments`                                         | `["definitions", "DeploymentProperties", "properties", "extensionConfigs", "additionalProperties"]`                                                                                                                                                 |   1 |
| `AvoidAnonymousTypes`     | `specification/securityinsights/resource-manager/Microsoft.SecurityInsights/SecurityInsights`                      | `["definitions", "RecommendationProperties", "properties", "additionalProperties"]`                                                                                                                                                                 |   1 |
| `AvoidAnonymousTypes`     | `specification/securityinsights/resource-manager/Microsoft.SecurityInsights/SecurityInsights`                      | `["definitions", "RecommendedSuggestion", "properties", "additionalProperties"]`                                                                                                                                                                    |   1 |

These are five request parameters and nine dictionary properties.
Source excerpts and original schemas remain in
[policy-evidence.md](policy-evidence.md#nested-dictionary-valued-properties)
and the [parameter member](members/AvoidAnonymousParameter/migration.md).
Related ARM checks remain supporting ownership, not measured Core coverage.

## Additional source naming cases

| Project                                                                                                                  | Source                                     | Check / semantic type |
| ------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------ | --------------------- |
| `specification/azureresiliencemanagement/resource-manager/Microsoft.AzureResilienceManagement/AzureResilienceManagement` | `models/drill/drill.models.tsp:744:23`     | `default / 3455`      |
| `specification/containerservice/resource-manager/Microsoft.ContainerService/aks`                                         | `CommonModels.tsp:2995:24`                 | `default / 2891`      |
| `specification/containerservice/resource-manager/Microsoft.ContainerService/aks`                                         | `CommonModels.tsp:3013:17`                 | `default / 2892`      |
| `specification/deviceprovisioningservices/resource-manager/Microsoft.Devices/DeviceProvisioningServices`                 | `models.tsp:49:13`                         | `default / 570`       |
| `specification/edge/resource-manager/Microsoft.Edge/configurationmanager`                                                | `SchemaVersion.tsp:25:10`                  | `default / 3826`      |
| `specification/edge/resource-manager/Microsoft.Edge/configurationmanager`                                                | `SolutionVersion.tsp:40:19`                | `default / 3827`      |
| `specification/edge/resource-manager/Microsoft.Edge/configurationmanager`                                                | `SolutionVersion.tsp:47:30`                | `default / 3828`      |
| `specification/edge/resource-manager/Microsoft.Edge/configurationmanager`                                                | `SolutionTemplateVersion.tsp:33:20`        | `default / 3829`      |
| `specification/edge/resource-manager/Microsoft.Edge/configurationmanager`                                                | `ConfigTemplateVersion.tsp:24:19`          | `default / 3830`      |
| `specification/edge/resource-manager/Microsoft.Edge/configurationmanager`                                                | `SolutionSchema.tsp:28:11`                 | `default / 3831`      |
| `specification/edge/resource-manager/Microsoft.Edge/configurationmanager`                                                | `ConfigTemplateSchema.tsp:28:11`           | `default / 3832`      |
| `specification/edge/resource-manager/Microsoft.Edge/configurations`                                                      | `DynamicConfigurationVersion.tsp:26:11`    | `default / 368`       |
| `specification/extendedlocation/resource-manager/Microsoft.ExtendedLocation/CustomLocations`                             | `client.tsp:158:5`                         | `default / 289`       |
| `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/ContainerClusters`                                   | `main.tsp:2603:19`                         | `default / 424`       |
| `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/SQLAdminInstances`                                   | `main.tsp:103:21`                          | `default / 278`       |
| `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/StorageBucket`                                       | `main.tsp:462:17`                          | `default / 199`       |
| `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/StorageBucket`                                       | `main.tsp:73:15`                           | `default / 200`       |
| `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/StorageBucket`                                       | `main.tsp:91:13`                           | `default / 201`       |
| `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/StorageBucket`                                       | `main.tsp:118:27`                          | `default / 202`       |
| `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/StorageBucket`                                       | `main.tsp:550:17`                          | `default / 203`       |
| `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/StorageBucket`                                       | `main.tsp:137:16`                          | `default / 204`       |
| `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/StorageBucket`                                       | `main.tsp:151:27`                          | `default / 205`       |
| `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/StorageBucket`                                       | `main.tsp:160:22`                          | `default / 206`       |
| `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/StorageBucket`                                       | `main.tsp:163:24`                          | `default / 207`       |
| `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/StorageBucket`                                       | `main.tsp:176:32`                          | `default / 208`       |
| `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/StorageBucket`                                       | `main.tsp:210:15`                          | `default / 209`       |
| `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/StorageBucket`                                       | `main.tsp:216:16`                          | `default / 210`       |
| `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/StorageBucket`                                       | `main.tsp:226:19`                          | `default / 211`       |
| `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/StorageBucket`                                       | `main.tsp:280:13`                          | `default / 212`       |
| `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/StorageBucket`                                       | `main.tsp:302:21`                          | `default / 213`       |
| `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/StorageBucket`                                       | `main.tsp:311:11`                          | `default / 214`       |
| `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/StorageBucket`                                       | `main.tsp:328:21`                          | `default / 215`       |
| `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/StorageBucket`                                       | `main.tsp:358:22`                          | `default / 216`       |
| `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/StorageBucket`                                       | `main.tsp:385:16`                          | `default / 217`       |
| `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/StorageBucket`                                       | `main.tsp:394:13`                          | `default / 218`       |
| `specification/guestconfiguration/resource-manager/Microsoft.GuestConfiguration/Assignments`                             | `models.tsp:21:11`                         | `default / 460`       |
| `specification/liftrcommvault/Commvault.ContentStore.Management`                                                         | `main.tsp:898:16`                          | `default / 767`       |
| `specification/onlineexperimentation/resource-manager/Microsoft.OnlineExperimentation/OnlineExperimentation`             | `OnlineExperimentationWorkspace.tsp:51:16` | `default / 276`       |
| `specification/powerbidedicated/resource-manager/Microsoft.PowerBIdedicated/PowerBIDedicated`                            | `models.tsp:576:13`                        | `default / 308`       |
| `specification/powerbidedicated/resource-manager/Microsoft.PowerBIdedicated/PowerBIDedicated`                            | `models.tsp:220:11`                        | `default / 309`       |
| `specification/storagemover/resource-manager/Microsoft.StorageMover/StorageMover`                                        | `models.tsp:816:21`                        | `default / 771`       |

Each of these source groups is independently valid. Its project has no
captured original-rule finding. This is a complete one-sided observation,
not a claim that every source type is unreachable or that Swagger should
adopt Core's broader source naming policy.

## Reconciliation and validation

- Original grouped population: `19 = 5 + 14`; TypeSpec: `46 = 5 + 41`.
- Raw: `37 = 23 + 14`; TypeSpec: `46 = 5 + 41`.
- Signed raw causes: `18 + 14 - 41 = -9`.
- Main recall: `5 / 19 = 26.32%`; types member: `5 / 14 = 35.71%`; parameters: `0 / 5 = 0%`.
- All 490 projects, including equal-count projects, remain in the original/native inventories.
- [Portable recount](numeric-correspondence.py) uses the retained complete inputs.
- [Seven focused identity regressions](test_numeric_correspondence.py) reject wrong versions,
  missing semantic relationships, ambiguous bodies and unrelated checks;
  they retain equal-count recovery and distinct shared-model operations.

Existing canonical source/artifact controls and complete capture/public
recovery retain their original identities. General projection parity,
data-plane behavior, unmeasured related owners and migration acceptance
remain outside this numerical claim.
