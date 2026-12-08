# Evidence Details: `use-resource-path-for-put`

## 1. `Network` multi-file Swagger emission

- `specification/network/resource-manager/Microsoft.Network/Network/Network`: `9` raw Swagger diagnostics across `9` emitted Swagger files for the single path `/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Network/connections/{virtualNetworkGatewayConnectionName}/sharedkey`, matching `1` TypeSpec diagnostic.

## 2. Native-only projects

- `Microsoft.Search/Search`: `3` diagnostics
- `Microsoft.Management/ManagementGroups`: `1` diagnostic (`/{extensionProvider}/{groupId}/{subscriptionId}`)
- `Microsoft.DBforPostgreSQL/PostgreSql`: `1` diagnostic
- `Microsoft.Authorization/policy`: `1` diagnostic (`/{policyAssignmentId}`)

## 3. Full per-project comparison

| Project | Swagger raw | Swagger file-indep | TypeSpec raw | Diff (S - N) |
| --- | ---: | ---: | ---: | ---: |
| `specification/network/resource-manager/Microsoft.Network/Network/Network` | 9 | 1 | 1 | +8 |
| `specification/search/resource-manager/Microsoft.Search/Search` | 0 | 0 | 3 | -3 |
| `specification/management/resource-manager/Microsoft.Management/ManagementGroups` | 0 | 0 | 1 | -1 |
| `specification/postgresql/resource-manager/Microsoft.DBforPostgreSQL/PostgreSql` | 0 | 0 | 1 | -1 |
| `specification/resources/resource-manager/Microsoft.Authorization/policy` | 0 | 0 | 1 | -1 |
| `specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement` | 3 | 3 | 3 | +0 |
| `specification/applicationinsights/resource-manager/Microsoft.Insights/ApplicationInsights/AnalyticsItems` | 1 | 1 | 1 | +0 |
| `specification/applicationinsights/resource-manager/Microsoft.Insights/ApplicationInsights/ComponentAPIs` | 2 | 2 | 2 | +0 |
| `specification/authorization/resource-manager/Microsoft.Authorization/Authorization/RoleAssignment` | 1 | 1 | 1 | +0 |
| `specification/automation/resource-manager/Microsoft.Automation/Automation` | 2 | 2 | 2 | +0 |
| `specification/dns/resource-manager/Microsoft.Network/Dns` | 1 | 1 | 1 | +0 |
| `specification/domainregistration/resource-manager/Microsoft.DomainRegistration/DomainRegistration` | 1 | 1 | 1 | +0 |
| `specification/eventgrid/resource-manager/Microsoft.EventGrid/EventGrid` | 1 | 1 | 1 | +0 |
| `specification/hdinsight/resource-manager/Microsoft.HDInsight/HDInsight` | 3 | 3 | 3 | +0 |
| `specification/horizondb/resource-manager/Microsoft.HorizonDb/HorizonDb` | 2 | 2 | 2 | +0 |
| `specification/monitor/resource-manager/Microsoft.Insights/Insights/ServiceDiagnosticsSettingsApi` | 1 | 1 | 1 | +0 |
| `specification/operationalinsights/resource-manager/Microsoft.OperationalInsights/OperationalInsights` | 1 | 1 | 1 | +0 |
| `specification/privatedns/resource-manager/Microsoft.Network/PrivateDns` | 1 | 1 | 1 | +0 |
| `specification/recoveryservices/resource-manager/Microsoft.RecoveryServices/RecoveryServices` | 1 | 1 | 1 | +0 |
| `specification/recoveryservicesbackup/resource-manager/Microsoft.RecoveryServices/RecoveryServicesBackup` | 3 | 3 | 3 | +0 |
| `specification/resources/resource-manager/Microsoft.Resources/resources` | 5 | 5 | 5 | +0 |
| `specification/security/resource-manager/Microsoft.Security/Security/SensitivitySettingsAPI` | 1 | 1 | 1 | +0 |
| `specification/securityinsights/resource-manager/Microsoft.SecurityInsights/SecurityInsights` | 1 | 1 | 1 | +0 |
| `specification/solutions/resource-manager/Microsoft.Solutions/Solutions` | 2 | 2 | 2 | +0 |
| `specification/sql/resource-manager/Microsoft.Sql/SQL` | 3 | 3 | 3 | +0 |
| `specification/trafficmanager/resource-manager/Microsoft.Network/TrafficManager` | 1 | 1 | 1 | +0 |
| `specification/web/resource-manager/Microsoft.Web/AppService` | 49 | 49 | 49 | +0 |
