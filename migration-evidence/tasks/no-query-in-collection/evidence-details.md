# Evidence Details: `no-query-in-collection`

## Execution profile

- `QueryParametersInCollectionGet` is registered in `@microsoft.azure/openapi-validator-rulesets` (`azARM`) with `stagingOnly: true` and is therefore not executed in the production baseline `swagger-arm-20261117-6eeeaa99`.
- TypeSpec linter `@azure-tools/typespec-azure-resource-manager/no-query-in-collection` (at `216ccf8e69c96faa956791399edc4fe648bd70d9`, including [#6056](https://github.com/Azure/typespec-azure/pull/6056)) ran across all 490 ARM projects in `target-only` mode with pre-suppression observation: `2,221` configured + `0` suppressed = `2,221` diagnostics across `133` projects.

## Top firing projects

| Project | Swagger raw | Swagger file-indep | TypeSpec configured | TypeSpec suppressed | TypeSpec total | Diff (S - T) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `specification/billing/resource-manager/Microsoft.Billing/Billing` | 0 | 0 | 270 | 0 | 270 | -270 |
| `specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement` | 0 | 0 | 233 | 0 | 233 | -233 |
| `specification/machinelearningservices/resource-manager/Microsoft.MachineLearningServices/MachineLearningServices` | 0 | 0 | 178 | 0 | 178 | -178 |
| `specification/sql/resource-manager/Microsoft.Sql/SQL` | 0 | 0 | 128 | 0 | 128 | -128 |
| `specification/policyinsights/resource-manager/Microsoft.PolicyInsights/PolicyInsights/PolicyInsightsApi` | 0 | 0 | 126 | 0 | 126 | -126 |
| `specification/network/resource-manager/Microsoft.Network/Network/Network` | 0 | 0 | 81 | 0 | 81 | -81 |
| `specification/securityinsights/resource-manager/Microsoft.SecurityInsights/SecurityInsights` | 0 | 0 | 76 | 0 | 76 | -76 |
| `specification/devtestlabs/resource-manager/Microsoft.DevTestLab/DevTestLabs` | 0 | 0 | 66 | 0 | 66 | -66 |
| `specification/migrate/resource-manager/Microsoft.OffAzure/OffAzure` | 0 | 0 | 59 | 0 | 59 | -59 |
| `specification/desktopvirtualization/resource-manager/Microsoft.DesktopVirtualization/DesktopVirtualization` | 0 | 0 | 58 | 0 | 58 | -58 |
| `specification/alertsmanagement/resource-manager/Microsoft.AlertsManagement/AlertsManagement` | 0 | 0 | 47 | 0 | 47 | -47 |
| `specification/eventgrid/resource-manager/Microsoft.EventGrid/EventGrid` | 0 | 0 | 44 | 0 | 44 | -44 |
| `specification/web/resource-manager/Microsoft.Web/AppService` | 0 | 0 | 32 | 0 | 32 | -32 |
| `specification/cognitiveservices/resource-manager/Microsoft.CognitiveServices/CognitiveServices` | 0 | 0 | 30 | 0 | 30 | -30 |
| `specification/consumption/resource-manager/Microsoft.Consumption/Consumption` | 0 | 0 | 30 | 0 | 30 | -30 |
| `specification/cdn/resource-manager/Microsoft.Cdn/Cdn` | 0 | 0 | 29 | 0 | 29 | -29 |
| `specification/devcenter/resource-manager/Microsoft.DevCenter/DevCenter` | 0 | 0 | 29 | 0 | 29 | -29 |
| `specification/compute/resource-manager/Microsoft.Compute/Compute/Compute` | 0 | 0 | 28 | 0 | 28 | -28 |
| `specification/marketplacecatalog/resource-manager/Microsoft.Marketplace/Products` | 0 | 0 | 27 | 0 | 27 | -27 |
| `specification/monitor/resource-manager/Microsoft.Insights/Insights/MetricsApi` | 0 | 0 | 26 | 0 | 26 | -26 |
| `specification/oracle/resource-manager/Oracle.Database/OracleDatabase` | 0 | 0 | 22 | 0 | 22 | -22 |
| `specification/resources/resource-manager/Microsoft.Authorization/policy` | 0 | 0 | 20 | 0 | 20 | -20 |
| `specification/cosmos-db/resource-manager/Microsoft.DocumentDB/DocumentDB` | 0 | 0 | 19 | 0 | 19 | -19 |
| `specification/advisor/resource-manager/Microsoft.Advisor/Advisor` | 0 | 0 | 18 | 0 | 18 | -18 |
| `specification/edgeorder/resource-manager/Microsoft.EdgeOrder/EdgeOrder` | 0 | 0 | 18 | 0 | 18 | -18 |
| `specification/chaos/resource-manager/Microsoft.Chaos/Chaos` | 0 | 0 | 16 | 0 | 16 | -16 |
| `specification/dnsresolver/resource-manager/Microsoft.Network/DnsResolver` | 0 | 0 | 16 | 0 | 16 | -16 |
| `specification/kubernetesconfiguration/resource-manager/Microsoft.KubernetesConfiguration/extensionTypes` | 0 | 0 | 16 | 0 | 16 | -16 |
| `specification/cost-management/resource-manager/Microsoft.CostManagement/CostManagement` | 0 | 0 | 15 | 0 | 15 | -15 |
| `specification/databasefleetmanager/resource-manager/Microsoft.DatabaseFleetManager/DatabaseFleetManager` | 0 | 0 | 15 | 0 | 15 | -15 |
| `specification/peering/resource-manager/Microsoft.Peering/Peering` | 0 | 0 | 15 | 0 | 15 | -15 |
| `specification/marketplacecatalog/resource-manager/Microsoft.Marketplace/Skus` | 0 | 0 | 14 | 0 | 14 | -14 |
| `specification/automation/resource-manager/Microsoft.Automation/Automation` | 0 | 0 | 13 | 0 | 13 | -13 |
| `specification/storage/resource-manager/Microsoft.Storage/Storage` | 0 | 0 | 13 | 0 | 13 | -13 |
| `specification/migrate/resource-manager/Microsoft.Migrate/BusinessCases` | 0 | 0 | 12 | 0 | 12 | -12 |
| `specification/reservations/resource-manager/Microsoft.Capacity/Reservations/Reservations` | 0 | 0 | 12 | 0 | 12 | -12 |
| `specification/management/resource-manager/Microsoft.Management/ManagementGroups` | 0 | 0 | 11 | 0 | 11 | -11 |
| `specification/recoveryservicesdatareplication/resource-manager/Microsoft.DataReplication/DataReplication` | 0 | 0 | 11 | 0 | 11 | -11 |
| `specification/recoveryservicessiterecovery/resource-manager/Microsoft.RecoveryServices/SiteRecovery` | 0 | 0 | 11 | 0 | 11 | -11 |
| `specification/confluent/resource-manager/Microsoft.Confluent/Confluent` | 0 | 0 | 10 | 0 | 10 | -10 |
