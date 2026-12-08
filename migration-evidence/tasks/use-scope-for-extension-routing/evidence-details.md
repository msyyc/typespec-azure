# Evidence Details: `use-scope-for-extension-routing`

## 1. RPaaS audience boundary and project breakdown

`ExtensionResourcePathPattern` (`R4038`) is registered under `nativeRulesets.azCommon.rules` with `category: "RPaaSViolation"`. The shared production ARM Swagger baseline (`swagger-arm-20261117-6eeeaa99`) runs standard ARM validation and does not evaluate `RPaaSViolation` rules. Explicitly enabling `use-scope-for-extension-routing` across all 490 ARM projects produces `698` diagnostics in `46` projects.

## 2. Top projects with native diagnostics

| Project | Swagger raw | Swagger file-indep | TypeSpec raw | Diff (S - N) |
| --- | ---: | ---: | ---: | ---: |
| `specification/securityinsights/resource-manager/Microsoft.SecurityInsights/SecurityInsights` | 0 | 0 | 172 | -172 |
| `specification/azureresiliencemanagement/resource-manager/Microsoft.AzureResilienceManagement/AzureResilienceManagement` | 0 | 0 | 159 | -159 |
| `specification/quota/resource-manager/Microsoft.Quota/Quota` | 0 | 0 | 33 | -33 |
| `specification/resources/resource-manager/Microsoft.Authorization/policy` | 0 | 0 | 33 | -33 |
| `specification/policyinsights/resource-manager/Microsoft.PolicyInsights/PolicyInsights/PolicyInsightsApi` | 0 | 0 | 25 | -25 |
| `specification/cost-management/resource-manager/Microsoft.CostManagement/CostManagement` | 0 | 0 | 24 | -24 |
| `specification/guestconfiguration/resource-manager/Microsoft.GuestConfiguration/Assignments` | 0 | 0 | 24 | -24 |
| `specification/datamigration/resource-manager/Microsoft.DataMigration/DataMigration` | 0 | 0 | 23 | -23 |
| `specification/consumption/resource-manager/Microsoft.Consumption/Consumption` | 0 | 0 | 18 | -18 |
| `specification/maintenance/resource-manager/Microsoft.Maintenance/Maintenance` | 0 | 0 | 17 | -17 |
| `specification/education/resource-manager/Microsoft.Education/Education` | 0 | 0 | 16 | -16 |
| `specification/resources/resource-manager/Microsoft.Resources/deploymentStacks` | 0 | 0 | 11 | -11 |
| `specification/resources/resource-manager/Microsoft.Resources/deployments` | 0 | 0 | 11 | -11 |
| `specification/advisor/resource-manager/Microsoft.Advisor/Advisor` | 0 | 0 | 10 | -10 |
| `specification/app/resource-manager/Microsoft.App/ContainerApps` | 0 | 0 | 10 | -10 |
| `specification/chaos/resource-manager/Microsoft.Chaos/Chaos` | 0 | 0 | 8 | -8 |
| `specification/billingbenefits/resource-manager/Microsoft.BillingBenefits/BillingBenefits` | 0 | 0 | 7 | -7 |
| `specification/monitor/resource-manager/Microsoft.Insights/Insights/TenantActionGroups` | 0 | 0 | 7 | -7 |
| `specification/network/resource-manager/Microsoft.Network/Network/Network` | 0 | 0 | 7 | -7 |
| `specification/kubernetesconfiguration/resource-manager/Microsoft.KubernetesConfiguration/extensions` | 0 | 0 | 6 | -6 |
| `specification/kubernetesconfiguration/resource-manager/Microsoft.KubernetesConfiguration/fluxConfigurations` | 0 | 0 | 6 | -6 |
| `specification/alertsmanagement/resource-manager/Microsoft.AlertsManagement/TenantActivityLogAlerts` | 0 | 0 | 5 | -5 |
| `specification/edge/resource-manager/Microsoft.Edge/sites` | 0 | 0 | 5 | -5 |
| `specification/monitoringservice/resource-manager/Microsoft.Monitor/Slis` | 0 | 0 | 5 | -5 |
| `specification/kubernetesconfiguration/resource-manager/Microsoft.KubernetesConfiguration/extensionTypes` | 0 | 0 | 4 | -4 |
| `specification/marketplacecatalog/resource-manager/Microsoft.Marketplace/Products` | 0 | 0 | 4 | -4 |
| `specification/marketplacecatalog/resource-manager/Microsoft.Marketplace/Skus` | 0 | 0 | 4 | -4 |
| `specification/monitoringservice/resource-manager/Microsoft.Monitor/Accounts` | 0 | 0 | 4 | -4 |
| `specification/relationships/resource-manager/Microsoft.Relationships/Relationships` | 0 | 0 | 4 | -4 |
| `specification/security/resource-manager/Microsoft.Security/Security/ApiCollectionsAPI` | 0 | 0 | 4 | -4 |
| `specification/security/resource-manager/Microsoft.Security/Security/ApplicationsAPI` | 0 | 0 | 4 | -4 |
| `specification/security/resource-manager/Microsoft.Security/Security/SecuritySolutionsAPI` | 0 | 0 | 4 | -4 |
| `specification/serialconsole/resource-manager/Microsoft.SerialConsole/SerialConsole` | 0 | 0 | 4 | -4 |
| `specification/eventgrid/resource-manager/Microsoft.EventGrid/EventGrid` | 0 | 0 | 3 | -3 |
| `specification/hybridcompute/resource-manager/Microsoft.HybridCompute/HybridCompute` | 0 | 0 | 3 | -3 |
| `specification/kubernetesconfiguration/resource-manager/Microsoft.KubernetesConfiguration/kubernetesResources` | 0 | 0 | 2 | -2 |
| `specification/kubernetesconfiguration/resource-manager/Microsoft.KubernetesConfiguration/upgradeAssessments` | 0 | 0 | 2 | -2 |
| `specification/recoveryservicessiterecovery/resource-manager/Microsoft.RecoveryServices/SiteRecovery` | 0 | 0 | 2 | -2 |
| `specification/authorization/resource-manager/Microsoft.Authorization/Authorization/DenyAssignment` | 0 | 0 | 1 | -1 |
| `specification/authorization/resource-manager/Microsoft.Authorization/Authorization/RoleAssignment` | 0 | 0 | 1 | -1 |
| `specification/authorization/resource-manager/Microsoft.Authorization/Authorization/RoleDefinitions` | 0 | 0 | 1 | -1 |
| `specification/containerinstance/resource-manager/Microsoft.ContainerInstance/ContainerInstance` | 0 | 0 | 1 | -1 |
| `specification/kubernetesconfiguration/resource-manager/Microsoft.KubernetesConfiguration/operations` | 0 | 0 | 1 | -1 |
| `specification/policyinsights/resource-manager/Microsoft.PolicyInsights/PolicyInsights/PolicyTrackedResourcesApi` | 0 | 0 | 1 | -1 |
| `specification/resources/resource-manager/Microsoft.Resources/resources` | 0 | 0 | 1 | -1 |
| `specification/subscription/resource-manager/Microsoft.Subscription/Subscription` | 0 | 0 | 1 | -1 |
