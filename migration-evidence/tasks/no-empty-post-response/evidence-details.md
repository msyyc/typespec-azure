# Evidence Details: `no-empty-post-response`

## 1. Swagger `PostResponseCodes` message breakdown

| Swagger message category | Raw count | Owning TypeSpec rule |
| --- | ---: | --- |
| `200 return code does not have a schema specified...` (sync + LRO POST) | 540 | `no-empty-post-response` (sync POST `200` slice: `82`); LRO POST `200` outside contract (`458` incl. multi-file emission) |
| `Long-running POST operations must initially return 202...` | 362 | `arm-post-operation-response-codes` |
| `202 response for a LRO POST operation must not have a response schema...` | 235 | `arm-post-operation-response-codes` |
| `Synchronous POST operations must have one of the following combinations...` | 34 | `arm-post-operation-response-codes` |
| `An async POST operation must set '"x-ms-long-running-operation" : true'` | 15 | `lro-missing-polling-metadata` / `arm-post-operation-response-codes` |
| `204 response for a Sync/LRO POST operation must not have a response schema...` | 1 | `arm-post-operation-response-codes` |

## 2. `200 without schema` sub-check (sync vs. LRO and multi-file emission)

`no-empty-post-response` fires `82` diagnostics in `35` projects, all of which are a strict subset of the `116` Swagger-firing projects (`0` TypeSpec-only projects).

## 3. Top differing projects (by `|Swagger - TypeSpec|`)

| Project | Swagger raw | Swagger file-indep | TypeSpec raw | Diff (S - N) |
| --- | ---: | ---: | ---: | ---: |
| `specification/network/resource-manager/Microsoft.Network/Network/Network` | 458 | 37 | 0 | +458 |
| `specification/web/resource-manager/Microsoft.Web/AppService` | 78 | 66 | 3 | +75 |
| `specification/recoveryservicessiterecovery/resource-manager/Microsoft.RecoveryServices/SiteRecovery` | 46 | 46 | 0 | +46 |
| `specification/compute/resource-manager/Microsoft.Compute/Compute/Compute` | 42 | 41 | 2 | +40 |
| `specification/sql/resource-manager/Microsoft.Sql/SQL` | 36 | 36 | 6 | +30 |
| `specification/networkcloud/resource-manager/Microsoft.NetworkCloud/NetworkCloud` | 27 | 27 | 0 | +27 |
| `specification/netapp/resource-manager/Microsoft.NetApp/NetApp` | 26 | 26 | 0 | +26 |
| `specification/devtestlabs/resource-manager/Microsoft.DevTestLab/DevTestLabs` | 25 | 25 | 1 | +24 |
| `specification/storagecache/resource-manager/Microsoft.StorageCache/StorageCache` | 25 | 16 | 2 | +23 |
| `specification/servicefabricmanagedclusters/resource-manager/Microsoft.ServiceFabric/ServiceFabricManagedClusters` | 18 | 18 | 2 | +16 |
| `specification/machinelearningservices/resource-manager/Microsoft.MachineLearningServices/MachineLearningServices` | 17 | 17 | 3 | +14 |
| `specification/cdn/resource-manager/Microsoft.Cdn/Cdn` | 12 | 12 | 0 | +12 |
| `specification/recoveryservicesbackup/resource-manager/Microsoft.RecoveryServices/RecoveryServicesBackup` | 12 | 12 | 0 | +12 |
| `specification/operationalinsights/resource-manager/Microsoft.OperationalInsights/OperationalInsights` | 11 | 11 | 0 | +11 |
| `specification/devcenter/resource-manager/Microsoft.DevCenter/DevCenter` | 10 | 10 | 0 | +10 |
| `specification/hdinsight/resource-manager/Microsoft.HDInsight/HDInsight` | 11 | 9 | 1 | +10 |
| `specification/cosmos-db/resource-manager/Microsoft.DocumentDB/DocumentDB` | 9 | 8 | 0 | +9 |
| `specification/datamigration/resource-manager/Microsoft.DataMigration/DataMigration` | 9 | 8 | 0 | +9 |
| `specification/edge/resource-manager/Microsoft.Edge/configurationmanager` | 9 | 9 | 0 | +9 |
| `specification/redisenterprise/resource-manager/Microsoft.Cache/RedisEnterprise` | 9 | 9 | 0 | +9 |
| `specification/azure-kusto/resource-manager/Microsoft.Kusto/Kusto` | 8 | 8 | 0 | +8 |
| `specification/datafactory/resource-manager/Microsoft.DataFactory/DataFactory` | 14 | 12 | 6 | +8 |
| `specification/databoxedge/resource-manager/Microsoft.DataBoxEdge/DataBoxEdge` | 7 | 7 | 0 | +7 |
| `specification/dataprotection/resource-manager/Microsoft.DataProtection/DataProtection` | 7 | 7 | 0 | +7 |
| `specification/storage/resource-manager/Microsoft.Storage/Storage` | 9 | 9 | 2 | +7 |
| `specification/chaos/resource-manager/Microsoft.Chaos/Chaos` | 6 | 6 | 0 | +6 |
| `specification/purestorage/resource-manager/PureStorage.Block/PureStorageBlock` | 6 | 6 | 0 | +6 |
| `specification/scvmm/resource-manager/Microsoft.ScVmm/ScVmm` | 6 | 6 | 0 | +6 |
| `specification/storagesync/resource-manager/Microsoft.StorageSync/StorageSync` | 8 | 8 | 2 | +6 |
| `specification/azurestackhci/resource-manager/Microsoft.AzureStackHCI/StackHCIVM` | 5 | 5 | 0 | +5 |
| `specification/containerservice/resource-manager/Microsoft.ContainerService/aks` | 5 | 4 | 0 | +5 |
| `specification/cost-management/resource-manager/Microsoft.CostManagement/CostManagement` | 6 | 6 | 1 | +5 |
| `specification/databasefleetmanager/resource-manager/Microsoft.DatabaseFleetManager/DatabaseFleetManager` | 5 | 5 | 0 | +5 |
| `specification/elastic/resource-manager/Microsoft.Elastic/Elastic` | 8 | 8 | 3 | +5 |
| `specification/mysql/resource-manager/Microsoft.DBforMySQL/FlexibleServers` | 5 | 5 | 0 | +5 |
| `specification/redis/resource-manager/Microsoft.Cache/Redis` | 5 | 3 | 0 | +5 |
| `specification/resources/resource-manager/Microsoft.Resources/deployments` | 5 | 5 | 0 | +5 |
| `specification/authorization/resource-manager/Microsoft.Authorization/Authorization/RoleManagementAlerts` | 4 | 2 | 0 | +4 |
| `specification/azurestackhci/resource-manager/Microsoft.AzureStackHCI/StackHCI` | 4 | 4 | 0 | +4 |
| `specification/compute/resource-manager/Microsoft.Compute/Bulkactions` | 4 | 4 | 0 | +4 |
