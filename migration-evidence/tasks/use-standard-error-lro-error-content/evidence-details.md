# Evidence Details: `use-standard-error` (`LroErrorContent`)

## 1. Multi-file Swagger emission

- `specification/network/resource-manager/Microsoft.Network/Network/Network`: `3513` raw `LroErrorContent` diagnostics collapse to `334` file-independent `(path, verb, response)` entries (`+3179` multi-file duplicates).
- Total across all 58 Swagger-firing projects: `4178` raw vs. `993` file-independent (`+3179` multi-file duplicates).

## 2. Broader native scope (all ARM operations)

- `use-standard-error` emits `5119` diagnostics (`4669` custom error payload + `450` `missingErrorResponse`) across `143` projects, covering both `LroErrorContent` (LRO operations) and `DefaultErrorResponseSchema` (all ARM operations).

## 3. `deploymentStacks` Swagger-only case

- `specification/resources/resource-manager/Microsoft.Resources/deploymentStacks`: `3` `LroErrorContent` diagnostics on `POST .../deploymentStacks/{deploymentStackName}/validate` `400` responses.

## 4. Top differing projects (by `|Swagger - TypeSpec|`)

| Project | Swagger raw | Swagger file-indep | TypeSpec raw | Diff (S - N) |
| --- | ---: | ---: | ---: | ---: |
| `specification/network/resource-manager/Microsoft.Network/Network/Network` | 3513 | 334 | 832 | +2681 |
| `specification/web/resource-manager/Microsoft.Web/AppService` | 72 | 72 | 831 | -759 |
| `specification/securityinsights/resource-manager/Microsoft.SecurityInsights/SecurityInsights` | 0 | 0 | 143 | -143 |
| `specification/recoveryservicessiterecovery/resource-manager/Microsoft.RecoveryServices/SiteRecovery` | 0 | 0 | 137 | -137 |
| `specification/databoxedge/resource-manager/Microsoft.DataBoxEdge/DataBoxEdge` | 33 | 33 | 148 | -115 |
| `specification/compute/resource-manager/Microsoft.Compute/Compute/Compute` | 88 | 88 | 196 | -108 |
| `specification/app/resource-manager/Microsoft.App/ContainerApps` | 10 | 10 | 105 | -95 |
| `specification/storage/resource-manager/Microsoft.Storage/Storage` | 11 | 11 | 105 | -94 |
| `specification/datafactory/resource-manager/Microsoft.DataFactory/DataFactory` | 9 | 9 | 101 | -92 |
| `specification/cosmos-db/resource-manager/Microsoft.DocumentDB/DocumentDB` | 42 | 42 | 119 | -77 |
| `specification/policyinsights/resource-manager/Microsoft.PolicyInsights/PolicyInsights/PolicyInsightsApi` | 5 | 5 | 74 | -69 |
| `specification/eventhub/resource-manager/Microsoft.EventHub/Eventhub` | 8 | 8 | 76 | -68 |
| `specification/dataprotection/resource-manager/Microsoft.DataProtection/DataProtection` | 17 | 17 | 84 | -67 |
| `specification/servicebus/resource-manager/Microsoft.ServiceBus/ServiceBus` | 5 | 5 | 69 | -64 |
| `specification/cost-management/resource-manager/Microsoft.CostManagement/CostManagement` | 8 | 8 | 69 | -61 |
| `specification/recoveryservicesbackup/resource-manager/Microsoft.RecoveryServices/RecoveryServicesBackup` | 0 | 0 | 56 | -56 |
| `specification/authorization/resource-manager/Microsoft.Authorization/Authorization/AccessReview` | 0 | 0 | 53 | -53 |
| `specification/search/resource-manager/Microsoft.Search/Search` | 5 | 5 | 53 | -48 |
| `specification/keyvault/resource-manager/Microsoft.KeyVault/KeyVault` | 8 | 8 | 54 | -46 |
| `specification/marketplace/resource-manager/Microsoft.Marketplace/Marketplace` | 0 | 0 | 44 | -44 |
| `specification/batch/resource-manager/Microsoft.Batch/Batch` | 5 | 5 | 46 | -41 |
| `specification/confluent/resource-manager/Microsoft.Confluent/Confluent` | 2 | 2 | 39 | -37 |
| `specification/guestconfiguration/resource-manager/Microsoft.GuestConfiguration/Assignments` | 0 | 0 | 36 | -36 |
| `specification/maintenance/resource-manager/Microsoft.Maintenance/Maintenance` | 0 | 0 | 36 | -36 |
| `specification/containerinstance/resource-manager/Microsoft.ContainerInstance/ContainerInstance` | 11 | 11 | 46 | -35 |
| `specification/botservice/resource-manager/Microsoft.BotService/BotService` | 0 | 0 | 34 | -34 |
| `specification/datamigration/resource-manager/Microsoft.DataMigration/DataMigration` | 5 | 5 | 39 | -34 |
| `specification/hdinsight/resource-manager/Microsoft.HDInsight/HDInsight` | 22 | 22 | 56 | -34 |
| `specification/iothub/resource-manager/Microsoft.Devices/IoTHub` | 6 | 6 | 40 | -34 |
| `specification/compute/resource-manager/Microsoft.Compute/Compute/ComputeGallery` | 32 | 32 | 63 | -31 |
| `specification/deviceprovisioningservices/resource-manager/Microsoft.Devices/DeviceProvisioningServices` | 4 | 4 | 32 | -28 |
| `specification/applicationinsights/resource-manager/Microsoft.Insights/ApplicationInsights/ComponentAPIs` | 0 | 0 | 27 | -27 |
| `specification/authorization/resource-manager/Microsoft.Authorization/Authorization/Authorization` | 0 | 0 | 27 | -27 |
| `specification/elastic/resource-manager/Microsoft.Elastic/Elastic` | 8 | 8 | 35 | -27 |
| `specification/security/resource-manager/Microsoft.Security/Security/SecuritySolutionsAPI` | 1 | 1 | 28 | -27 |
| `specification/resourcehealth/resource-manager/Microsoft.ResourceHealth/ResourceHealth` | 0 | 0 | 26 | -26 |
| `specification/resources/resource-manager/Microsoft.Resources/deployments` | 24 | 24 | 50 | -26 |
| `specification/healthcareapis/resource-manager/Microsoft.HealthcareApis/HealthcareApis` | 21 | 21 | 46 | -25 |
| `specification/storagesync/resource-manager/Microsoft.StorageSync/StorageSync` | 20 | 20 | 45 | -25 |
| `specification/resources/resource-manager/Microsoft.Resources/resources` | 13 | 13 | 37 | -24 |
