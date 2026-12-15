# Evidence Details: `arm-common-types-version` (Post-PR #6000 Revert)

## Status on `main`

- PR [#5271](https://github.com/Azure/typespec-azure/pull/5271) added latest ARM common-types version enforcement.
- PR [#6000](https://github.com/Azure/typespec-azure/pull/6000) (*"Revert latest ARM common-types version requirement"*, 2026-11-06) reverted that check on `main`.
- At `216ccf8e69c96faa956791399edc4fe648bd70d9`, `arm-common-types-version` emits only `7` diagnostics (`6` configured + `1` suppressed) for missing `@armCommonTypesVersion` decorators, versus `66,020` raw (`42,286` file-independent) Swagger `LatestVersionOfCommonTypesMustBeUsed` occurrences across `396` projects.

## Top differing projects

| Project | Swagger raw | Swagger file-indep | TypeSpec configured | TypeSpec suppressed | TypeSpec total | Diff (S - T) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `specification/network/resource-manager/Microsoft.Network/Network/Network` | 23619 | 2432 | 0 | 0 | 0 | +23619 |
| `specification/sql/resource-manager/Microsoft.Sql/SQL` | 4837 | 2307 | 0 | 0 | 0 | +4837 |
| `specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement` | 2625 | 2625 | 0 | 0 | 0 | +2625 |
| `specification/web/resource-manager/Microsoft.Web/AppService` | 2232 | 2232 | 0 | 0 | 0 | +2232 |
| `specification/machinelearningservices/resource-manager/Microsoft.MachineLearningServices/MachineLearningServices` | 1233 | 1233 | 0 | 0 | 0 | +1233 |
| `specification/managednetworkfabric/resource-manager/Microsoft.ManagedNetworkFabric/ManagedNetworkFabric` | 955 | 955 | 0 | 0 | 0 | +955 |
| `specification/migrate/resource-manager/Microsoft.OffAzure/OffAzure` | 859 | 859 | 0 | 0 | 0 | +859 |
| `specification/cognitiveservices/resource-manager/Microsoft.CognitiveServices/CognitiveServices` | 839 | 839 | 0 | 0 | 0 | +839 |
| `specification/automation/resource-manager/Microsoft.Automation/Automation` | 713 | 713 | 0 | 0 | 0 | +713 |
| `specification/app/resource-manager/Microsoft.App/ContainerApps` | 639 | 639 | 0 | 0 | 0 | +639 |
| `specification/compute/resource-manager/Microsoft.Compute/Compute/Compute` | 637 | 637 | 0 | 0 | 0 | +637 |
| `specification/securityinsights/resource-manager/Microsoft.SecurityInsights/SecurityInsights` | 587 | 587 | 0 | 0 | 0 | +587 |
| `specification/edge/resource-manager/Microsoft.Edge/configurationmanager` | 572 | 572 | 0 | 0 | 0 | +572 |
| `specification/devcenter/resource-manager/Microsoft.DevCenter/DevCenter` | 550 | 550 | 0 | 0 | 0 | +550 |
| `specification/oracle/resource-manager/Oracle.Database/OracleDatabase` | 548 | 548 | 0 | 0 | 0 | +548 |
| `specification/devtestlabs/resource-manager/Microsoft.DevTestLab/DevTestLabs` | 544 | 544 | 0 | 0 | 0 | +544 |
| `specification/vmware/resource-manager/Microsoft.AVS/AVS` | 534 | 534 | 0 | 0 | 0 | +534 |
| `specification/recoveryservicessiterecovery/resource-manager/Microsoft.RecoveryServices/SiteRecovery` | 505 | 505 | 0 | 0 | 0 | +505 |
| `specification/storage/resource-manager/Microsoft.Storage/Storage` | 478 | 478 | 0 | 0 | 0 | +478 |
| `specification/deviceregistry/resource-manager/Microsoft.DeviceRegistry/DeviceRegistry` | 458 | 458 | 0 | 0 | 0 | +458 |
| `specification/billing/resource-manager/Microsoft.Billing/Billing` | 410 | 410 | 0 | 0 | 0 | +410 |
| `specification/azurestackhci/resource-manager/Microsoft.AzureStackHCI/StackHCIVM` | 393 | 393 | 0 | 0 | 0 | +393 |
| `specification/iotoperations/resource-manager/Microsoft.IoTOperations/IoTOperations` | 369 | 369 | 0 | 0 | 0 | +369 |
| `specification/recoveryservicesbackup/resource-manager/Microsoft.RecoveryServices/RecoveryServicesBackup` | 357 | 357 | 0 | 0 | 0 | +357 |
| `specification/paloaltonetworks/resource-manager/PaloAltoNetworks.Cloudngfw/Cloudngfw` | 355 | 355 | 0 | 0 | 0 | +355 |
| `specification/operationalinsights/resource-manager/Microsoft.OperationalInsights/OperationalInsights` | 351 | 351 | 0 | 0 | 0 | +351 |
| `specification/azure-kusto/resource-manager/Microsoft.Kusto/Kusto` | 341 | 341 | 0 | 0 | 0 | +341 |
| `specification/azurearcdata/resource-manager/Microsoft.AzureArcData/AzureArcData` | 322 | 322 | 0 | 0 | 0 | +322 |
| `specification/dataprotection/resource-manager/Microsoft.DataProtection/DataProtection` | 297 | 297 | 0 | 0 | 0 | +297 |
| `specification/mysql/resource-manager/Microsoft.DBforMySQL/FlexibleServers` | 288 | 288 | 0 | 0 | 0 | +288 |
| `specification/discovery/Discovery.Management` | 277 | 277 | 0 | 0 | 0 | +277 |
| `specification/purestorage/resource-manager/PureStorage.Block/PureStorageBlock` | 269 | 269 | 0 | 0 | 0 | +269 |
| `specification/datamigration/resource-manager/Microsoft.DataMigration/DataMigration` | 258 | 258 | 0 | 0 | 0 | +258 |
| `specification/iotoperationsmq/resource-manager/Microsoft.IoTOperationsMQ/IoTOperationsMQ` | 258 | 258 | 1 | 0 | 1 | +257 |
| `specification/servicefabricmanagedclusters/resource-manager/Microsoft.ServiceFabric/ServiceFabricManagedClusters` | 257 | 257 | 0 | 0 | 0 | +257 |
| `specification/databoxedge/resource-manager/Microsoft.DataBoxEdge/DataBoxEdge` | 248 | 248 | 0 | 0 | 0 | +248 |
| `specification/mission/resource-manager/Microsoft.Mission/Mission` | 248 | 248 | 0 | 0 | 0 | +248 |
| `specification/eventhub/resource-manager/Microsoft.EventHub/Eventhub` | 238 | 238 | 0 | 0 | 0 | +238 |
| `specification/apicenter/resource-manager/Microsoft.ApiCenter/ApiCenter` | 225 | 225 | 0 | 0 | 0 | +225 |
| `specification/storagecache/resource-manager/Microsoft.StorageCache/StorageCache` | 214 | 214 | 0 | 0 | 0 | +214 |
