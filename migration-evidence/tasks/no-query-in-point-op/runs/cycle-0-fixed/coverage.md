# Native TypeSpec coverage analysis

Validators: `ParametersInPointGet`
Native rules: `@azure-tools/typespec-azure-resource-manager/no-query-in-point-op`
Scope: `source`; partial: false.

**This is observed coverage, not an automatic equivalence decision.**
Primary counting unit: sum of raw member validator occurrences versus aligned native diagnostics, counted once.
Member-native attribution is unavailable. Test every member's semantics, including members with no observations.
Cross-validator overlap is not normalized. Equal source locations do not establish one actionable grouped violation.
JSON paths and source locations are different identity domains. One-sided projects and outliers require investigation.
Source diagnostics include all declared versions; Swagger uses the latest emitted API version.

| Measure                                                  |           Value |
| -------------------------------------------------------- | --------------: |
| Selected / assessable projects                           |       490 / 490 |
| Unassessed projects                                      |               0 |
| Validator / native / overlap projects                    |    42 / 67 / 42 |
| Observed validator-project coverage                      |             100 |
| Validator raw / file-independent paths                   |       551 / 161 |
| Native raw / aligned / source targets                    | 395 / 395 / 335 |
| Native captured suppressed / suppression-inclusive total |         0 / 395 |
| Suppression-inclusive native / overlap projects          |  67 / 42 (100%) |
| Native findings under project defaults                   |               0 |
| Validator excess / native excess                         |         0 / 174 |
| Raw validator excess / raw native excess (primary)       |       316 / 160 |

## Member observations (not member-native coverage)

- ParametersInPointGet: 551 raw observations; completeness not determined.

## One-sided projects

- Native only: `specification/app/resource-manager/Microsoft.App/ContainerApps`
- Native only: `specification/appcomplianceautomation/resource-manager/Microsoft.AppComplianceAutomation/AppComplianceAutomation`
- Native only: `specification/azure-kusto/resource-manager/Microsoft.Kusto/Kusto`
- Native only: `specification/cognitiveservices/resource-manager/Microsoft.CognitiveServices/CognitiveServices`
- Native only: `specification/compute/resource-manager/Microsoft.Compute/Bulkactions`
- Native only: `specification/computebulkactions/ComputeBulkActions.Management`
- Native only: `specification/containerservice/resource-manager/Microsoft.ContainerService/aks`
- Native only: `specification/databricks/resource-manager/Microsoft.Databricks/Databricks`
- Native only: `specification/desktopvirtualization/resource-manager/Microsoft.DesktopVirtualization/DesktopVirtualization`
- Native only: `specification/domainregistration/resource-manager/Microsoft.DomainRegistration/DomainRegistration`
- Native only: `specification/edge/resource-manager/Microsoft.Edge/configurationmanager`
- Native only: `specification/elastic/resource-manager/Microsoft.Elastic/Elastic`
- Native only: `specification/elasticsan/resource-manager/Microsoft.ElasticSan/ElasticSan`
- Native only: `specification/kubernetesconfiguration/resource-manager/Microsoft.KubernetesConfiguration/extensions`
- Native only: `specification/kubernetesconfiguration/resource-manager/Microsoft.KubernetesConfiguration/fluxConfigurations`
- Native only: `specification/machinelearningservices/resource-manager/Microsoft.MachineLearningServices/MachineLearningServices`
- Native only: `specification/monitor/resource-manager/Microsoft.Insights/Insights/DataCollectionApi`
- Native only: `specification/monitoringservice/resource-manager/Microsoft.Monitor/Accounts`
- Native only: `specification/netapp/resource-manager/Microsoft.NetApp/NetApp`
- Native only: `specification/newrelic/resource-manager/NewRelic.Observability/NewRelicObservability`
- Native only: `specification/operationalinsights/resource-manager/Microsoft.OperationalInsights/OperationalInsights`
- Native only: `specification/recoveryservicesdatareplication/resource-manager/Microsoft.DataReplication/DataReplication`
- Native only: `specification/resources/resource-manager/Microsoft.Resources/deploymentStacks`
- Native only: `specification/scvmm/resource-manager/Microsoft.ScVmm/ScVmm`
- Native only: `specification/storagecache/resource-manager/Microsoft.StorageCache/StorageCache`

## Unassessed projects

## Diagnostic outliers

| Project                                                                                                          | Validator raw | Native aligned | Raw difference | Validator paths | Native targets | Location difference |
| ---------------------------------------------------------------------------------------------------------------- | ------------: | -------------: | -------------: | --------------: | -------------: | ------------------: |
| specification/network/resource-manager/Microsoft.Network/Network/Network                                         |           359 |             43 |            316 |              25 |             43 |                 -18 |
| specification/resources/resource-manager/Microsoft.Resources/deploymentStacks                                    |             0 |             40 |            -40 |               0 |              5 |                  -5 |
| specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement                               |            12 |             30 |            -18 |              12 |             22 |                 -10 |
| specification/machinelearningservices/resource-manager/Microsoft.MachineLearningServices/MachineLearningServices |             0 |             14 |            -14 |               0 |              4 |                  -4 |
| specification/web/resource-manager/Microsoft.Web/AppService                                                      |            13 |             22 |             -9 |               5 |             22 |                 -17 |
| specification/datamigration/resource-manager/Microsoft.DataMigration/DataMigration                               |             8 |             17 |             -9 |               5 |             17 |                 -12 |
| specification/deviceprovisioningservices/resource-manager/Microsoft.Devices/DeviceProvisioningServices           |             1 |              9 |             -8 |               1 |              9 |                  -8 |
| specification/scvmm/resource-manager/Microsoft.ScVmm/ScVmm                                                       |             0 |              7 |             -7 |               0 |              2 |                  -2 |
| specification/desktopvirtualization/resource-manager/Microsoft.DesktopVirtualization/DesktopVirtualization       |             0 |              5 |             -5 |               0 |              5 |                  -5 |
| specification/sql/resource-manager/Microsoft.Sql/SQL                                                             |            12 |             15 |             -3 |               9 |             15 |                  -6 |
| specification/compute/resource-manager/Microsoft.Compute/Bulkactions                                             |             0 |              3 |             -3 |               0 |              3 |                  -3 |
| specification/compute/resource-manager/Microsoft.Compute/Compute/Compute                                         |            19 |             22 |             -3 |              19 |             22 |                  -3 |
| specification/devcenter/resource-manager/Microsoft.DevCenter/DevCenter                                           |             1 |              4 |             -3 |               1 |              4 |                  -3 |
| specification/edge/resource-manager/Microsoft.Edge/configurationmanager                                          |             0 |              3 |             -3 |               0 |              2 |                  -2 |
| specification/app/resource-manager/Microsoft.App/ContainerApps                                                   |             0 |              2 |             -2 |               0 |              2 |                  -2 |
| specification/appcomplianceautomation/resource-manager/Microsoft.AppComplianceAutomation/AppComplianceAutomation |             0 |              2 |             -2 |               0 |              2 |                  -2 |
| specification/applicationinsights/resource-manager/Microsoft.Insights/ApplicationInsights/WorkbooksApi           |             1 |              3 |             -2 |               1 |              3 |                  -2 |
| specification/azure-kusto/resource-manager/Microsoft.Kusto/Kusto                                                 |             0 |              2 |             -2 |               0 |              2 |                  -2 |
| specification/cognitiveservices/resource-manager/Microsoft.CognitiveServices/CognitiveServices                   |             0 |              2 |             -2 |               0 |              2 |                  -2 |
| specification/containerservice/resource-manager/Microsoft.ContainerService/aks                                   |             0 |              2 |             -2 |               0 |              2 |                  -2 |
| specification/monitoringservice/resource-manager/Microsoft.Monitor/Accounts                                      |             0 |              2 |             -2 |               0 |              2 |                  -2 |
| specification/security/resource-manager/Microsoft.Security/Security/SqlVulnerabilityAssessmentsAPI               |             3 |              5 |             -2 |               3 |              5 |                  -2 |
| specification/storage/resource-manager/Microsoft.Storage/Storage                                                 |             2 |              4 |             -2 |               2 |              4 |                  -2 |
| specification/compute/resource-manager/Microsoft.Compute/Compute/ComputeGallery                                  |             4 |              5 |             -1 |               3 |              5 |                  -2 |
| specification/computebulkactions/ComputeBulkActions.Management                                                   |             0 |              1 |             -1 |               0 |              1 |                  -1 |
| specification/databricks/resource-manager/Microsoft.Databricks/Databricks                                        |             0 |              1 |             -1 |               0 |              1 |                  -1 |
| specification/domainregistration/resource-manager/Microsoft.DomainRegistration/DomainRegistration                |             0 |              1 |             -1 |               0 |              1 |                  -1 |
| specification/elastic/resource-manager/Microsoft.Elastic/Elastic                                                 |             0 |              1 |             -1 |               0 |              1 |                  -1 |
| specification/elasticsan/resource-manager/Microsoft.ElasticSan/ElasticSan                                        |             0 |              1 |             -1 |               0 |              1 |                  -1 |
| specification/hybridcompute/resource-manager/Microsoft.HybridCompute/HybridCompute                               |             1 |              2 |             -1 |               1 |              2 |                  -1 |
| specification/kubernetesconfiguration/resource-manager/Microsoft.KubernetesConfiguration/extensions              |             0 |              1 |             -1 |               0 |              1 |                  -1 |
| specification/kubernetesconfiguration/resource-manager/Microsoft.KubernetesConfiguration/fluxConfigurations      |             0 |              1 |             -1 |               0 |              1 |                  -1 |
| specification/monitor/resource-manager/Microsoft.Insights/Insights/DataCollectionApi                             |             0 |              1 |             -1 |               0 |              1 |                  -1 |
| specification/netapp/resource-manager/Microsoft.NetApp/NetApp                                                    |             0 |              1 |             -1 |               0 |              1 |                  -1 |
| specification/newrelic/resource-manager/NewRelic.Observability/NewRelicObservability                             |             0 |              1 |             -1 |               0 |              1 |                  -1 |
| specification/operationalinsights/resource-manager/Microsoft.OperationalInsights/OperationalInsights             |             0 |              1 |             -1 |               0 |              1 |                  -1 |
| specification/recoveryservicesdatareplication/resource-manager/Microsoft.DataReplication/DataReplication         |             0 |              1 |             -1 |               0 |              1 |                  -1 |
| specification/recoveryservicessiterecovery/resource-manager/Microsoft.RecoveryServices/SiteRecovery              |             1 |              2 |             -1 |               1 |              2 |                  -1 |
| specification/storagecache/resource-manager/Microsoft.StorageCache/StorageCache                                  |             0 |              1 |             -1 |               0 |              1 |                  -1 |
| specification/authorization/resource-manager/Microsoft.Authorization/Authorization/RoleAssignment                |             1 |              2 |             -1 |               1 |              1 |                   0 |
| specification/marketplacecatalog/resource-manager/Microsoft.Marketplace/Products                                 |            27 |             27 |              0 |               4 |             27 |                 -23 |
| specification/consumption/resource-manager/Microsoft.Consumption/Consumption                                     |             6 |              6 |              0 |               2 |              6 |                  -4 |
| specification/marketplacecatalog/resource-manager/Microsoft.Marketplace/Skus                                     |             6 |              6 |              0 |               2 |              6 |                  -4 |
| specification/certificateregistration/resource-manager/Microsoft.CertificateRegistration/CertificateRegistration |             3 |              3 |              0 |               1 |              3 |                  -2 |
| specification/management/resource-manager/Microsoft.Management/ManagementGroups                                  |             3 |              3 |              0 |               1 |              3 |                  -2 |
| specification/resourcehealth/resource-manager/Microsoft.ResourceHealth/ResourceHealth                            |             4 |              4 |              0 |               2 |              4 |                  -2 |
| specification/billing/resource-manager/Microsoft.Billing/Billing                                                 |             8 |              8 |              0 |               7 |              8 |                  -1 |
| specification/developerhub/resource-manager/Microsoft.DevHub/DeveloperHub                                        |             2 |              2 |              0 |               1 |              2 |                  -1 |
| specification/recoveryservicesbackup/resource-manager/Microsoft.RecoveryServices/RecoveryServicesBackup          |             3 |              3 |              0 |               2 |              3 |                  -1 |
| specification/trafficmanager/resource-manager/Microsoft.Network/TrafficManager                                   |             2 |              2 |              0 |               1 |              2 |                  -1 |
