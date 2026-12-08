# Native TypeSpec coverage analysis

Validators: `XmsClientName`
Native rules: `@azure-tools/typespec-client-generator-core/no-unnecessary-client-name`
Scope: `source`; partial: false.

**This is observed coverage, not an automatic equivalence decision.**
Primary counting unit: sum of raw member validator occurrences versus aligned native diagnostics, counted once.
Member-native attribution is unavailable. Test every member's semantics, including members with no observations.
Cross-validator overlap is not normalized. Equal source locations do not establish one actionable grouped violation.
JSON paths and source locations are different identity domains. One-sided projects and outliers require investigation.
Source diagnostics include all declared versions; Swagger uses the latest emitted API version.

| Measure | Value |
| --- | ---: |
| Selected / assessable projects | 490 / 490 |
| Unassessed projects | 0 |
| Validator / native / overlap projects | 0 / 28 / 0 |
| Observed validator-project coverage | N/A |
| Validator raw / file-independent paths | 0 / 0 |
| Native raw / aligned / source targets | 118 / 118 / 118 |
| Native findings under project defaults | 0 |
| Validator excess / native excess | 0 / 118 |
| Raw validator excess / raw native excess (primary) | 0 / 118 |

## Member observations (not member-native coverage)

- XmsClientName: 0 raw observations; completeness not determined.

## One-sided projects

- Native only: `specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement`
- Native only: `specification/automation/resource-manager/Microsoft.Automation/Automation`
- Native only: `specification/azure-kusto/resource-manager/Microsoft.Kusto/Kusto`
- Native only: `specification/azurearcdata/resource-manager/Microsoft.AzureArcData/AzureArcData`
- Native only: `specification/azurestackhci/resource-manager/Microsoft.AzureStackHCI/StackHCI`
- Native only: `specification/chaos/resource-manager/Microsoft.Chaos/Chaos`
- Native only: `specification/cognitiveservices/resource-manager/Microsoft.CognitiveServices/CognitiveServices`
- Native only: `specification/computeschedule/resource-manager/Microsoft.ComputeSchedule/ComputeSchedule`
- Native only: `specification/containerregistry/resource-manager/Microsoft.ContainerRegistry/Registry`
- Native only: `specification/datamigration/resource-manager/Microsoft.DataMigration/DataMigration`
- Native only: `specification/devcenter/resource-manager/Microsoft.DevCenter/DevCenter`
- Native only: `specification/dns/resource-manager/Microsoft.Network/Dns`
- Native only: `specification/iotoperations/resource-manager/Microsoft.IoTOperations/IoTOperations`
- Native only: `specification/machinelearningservices/resource-manager/Microsoft.MachineLearningServices/MachineLearningServices`
- Native only: `specification/managednetworkfabric/resource-manager/Microsoft.ManagedNetworkFabric/ManagedNetworkFabric`
- Native only: `specification/maps/resource-manager/Microsoft.Maps/Maps`
- Native only: `specification/migrate/resource-manager/Microsoft.Migrate/ContainerAppsAssessments`
- Native only: `specification/mongocluster/resource-manager/Microsoft.DocumentDB/MongoCluster`
- Native only: `specification/network/resource-manager/Microsoft.Network/Network/Network`
- Native only: `specification/paloaltonetworks/resource-manager/PaloAltoNetworks.Cloudngfw/Cloudngfw`
- Native only: `specification/recoveryservicessiterecovery/resource-manager/Microsoft.RecoveryServices/SiteRecovery`
- Native only: `specification/resourceconnector/resource-manager/Microsoft.ResourceConnector/ResourceConnector`
- Native only: `specification/resourcehealth/resource-manager/Microsoft.ResourceHealth/ResourceHealth`
- Native only: `specification/securityinsights/resource-manager/Microsoft.SecurityInsights/SecurityInsights`
- Native only: `specification/storagecache/resource-manager/Microsoft.StorageCache/StorageCache`
- Native only: `specification/storagesync/resource-manager/Microsoft.StorageSync/StorageSync`
- Native only: `specification/web/resource-manager/Microsoft.Web/AppService`
- Native only: `specification/workloads/resource-manager/Microsoft.Workloads/SAPVirtualInstance`

## Unassessed projects


## Diagnostic outliers

| Project | Validator raw | Native aligned | Raw difference | Validator paths | Native targets | Location difference |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| specification/paloaltonetworks/resource-manager/PaloAltoNetworks.Cloudngfw/Cloudngfw | 0 | 36 | -36 | 0 | 36 | -36 |
| specification/azurearcdata/resource-manager/Microsoft.AzureArcData/AzureArcData | 0 | 13 | -13 | 0 | 13 | -13 |
| specification/managednetworkfabric/resource-manager/Microsoft.ManagedNetworkFabric/ManagedNetworkFabric | 0 | 13 | -13 | 0 | 13 | -13 |
| specification/datamigration/resource-manager/Microsoft.DataMigration/DataMigration | 0 | 12 | -12 | 0 | 12 | -12 |
| specification/maps/resource-manager/Microsoft.Maps/Maps | 0 | 6 | -6 | 0 | 6 | -6 |
| specification/machinelearningservices/resource-manager/Microsoft.MachineLearningServices/MachineLearningServices | 0 | 5 | -5 | 0 | 5 | -5 |
| specification/migrate/resource-manager/Microsoft.Migrate/ContainerAppsAssessments | 0 | 5 | -5 | 0 | 5 | -5 |
| specification/devcenter/resource-manager/Microsoft.DevCenter/DevCenter | 0 | 4 | -4 | 0 | 4 | -4 |
| specification/resourcehealth/resource-manager/Microsoft.ResourceHealth/ResourceHealth | 0 | 3 | -3 | 0 | 3 | -3 |
| specification/storagecache/resource-manager/Microsoft.StorageCache/StorageCache | 0 | 2 | -2 | 0 | 2 | -2 |
| specification/storagesync/resource-manager/Microsoft.StorageSync/StorageSync | 0 | 2 | -2 | 0 | 2 | -2 |
| specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement | 0 | 1 | -1 | 0 | 1 | -1 |
| specification/automation/resource-manager/Microsoft.Automation/Automation | 0 | 1 | -1 | 0 | 1 | -1 |
| specification/azure-kusto/resource-manager/Microsoft.Kusto/Kusto | 0 | 1 | -1 | 0 | 1 | -1 |
| specification/azurestackhci/resource-manager/Microsoft.AzureStackHCI/StackHCI | 0 | 1 | -1 | 0 | 1 | -1 |
| specification/chaos/resource-manager/Microsoft.Chaos/Chaos | 0 | 1 | -1 | 0 | 1 | -1 |
| specification/cognitiveservices/resource-manager/Microsoft.CognitiveServices/CognitiveServices | 0 | 1 | -1 | 0 | 1 | -1 |
| specification/computeschedule/resource-manager/Microsoft.ComputeSchedule/ComputeSchedule | 0 | 1 | -1 | 0 | 1 | -1 |
| specification/containerregistry/resource-manager/Microsoft.ContainerRegistry/Registry | 0 | 1 | -1 | 0 | 1 | -1 |
| specification/dns/resource-manager/Microsoft.Network/Dns | 0 | 1 | -1 | 0 | 1 | -1 |
| specification/iotoperations/resource-manager/Microsoft.IoTOperations/IoTOperations | 0 | 1 | -1 | 0 | 1 | -1 |
| specification/mongocluster/resource-manager/Microsoft.DocumentDB/MongoCluster | 0 | 1 | -1 | 0 | 1 | -1 |
| specification/network/resource-manager/Microsoft.Network/Network/Network | 0 | 1 | -1 | 0 | 1 | -1 |
| specification/recoveryservicessiterecovery/resource-manager/Microsoft.RecoveryServices/SiteRecovery | 0 | 1 | -1 | 0 | 1 | -1 |
| specification/resourceconnector/resource-manager/Microsoft.ResourceConnector/ResourceConnector | 0 | 1 | -1 | 0 | 1 | -1 |
| specification/securityinsights/resource-manager/Microsoft.SecurityInsights/SecurityInsights | 0 | 1 | -1 | 0 | 1 | -1 |
| specification/web/resource-manager/Microsoft.Web/AppService | 0 | 1 | -1 | 0 | 1 | -1 |
| specification/workloads/resource-manager/Microsoft.Workloads/SAPVirtualInstance | 0 | 1 | -1 | 0 | 1 | -1 |
