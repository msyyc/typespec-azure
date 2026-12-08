# Native TypeSpec coverage analysis

Validators: `OperationsApiResponseSchema`, `OperationsApiSchemaUsesCommonTypes`
Native rules: `@azure-tools/typespec-azure-resource-manager/use-standard-operations-response`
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
| Validator / native / overlap projects | 87 / 86 / 86 |
| Observed validator-project coverage | 98.85057471264368 |
| Validator raw / file-independent paths | 126 / 126 |
| Native raw / aligned / source targets | 86 / 86 / 86 |
| Native findings under project defaults | 0 |
| Validator excess / native excess | 40 / 0 |
| Raw validator excess / raw native excess (primary) | 40 / 0 |

## Member observations (not member-native coverage)

- OperationsApiResponseSchema: 38 raw observations; completeness not determined.
- OperationsApiSchemaUsesCommonTypes: 88 raw observations; completeness not determined.

## One-sided projects

- Validator only: `specification/recoveryservicessiterecovery/resource-manager/Microsoft.RecoveryServices/SiteRecovery`

## Unassessed projects


## Diagnostic outliers

| Project | Validator raw | Native aligned | Raw difference | Validator paths | Native targets | Location difference |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| specification/kubernetesconfiguration/resource-manager/Microsoft.KubernetesConfiguration/operations | 3 | 1 | 2 | 3 | 1 | 2 |
| specification/recoveryservicessiterecovery/resource-manager/Microsoft.RecoveryServices/SiteRecovery | 2 | 0 | 2 | 2 | 0 | 2 |
| specification/advisor/resource-manager/Microsoft.Advisor/Advisor | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/applicationinsights/resource-manager/Microsoft.Insights/ApplicationInsights/WorkBookOperations | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/attestation/resource-manager/Microsoft.Attestation/Attestation | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/automation/resource-manager/Microsoft.Automation/Automation | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/azure-kusto/resource-manager/Microsoft.Kusto/Kusto | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/botservice/resource-manager/Microsoft.BotService/BotService | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/consumption/resource-manager/Microsoft.Consumption/Consumption | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/containerinstance/resource-manager/Microsoft.ContainerInstance/ContainerInstance | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/containerservice/resource-manager/Microsoft.ContainerService/aks | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/cosmos-db/resource-manager/Microsoft.DocumentDB/DocumentDB | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/databricks/resource-manager/Microsoft.Databricks/Databricks | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/datafactory/resource-manager/Microsoft.DataFactory/DataFactory | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/deviceprovisioningservices/resource-manager/Microsoft.Devices/DeviceProvisioningServices | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/domainservices/resource-manager/Microsoft.AAD/DomainServices | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/guestconfiguration/resource-manager/Microsoft.GuestConfiguration/Assignments | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/hanaonazure/resource-manager/Microsoft.HanaOnAzure/HanaOnAzure | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/hdinsight/resource-manager/Microsoft.HDInsight/HDInsight | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/iothub/resource-manager/Microsoft.Devices/IoTHub | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/msi/resource-manager/Microsoft.ManagedIdentity/ManagedIdentity | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/mysql/resource-manager/Microsoft.DBforMySQL/FlexibleServers | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/netapp/resource-manager/Microsoft.NetApp/NetApp | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/network/resource-manager/Microsoft.Network/Network/Network | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/operationalinsights/resource-manager/Microsoft.OperationalInsights/OperationalInsights | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/powerbidedicated/resource-manager/Microsoft.PowerBIdedicated/PowerBIDedicated | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/quota/resource-manager/Microsoft.Quota/Quota | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/recoveryservices/resource-manager/Microsoft.RecoveryServices/RecoveryServices | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/recoveryservicesbackup/resource-manager/Microsoft.RecoveryServices/RecoveryServicesBackup | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/redhatopenshift/resource-manager/Microsoft.RedHatOpenShift/OpenShiftClusters | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/redis/resource-manager/Microsoft.Cache/Redis | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/resourcegraph/resource-manager/Microsoft.ResourceGraph/ResourceGraph/ResourceGraphApi | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/resourcehealth/resource-manager/Microsoft.ResourceHealth/ResourceHealth | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/sql/resource-manager/Microsoft.Sql/SQL | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/sqlvirtualmachine/resource-manager/Microsoft.SqlVirtualMachine/SqlVirtualMachine | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/storage/resource-manager/Microsoft.Storage/Storage | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/storagesync/resource-manager/Microsoft.StorageSync/StorageSync | 2 | 1 | 1 | 2 | 1 | 1 |
