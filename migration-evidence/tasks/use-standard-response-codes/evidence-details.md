# Evidence Details: `use-standard-response-codes`

## 1. `NoErrorCodeResponses` consolidation and per-project diffs

- `GetResponseCodes`: `96` Swagger vs. `96` TypeSpec across `15` projects (`0` differing projects).
- `NoErrorCodeResponses`: `155` raw (`153` file-independent) Swagger vs. `122` TypeSpec disallowed-status diagnostics:
  - `AppService`: `98` raw (`96` file-indep) -> `77` (`+2` multi-file, `+19` consolidated GET/PATCH)
  - `DataFactory`: `7` (`GET 304`) -> `0` disallowed-status (already flagged by `GetResponseCodes` message family)
  - `Solutions`: `4` (`GET 404`) -> `0` disallowed-status (already flagged by `GetResponseCodes` message family)
  - `Advisor`: `3` -> `1` (`+2`), `ContainerApps`: `4` -> `2` (`+2`), `BillingBenefits`: `1` -> `0` (`+1`), `SerialConsole`: `3` -> `2` (`+1`)

## 2. Additional TypeSpec disallowed-status detections

- `Search`: `3` Swagger -> `7` TypeSpec (`-4`)
- `deploymentStacks`: `3` Swagger -> `4` TypeSpec (`-1`)

## 3. Full per-project scoped comparison (`NoErrorCodeResponses` + `GetResponseCodes`)

| Project | Swagger raw | Swagger file-indep | TypeSpec raw | Diff (S - N) |
| --- | ---: | ---: | ---: | ---: |
| `specification/web/resource-manager/Microsoft.Web/AppService` | 156 | 156 | 135 | +21 |
| `specification/datafactory/resource-manager/Microsoft.DataFactory/DataFactory` | 14 | 14 | 7 | +7 |
| `specification/search/resource-manager/Microsoft.Search/Search` | 3 | 3 | 7 | -4 |
| `specification/solutions/resource-manager/Microsoft.Solutions/Solutions` | 9 | 9 | 5 | +4 |
| `specification/advisor/resource-manager/Microsoft.Advisor/Advisor` | 6 | 6 | 4 | +2 |
| `specification/app/resource-manager/Microsoft.App/ContainerApps` | 6 | 6 | 4 | +2 |
| `specification/billingbenefits/resource-manager/Microsoft.BillingBenefits/BillingBenefits` | 1 | 1 | 0 | +1 |
| `specification/resources/resource-manager/Microsoft.Resources/deploymentStacks` | 3 | 3 | 4 | -1 |
| `specification/serialconsole/resource-manager/Microsoft.SerialConsole/SerialConsole` | 4 | 4 | 3 | +1 |
| `specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement` | 6 | 6 | 6 | +0 |
| `specification/automation/resource-manager/Microsoft.Automation/Automation` | 1 | 1 | 1 | +0 |
| `specification/consumption/resource-manager/Microsoft.Consumption/Consumption` | 6 | 6 | 6 | +0 |
| `specification/cosmos-db/resource-manager/Microsoft.DocumentDB/DocumentDB` | 1 | 1 | 1 | +0 |
| `specification/cost-management/resource-manager/Microsoft.CostManagement/CostManagement` | 1 | 1 | 1 | +0 |
| `specification/databricks/resource-manager/Microsoft.Databricks/Databricks` | 1 | 1 | 1 | +0 |
| `specification/deviceprovisioningservices/resource-manager/Microsoft.Devices/DeviceProvisioningServices` | 1 | 1 | 1 | +0 |
| `specification/domainregistration/resource-manager/Microsoft.DomainRegistration/DomainRegistration` | 1 | 1 | 1 | +0 |
| `specification/guestconfiguration/resource-manager/Microsoft.GuestConfiguration/Assignments` | 2 | 2 | 2 | +0 |
| `specification/hdinsight/resource-manager/Microsoft.HDInsight/HDInsight` | 1 | 1 | 1 | +0 |
| `specification/iothub/resource-manager/Microsoft.Devices/IoTHub` | 1 | 1 | 1 | +0 |
| `specification/keyvault/resource-manager/Microsoft.KeyVault/KeyVault` | 2 | 2 | 2 | +0 |
| `specification/monitor/resource-manager/Microsoft.Insights/Insights/ActionGroupsApi` | 1 | 1 | 1 | +0 |
| `specification/operationalinsights/resource-manager/Microsoft.OperationalInsights/OperationalInsights` | 1 | 1 | 1 | +0 |
| `specification/paloaltonetworks/resource-manager/PaloAltoNetworks.Cloudngfw/Cloudngfw` | 1 | 1 | 1 | +0 |
| `specification/recoveryservicesbackup/resource-manager/Microsoft.RecoveryServices/RecoveryServicesBackup` | 5 | 5 | 5 | +0 |
| `specification/relay/resource-manager/Microsoft.Relay/Relay` | 1 | 1 | 1 | +0 |
| `specification/resources/resource-manager/Microsoft.Resources/deployments` | 10 | 10 | 10 | +0 |
| `specification/resources/resource-manager/Microsoft.Resources/resources` | 3 | 3 | 3 | +0 |
| `specification/security/resource-manager/Microsoft.Security/Security/OperationsAPI` | 1 | 1 | 1 | +0 |
| `specification/servicefabricmanagedclusters/resource-manager/Microsoft.ServiceFabric/ServiceFabricManagedClusters` | 1 | 1 | 1 | +0 |
| `specification/storagecache/resource-manager/Microsoft.StorageCache/StorageCache` | 1 | 1 | 1 | +0 |
