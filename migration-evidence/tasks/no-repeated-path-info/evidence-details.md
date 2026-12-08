# Evidence Details: `no-repeated-path-info`

## 1. Additional TypeSpec detections

- `specification/confidentialledger/resource-manager/Microsoft.ConfidentialLedger/ConfidentialLedger`: `models.tsp:449` (`appName`) — Swagger flags `ledgerName` (`1`), TypeSpec flags both `ledgerName` and `appName` (`2`).
- `specification/cosmos-db/resource-manager/Microsoft.DocumentDB/DocumentDB`: `models.tsp:5908` (`jobName`) — `0` Swagger, `1` TypeSpec.

## 2. Full per-project comparison

| Project | Swagger raw | Swagger file-indep | TypeSpec raw | Diff (S - N) |
| --- | ---: | ---: | ---: | ---: |
| `specification/confidentialledger/resource-manager/Microsoft.ConfidentialLedger/ConfidentialLedger` | 1 | 1 | 2 | -1 |
| `specification/cosmos-db/resource-manager/Microsoft.DocumentDB/DocumentDB` | 0 | 0 | 1 | -1 |
| `specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement` | 3 | 3 | 3 | +0 |
| `specification/applicationinsights/resource-manager/Microsoft.Insights/ApplicationInsights/WorkbooksApi` | 1 | 1 | 1 | +0 |
| `specification/authorization/resource-manager/Microsoft.Authorization/Authorization/Authorization` | 3 | 3 | 3 | +0 |
| `specification/authorization/resource-manager/Microsoft.Authorization/Authorization/DenyAssignment` | 1 | 1 | 1 | +0 |
| `specification/authorization/resource-manager/Microsoft.Authorization/Authorization/RoleAssignment` | 1 | 1 | 1 | +0 |
| `specification/botservice/resource-manager/Microsoft.BotService/BotService` | 1 | 1 | 1 | +0 |
| `specification/cdn/resource-manager/Microsoft.Cdn/Cdn` | 9 | 9 | 9 | +0 |
| `specification/cost-management/resource-manager/Microsoft.CostManagement/CostManagement` | 2 | 2 | 2 | +0 |
| `specification/iothub/resource-manager/Microsoft.Devices/IoTHub` | 1 | 1 | 1 | +0 |
| `specification/liftrmongodb/resource-manager/MongoDB.Atlas/MongoDBAtlas` | 2 | 2 | 2 | +0 |
| `specification/marketplace/resource-manager/Microsoft.Marketplace/Marketplace` | 3 | 3 | 3 | +0 |
| `specification/notificationhubs/resource-manager/Microsoft.NotificationHubs/NotificationHubs` | 1 | 1 | 1 | +0 |
| `specification/operationalinsights/resource-manager/Microsoft.OperationalInsights/OperationalInsights` | 2 | 2 | 2 | +0 |
| `specification/paloaltonetworks/resource-manager/PaloAltoNetworks.Cloudngfw/Cloudngfw` | 3 | 3 | 3 | +0 |
| `specification/recoveryservicesbackup/resource-manager/Microsoft.RecoveryServices/RecoveryServicesBackup` | 2 | 2 | 2 | +0 |
| `specification/resources/resource-manager/Microsoft.Authorization/policy` | 1 | 1 | 1 | +0 |
| `specification/securityinsights/resource-manager/Microsoft.SecurityInsights/SecurityInsights` | 2 | 2 | 2 | +0 |
| `specification/sphere/resource-manager/Microsoft.AzureSphere/AzureSphere` | 1 | 1 | 1 | +0 |
| `specification/sql/resource-manager/Microsoft.Sql/SQL` | 10 | 10 | 10 | +0 |
| `specification/storage/resource-manager/Microsoft.Storage/Storage` | 1 | 1 | 1 | +0 |
| `specification/storagesync/resource-manager/Microsoft.StorageSync/StorageSync` | 1 | 1 | 1 | +0 |
| `specification/web/resource-manager/Microsoft.Web/AppService` | 7 | 7 | 7 | +0 |
