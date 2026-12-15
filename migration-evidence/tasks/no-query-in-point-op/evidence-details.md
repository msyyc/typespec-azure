# Evidence Details: `no-query-in-point-op`

## 1. `Network` multi-file Swagger emission

- `specification/network/resource-manager/Microsoft.Network/Network/Network`: `359` raw Swagger `ParametersInPointGet` diagnostics collapse to `25` file-independent `(project, rule, path)` entries (`+334` multi-file duplicates in `Network`, plus `+56` across other multi-file projects, totaling `+390`: `551` raw vs. `161` file-independent).

## 2. Duplicate-location native GET diagnostics

- Scoped native `get` total: `418` raw diagnostics across `42` projects (`210` unique `(sourceFile, line, column, message)` locations; `208` repeated at identical locations via shared parameter/template instantiations).
- Excluded non-GET native diagnostics (for staging-only `ValidQueryParametersForPointOperations`): `459` (`delete`: `372`, `put`: `68`, `patch`: `19`).

## 3. Full per-project GET comparison

| Project | Swagger raw | Swagger file-indep | TypeSpec raw | Diff (S - N) |
| --- | ---: | ---: | ---: | ---: |
| `specification/network/resource-manager/Microsoft.Network/Network/Network` | 359 | 25 | 52 | +307 |
| `specification/compute/resource-manager/Microsoft.Compute/Compute/Compute` | 19 | 19 | 53 | -34 |
| `specification/devtestlabs/resource-manager/Microsoft.DevTestLab/DevTestLabs` | 20 | 20 | 40 | -20 |
| `specification/web/resource-manager/Microsoft.Web/AppService` | 13 | 5 | 26 | -13 |
| `specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement` | 12 | 12 | 24 | -12 |
| `specification/sql/resource-manager/Microsoft.Sql/SQL` | 12 | 9 | 24 | -12 |
| `specification/billing/resource-manager/Microsoft.Billing/Billing` | 8 | 7 | 16 | -8 |
| `specification/compute/resource-manager/Microsoft.Compute/Compute/ComputeGallery` | 4 | 3 | 12 | -8 |
| `specification/datamigration/resource-manager/Microsoft.DataMigration/DataMigration` | 8 | 5 | 16 | -8 |
| `specification/resources/resource-manager/Microsoft.Authorization/policy` | 7 | 7 | 14 | -7 |
| `specification/consumption/resource-manager/Microsoft.Consumption/Consumption` | 6 | 2 | 12 | -6 |
| `specification/resourcehealth/resource-manager/Microsoft.ResourceHealth/ResourceHealth` | 4 | 2 | 8 | -4 |
| `specification/certificateregistration/resource-manager/Microsoft.CertificateRegistration/CertificateRegistration` | 3 | 1 | 6 | -3 |
| `specification/management/resource-manager/Microsoft.Management/ManagementGroups` | 3 | 1 | 6 | -3 |
| `specification/recoveryservicesbackup/resource-manager/Microsoft.RecoveryServices/RecoveryServicesBackup` | 3 | 2 | 6 | -3 |
| `specification/security/resource-manager/Microsoft.Security/Security/SqlVulnerabilityAssessmentsAPI` | 3 | 3 | 6 | -3 |
| `specification/azurestackhci/resource-manager/Microsoft.AzureStackHCI/StackHCI` | 2 | 2 | 4 | -2 |
| `specification/billingbenefits/resource-manager/Microsoft.BillingBenefits/BillingBenefits` | 2 | 2 | 4 | -2 |
| `specification/developerhub/resource-manager/Microsoft.DevHub/DeveloperHub` | 2 | 1 | 4 | -2 |
| `specification/education/resource-manager/Microsoft.Education/Education` | 2 | 2 | 4 | -2 |
| `specification/reservations/resource-manager/Microsoft.Capacity/Reservations/Reservations` | 2 | 2 | 4 | -2 |
| `specification/sqlvirtualmachine/resource-manager/Microsoft.SqlVirtualMachine/SqlVirtualMachine` | 2 | 2 | 4 | -2 |
| `specification/storage/resource-manager/Microsoft.Storage/Storage` | 2 | 2 | 4 | -2 |
| `specification/trafficmanager/resource-manager/Microsoft.Network/TrafficManager` | 2 | 1 | 4 | -2 |
| `specification/applicationinsights/resource-manager/Microsoft.Insights/ApplicationInsights/WorkbooksApi` | 1 | 1 | 2 | -1 |
| `specification/authorization/resource-manager/Microsoft.Authorization/Authorization/ProviderOperations` | 1 | 1 | 2 | -1 |
| `specification/authorization/resource-manager/Microsoft.Authorization/Authorization/RoleAssignment` | 1 | 1 | 2 | -1 |
| `specification/cost-management/resource-manager/Microsoft.CostManagement/CostManagement` | 1 | 1 | 2 | -1 |
| `specification/databox/resource-manager/Microsoft.DataBox/DataBox` | 1 | 1 | 2 | -1 |
| `specification/devcenter/resource-manager/Microsoft.DevCenter/DevCenter` | 1 | 1 | 2 | -1 |
| `specification/deviceprovisioningservices/resource-manager/Microsoft.Devices/DeviceProvisioningServices` | 1 | 1 | 2 | -1 |
| `specification/edgeorder/resource-manager/Microsoft.EdgeOrder/EdgeOrder` | 1 | 1 | 2 | -1 |
| `specification/hybridcompute/resource-manager/Microsoft.HybridCompute/HybridCompute` | 1 | 1 | 2 | -1 |
| `specification/marketplace/resource-manager/Microsoft.Marketplace/Marketplace` | 1 | 1 | 2 | -1 |
| `specification/peering/resource-manager/Microsoft.Peering/Peering` | 1 | 1 | 2 | -1 |
| `specification/recoveryservicessiterecovery/resource-manager/Microsoft.RecoveryServices/SiteRecovery` | 1 | 1 | 2 | -1 |
| `specification/resources/resource-manager/Microsoft.Resources/deploymentScripts` | 1 | 1 | 2 | -1 |
| `specification/security/resource-manager/Microsoft.Security/Security/AssessmentAPI` | 1 | 1 | 2 | -1 |
| `specification/datadog/resource-manager/Microsoft.Datadog/Datadog` | 1 | 1 | 1 | +0 |
| `specification/marketplacecatalog/resource-manager/Microsoft.Marketplace/Products` | 27 | 4 | 27 | +0 |
| `specification/marketplacecatalog/resource-manager/Microsoft.Marketplace/Skus` | 6 | 2 | 6 | +0 |
| `specification/network/resource-manager/Microsoft.Network/Network/Vmss` | 3 | 3 | 3 | +0 |
