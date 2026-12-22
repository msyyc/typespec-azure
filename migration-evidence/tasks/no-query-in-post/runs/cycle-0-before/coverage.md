# Native TypeSpec coverage analysis

Validators: `ParametersInPost`
Native rules: `@azure-tools/typespec-azure-resource-manager/no-query-in-post`
Scope: `source`; partial: false.

**This is observed coverage, not an automatic equivalence decision.**
Primary counting unit: sum of raw member validator occurrences versus aligned native diagnostics, counted once.
Member-native attribution is unavailable. Test every member's semantics, including members with no observations.
Cross-validator overlap is not normalized. Equal source locations do not establish one actionable grouped violation.
JSON paths and source locations are different identity domains. One-sided projects and outliers require investigation.
Source diagnostics include all declared versions; Swagger uses the latest emitted API version.

| Measure                                                  |          Value |
| -------------------------------------------------------- | -------------: |
| Selected / assessable projects                           |      490 / 490 |
| Unassessed projects                                      |              0 |
| Validator / native / overlap projects                    |     34 / 0 / 0 |
| Observed validator-project coverage                      |              0 |
| Validator raw / file-independent paths                   |      726 / 174 |
| Native raw / aligned / source targets                    |      0 / 0 / 0 |
| Native captured suppressed / suppression-inclusive total |      476 / 476 |
| Suppression-inclusive native / overlap projects          | 34 / 34 (100%) |
| Native findings under project defaults                   |              0 |
| Validator excess / native excess                         |        174 / 0 |
| Raw validator excess / raw native excess (primary)       |        726 / 0 |

## Member observations (not member-native coverage)

- ParametersInPost: 726 raw observations; completeness not determined.

## One-sided projects

- Validator only: `specification/alertsmanagement/resource-manager/Microsoft.AlertsManagement/AlertsManagement`
- Validator only: `specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement`
- Validator only: `specification/app/resource-manager/Microsoft.App/ContainerApps`
- Validator only: `specification/appconfiguration/resource-manager/Microsoft.AppConfiguration/AppConfiguration`
- Validator only: `specification/billing/resource-manager/Microsoft.Billing/Billing`
- Validator only: `specification/compute/resource-manager/Microsoft.Compute/Compute/Compute`
- Validator only: `specification/containerservice/resource-manager/Microsoft.ContainerService/aks`
- Validator only: `specification/cost-management/resource-manager/Microsoft.CostManagement/CostManagement`
- Validator only: `specification/databoxedge/resource-manager/Microsoft.DataBoxEdge/DataBoxEdge`
- Validator only: `specification/datafactory/resource-manager/Microsoft.DataFactory/DataFactory`
- Validator only: `specification/dataprotection/resource-manager/Microsoft.DataProtection/DataProtection`
- Validator only: `specification/deviceprovisioningservices/resource-manager/Microsoft.Devices/DeviceProvisioningServices`
- Validator only: `specification/dnsresolver/resource-manager/Microsoft.Network/DnsResolver`
- Validator only: `specification/edgeorder/resource-manager/Microsoft.EdgeOrder/EdgeOrder`
- Validator only: `specification/education/resource-manager/Microsoft.Education/Education`
- Validator only: `specification/elastic/resource-manager/Microsoft.Elastic/Elastic`
- Validator only: `specification/hybridconnectivity/resource-manager/Microsoft.HybridConnectivity/HybridConnectivity`
- Validator only: `specification/management/resource-manager/Microsoft.Management/ManagementGroups`
- Validator only: `specification/monitor/resource-manager/Microsoft.Insights/Insights/MetricsApi`
- Validator only: `specification/network/resource-manager/Microsoft.Network/Network/Network`
- Validator only: `specification/operationalinsights/resource-manager/Microsoft.OperationalInsights/OperationalInsights`
- Validator only: `specification/paloaltonetworks/resource-manager/PaloAltoNetworks.Cloudngfw/Cloudngfw`
- Validator only: `specification/peering/resource-manager/Microsoft.Peering/Peering`
- Validator only: `specification/policyinsights/resource-manager/Microsoft.PolicyInsights/PolicyInsights/PolicyInsightsApi`
- Validator only: `specification/policyinsights/resource-manager/Microsoft.PolicyInsights/PolicyInsights/PolicyTrackedResourcesApi`
- Validator only: `specification/purview/resource-manager/Microsoft.Purview/Purview`
- Validator only: `specification/recoveryservicesbackup/resource-manager/Microsoft.RecoveryServices/RecoveryServicesBackup`
- Validator only: `specification/resourceconnector/resource-manager/Microsoft.ResourceConnector/ResourceConnector`
- Validator only: `specification/resourcehealth/resource-manager/Microsoft.ResourceHealth/ResourceHealth`
- Validator only: `specification/security/resource-manager/Microsoft.Security/Security/SqlVulnerabilityAssessmentsAPI`
- Validator only: `specification/sphere/resource-manager/Microsoft.AzureSphere/AzureSphere`
- Validator only: `specification/sql/resource-manager/Microsoft.Sql/SQL`
- Validator only: `specification/storage/resource-manager/Microsoft.Storage/Storage`
- Validator only: `specification/web/resource-manager/Microsoft.Web/AppService`

## Unassessed projects

## Diagnostic outliers

| Project                                                                                                         | Validator raw | Native aligned | Raw difference | Validator paths | Native targets | Location difference |
| --------------------------------------------------------------------------------------------------------------- | ------------: | -------------: | -------------: | --------------: | -------------: | ------------------: |
| specification/network/resource-manager/Microsoft.Network/Network/Network                                        |           286 |              0 |            286 |              25 |              0 |                  25 |
| specification/policyinsights/resource-manager/Microsoft.PolicyInsights/PolicyInsights/PolicyInsightsApi         |           209 |              0 |            209 |              34 |              0 |                  34 |
| specification/paloaltonetworks/resource-manager/PaloAltoNetworks.Cloudngfw/Cloudngfw                            |            39 |              0 |             39 |              21 |              0 |                  21 |
| specification/web/resource-manager/Microsoft.Web/AppService                                                     |            38 |              0 |             38 |              16 |              0 |                  16 |
| specification/sphere/resource-manager/Microsoft.AzureSphere/AzureSphere                                         |            16 |              0 |             16 |               4 |              0 |                   4 |
| specification/deviceprovisioningservices/resource-manager/Microsoft.Devices/DeviceProvisioningServices          |            16 |              0 |             16 |               2 |              0 |                   2 |
| specification/monitor/resource-manager/Microsoft.Insights/Insights/MetricsApi                                   |            13 |              0 |             13 |               1 |              0 |                   1 |
| specification/compute/resource-manager/Microsoft.Compute/Compute/Compute                                        |            12 |              0 |             12 |               9 |              0 |                   9 |
| specification/billing/resource-manager/Microsoft.Billing/Billing                                                |            11 |              0 |             11 |               7 |              0 |                   7 |
| specification/elastic/resource-manager/Microsoft.Elastic/Elastic                                                |             9 |              0 |              9 |               6 |              0 |                   6 |
| specification/policyinsights/resource-manager/Microsoft.PolicyInsights/PolicyInsights/PolicyTrackedResourcesApi |             8 |              0 |              8 |               4 |              0 |                   4 |
| specification/management/resource-manager/Microsoft.Management/ManagementGroups                                 |             8 |              0 |              8 |               1 |              0 |                   1 |
| specification/cost-management/resource-manager/Microsoft.CostManagement/CostManagement                          |             6 |              0 |              6 |               4 |              0 |                   4 |
| specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement                              |             5 |              0 |              5 |               3 |              0 |                   3 |
| specification/datafactory/resource-manager/Microsoft.DataFactory/DataFactory                                    |             5 |              0 |              5 |               2 |              0 |                   2 |
| specification/containerservice/resource-manager/Microsoft.ContainerService/aks                                  |             4 |              0 |              4 |               3 |              0 |                   3 |
| specification/edgeorder/resource-manager/Microsoft.EdgeOrder/EdgeOrder                                          |             4 |              0 |              4 |               3 |              0 |                   3 |
| specification/peering/resource-manager/Microsoft.Peering/Peering                                                |             4 |              0 |              4 |               1 |              0 |                   1 |
| specification/recoveryservicesbackup/resource-manager/Microsoft.RecoveryServices/RecoveryServicesBackup         |             3 |              0 |              3 |               3 |              0 |                   3 |
| specification/sql/resource-manager/Microsoft.Sql/SQL                                                            |             3 |              0 |              3 |               3 |              0 |                   3 |
| specification/storage/resource-manager/Microsoft.Storage/Storage                                                |             3 |              0 |              3 |               3 |              0 |                   3 |
| specification/dataprotection/resource-manager/Microsoft.DataProtection/DataProtection                           |             3 |              0 |              3 |               2 |              0 |                   2 |
| specification/operationalinsights/resource-manager/Microsoft.OperationalInsights/OperationalInsights            |             3 |              0 |              3 |               1 |              0 |                   1 |
| specification/purview/resource-manager/Microsoft.Purview/Purview                                                |             3 |              0 |              3 |               1 |              0 |                   1 |
| specification/alertsmanagement/resource-manager/Microsoft.AlertsManagement/AlertsManagement                     |             2 |              0 |              2 |               2 |              0 |                   2 |
| specification/dnsresolver/resource-manager/Microsoft.Network/DnsResolver                                        |             2 |              0 |              2 |               2 |              0 |                   2 |
| specification/hybridconnectivity/resource-manager/Microsoft.HybridConnectivity/HybridConnectivity               |             2 |              0 |              2 |               2 |              0 |                   2 |
| specification/resourcehealth/resource-manager/Microsoft.ResourceHealth/ResourceHealth                           |             2 |              0 |              2 |               2 |              0 |                   2 |
| specification/security/resource-manager/Microsoft.Security/Security/SqlVulnerabilityAssessmentsAPI              |             2 |              0 |              2 |               2 |              0 |                   2 |
| specification/app/resource-manager/Microsoft.App/ContainerApps                                                  |             1 |              0 |              1 |               1 |              0 |                   1 |
| specification/appconfiguration/resource-manager/Microsoft.AppConfiguration/AppConfiguration                     |             1 |              0 |              1 |               1 |              0 |                   1 |
| specification/databoxedge/resource-manager/Microsoft.DataBoxEdge/DataBoxEdge                                    |             1 |              0 |              1 |               1 |              0 |                   1 |
| specification/education/resource-manager/Microsoft.Education/Education                                          |             1 |              0 |              1 |               1 |              0 |                   1 |
| specification/resourceconnector/resource-manager/Microsoft.ResourceConnector/ResourceConnector                  |             1 |              0 |              1 |               1 |              0 |                   1 |
