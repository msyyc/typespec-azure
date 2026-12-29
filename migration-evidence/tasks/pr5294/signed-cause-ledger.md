# Bounded signed cause ledger: pr5294

## Counting and identity limits

This ledger preserves every original member/JSON-path/exact-message occurrence and every distinct TypeSpec event. Report-signature multiplicity is bookkeeping, not semantic-instance deduplication. PATCH has distinct messages at shared JSON paths; these are never counted as repetition. A zero residual is not an exact match. Original policy-pending and source-only scope terms are not false-positive or approval claims.

The [complete two-sided inventory](signed-cause-ledger.json) retains every original reported input/source document, check/message and canonical TypeSpec event/source-owner reference. The [full semantic case ledger](complete-cases.json) contains its source/HTTP/predicate witnesses. [Historical smoke source/schema examples](smoke-4-assessment.md) remain examples, not a complete-population gate.

## Every differing project

| Project | Swagger raw | TypeSpec scoped raw | Signed raw gap | Signature repeat term | Swagger FP term | Original policy term | TypeSpec scope/policy term | Residual operands | Signed residual |
| ------- | ----------: | ------------------: | -------------: | --------------------: | --------------: | -------------------: | -------------------------: | ----------------- | --------------: |

| `specification/apicenter/resource-manager/Microsoft.ApiCenter/ApiCenter` | 0 | 1 | -1 | 0 | 0 | 0 | 0 | 0 - 1 | -1 |

| `specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement` | 32 | 46 | -14 | 0 | 0 | 3 | 0 | 29 - 46 | -17 |

| `specification/app/resource-manager/Microsoft.App/ContainerApps` | 19 | 20 | -1 | 0 | 0 | 6 | 0 | 13 - 20 | -7 |

| `specification/authorization/resource-manager/Microsoft.Authorization/Authorization/AccessReview` | 14 | 3 | 11 | 0 | 0 | 0 | 0 | 14 - 3 | 11 |

| `specification/authorization/resource-manager/Microsoft.Authorization/Authorization/RoleManagementAlerts` | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 2 - 1 | 1 |

| `specification/automation/resource-manager/Microsoft.Automation/Automation` | 27 | 39 | -12 | 0 | 0 | 2 | 0 | 25 - 39 | -14 |

| `specification/azure-kusto/resource-manager/Microsoft.Kusto/Kusto` | 30 | 25 | 5 | 0 | 0 | 5 | 0 | 25 - 25 | 0 |

| `specification/azuredatatransfer/resource-manager/Microsoft.AzureDataTransfer/AzureDataTransfer` | 0 | 4 | -4 | 0 | 0 | 0 | 0 | 0 - 4 | -4 |

| `specification/azurefleet/resource-manager/Microsoft.AzureFleet/AzureFleet` | 7 | 8 | -1 | 0 | 0 | 0 | 0 | 7 - 8 | -1 |

| `specification/azureresiliencemanagement/resource-manager/Microsoft.AzureResilienceManagement/AzureResilienceManagement` | 2 | 0 | 2 | 0 | 0 | 1 | 0 | 1 - 0 | 1 |

| `specification/batch/resource-manager/Microsoft.Batch/Batch` | 22 | 25 | -3 | 0 | 0 | 6 | 0 | 16 - 25 | -9 |

| `specification/billing/resource-manager/Microsoft.Billing/Billing` | 6 | 8 | -2 | 0 | 0 | 2 | 0 | 4 - 8 | -4 |

| `specification/billingbenefits/resource-manager/Microsoft.BillingBenefits/BillingBenefits` | 2 | 5 | -3 | 0 | 0 | 0 | 0 | 2 - 5 | -3 |

| `specification/botservice/resource-manager/Microsoft.BotService/BotService` | 13 | 16 | -3 | 0 | 0 | 1 | 0 | 12 - 16 | -4 |

| `specification/cdn/resource-manager/Microsoft.Cdn/Cdn` | 15 | 16 | -1 | 0 | 0 | 0 | 0 | 15 - 16 | -1 |

| `specification/certificateregistration/resource-manager/Microsoft.CertificateRegistration/CertificateRegistration` | 6 | 1 | 5 | 0 | 0 | 2 | 0 | 4 - 1 | 3 |

| `specification/cognitiveservices/resource-manager/Microsoft.CognitiveServices/CognitiveServices` | 17 | 19 | -2 | 0 | 0 | 0 | 0 | 17 - 19 | -2 |

| `specification/compute/resource-manager/Microsoft.Compute/Compute/Compute` | 14 | 15 | -1 | 0 | 0 | 1 | 0 | 13 - 15 | -2 |

| `specification/computeschedule/resource-manager/Microsoft.ComputeSchedule/ComputeSchedule` | 0 | 2 | -2 | 0 | 0 | 0 | 0 | 0 - 2 | -2 |

| `specification/confidentialledger/resource-manager/Microsoft.ConfidentialLedger/ConfidentialLedger` | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 1 - 0 | 1 |

| `specification/containerregistry/resource-manager/Microsoft.ContainerRegistry/Registry` | 15 | 25 | -10 | 0 | 0 | 1 | 0 | 14 - 25 | -11 |

| `specification/containerregistry/resource-manager/Microsoft.ContainerRegistry/RegistryTasks` | 7 | 10 | -3 | 0 | 0 | 1 | 0 | 6 - 10 | -4 |

| `specification/cosmos-db/resource-manager/Microsoft.DocumentDB/DocumentDB` | 10 | 7 | 3 | 0 | 0 | 2 | 0 | 8 - 7 | 1 |

| `specification/dashboard/resource-manager/Microsoft.Dashboard/Dashboard` | 5 | 6 | -1 | 0 | 0 | 0 | 0 | 5 - 6 | -1 |

| `specification/databox/resource-manager/Microsoft.DataBox/DataBox` | 11 | 20 | -9 | 0 | 0 | 6 | 0 | 5 - 20 | -15 |

| `specification/datamigration/resource-manager/Microsoft.DataMigration/DataMigration` | 7 | 6 | 1 | 0 | 0 | 3 | 0 | 4 - 6 | -2 |

| `specification/desktopvirtualization/resource-manager/Microsoft.DesktopVirtualization/DesktopVirtualization` | 4 | 18 | -14 | 0 | 0 | 4 | 0 | 0 - 18 | -18 |

| `specification/deviceregistry/resource-manager/Microsoft.DeviceRegistry/DeviceRegistry` | 4 | 17 | -13 | 0 | 0 | 0 | 0 | 4 - 17 | -13 |

| `specification/discovery/Discovery.Management` | 0 | 1 | -1 | 0 | 0 | 0 | 0 | 0 - 1 | -1 |

| `specification/dnsresolver/resource-manager/Microsoft.Network/DnsResolver` | 2 | 3 | -1 | 0 | 0 | 0 | 0 | 2 - 3 | -1 |

| `specification/domainregistration/resource-manager/Microsoft.DomainRegistration/DomainRegistration` | 16 | 1 | 15 | 0 | 0 | 10 | 0 | 6 - 1 | 5 |

| `specification/domainservices/resource-manager/Microsoft.AAD/DomainServices` | 16 | 17 | -1 | 0 | 0 | 0 | 0 | 16 - 17 | -1 |

| `specification/dynatrace/resource-manager/Dynatrace.Observability/DynatraceObservability` | 1 | 0 | 1 | 0 | 0 | 1 | 0 | 0 - 0 | 0 |

| `specification/edge/resource-manager/Microsoft.Edge/configurationmanager` | 0 | 4 | -4 | 0 | 0 | 0 | 0 | 0 - 4 | -4 |

| `specification/edgeorder/resource-manager/Microsoft.EdgeOrder/EdgeOrder` | 8 | 29 | -21 | 0 | 0 | 0 | 0 | 8 - 29 | -21 |

| `specification/elastic/resource-manager/Microsoft.Elastic/Elastic` | 1 | 0 | 1 | 0 | 0 | 1 | 0 | 0 - 0 | 0 |

| `specification/elasticsan/resource-manager/Microsoft.ElasticSan/ElasticSan` | 0 | 1 | -1 | 0 | 0 | 0 | 0 | 0 - 1 | -1 |

| `specification/eventgrid/resource-manager/Microsoft.EventGrid/EventGrid` | 117 | 200 | -83 | 0 | 0 | 27 | 0 | 90 - 200 | -110 |

| `specification/eventhub/resource-manager/Microsoft.EventHub/Eventhub` | 5 | 4 | 1 | 0 | 0 | 1 | 0 | 4 - 4 | 0 |

| `specification/help/resource-manager/Microsoft.Help/Help` | 1 | 0 | 1 | 0 | 0 | 1 | 0 | 0 - 0 | 0 |

| `specification/imagebuilder/resource-manager/Microsoft.VirtualMachineImages/ImageBuilder` | 0 | 3 | -3 | 0 | 0 | 0 | 0 | 0 - 3 | -3 |

| `specification/informatica/resource-manager/Informatica.DataManagement/Informatica` | 0 | 24 | -24 | 0 | 0 | 0 | 0 | 0 - 24 | -24 |

| `specification/iotoperationsmq/resource-manager/Microsoft.IoTOperationsMQ/IoTOperationsMQ` | 55 | 69 | -14 | 0 | 0 | 5 | 0 | 50 - 69 | -19 |

| `specification/kubernetesconfiguration/resource-manager/Microsoft.KubernetesConfiguration/fluxConfigurations` | 0 | 2 | -2 | 0 | 0 | 0 | 0 | 0 - 2 | -2 |

| `specification/loadtestservice/resource-manager/Microsoft.LoadTestService/playwright` | 0 | 1 | -1 | 0 | 0 | 0 | 0 | 0 - 1 | -1 |

| `specification/machinelearningservices/resource-manager/Microsoft.MachineLearningServices/MachineLearningServices` | 6 | 11 | -5 | 0 | 0 | 0 | 0 | 6 - 11 | -5 |

| `specification/managednetworkfabric/resource-manager/Microsoft.ManagedNetworkFabric/ManagedNetworkFabric` | 0 | 29 | -29 | 0 | 0 | 0 | 0 | 0 - 29 | -29 |

| `specification/management/resource-manager/Microsoft.Management/ServiceGroups` | 1 | 0 | 1 | 0 | 0 | 1 | 0 | 0 - 0 | 0 |

| `specification/maps/resource-manager/Microsoft.Maps/Maps` | 2 | 3 | -1 | 0 | 0 | 0 | 0 | 2 - 3 | -1 |

| `specification/monitor/resource-manager/Microsoft.Insights/Insights/AutoScaleApi` | 2 | 6 | -4 | 0 | 0 | 0 | 0 | 2 - 6 | -4 |

| `specification/monitor/resource-manager/Microsoft.Insights/Insights/ScheduledQueryRuleApi` | 0 | 2 | -2 | 0 | 0 | 0 | 0 | 0 - 2 | -2 |

| `specification/monitoringservice/resource-manager/Microsoft.Monitor/PipelineGroups` | 0 | 13 | -13 | 0 | 0 | 0 | 0 | 0 - 13 | -13 |

| `specification/mysql/resource-manager/Microsoft.DBforMySQL/FlexibleServers` | 8 | 7 | 1 | 0 | 0 | 0 | 0 | 8 - 7 | 1 |

| `specification/netapp/resource-manager/Microsoft.NetApp/NetApp` | 3 | 25 | -22 | 0 | 0 | 0 | 0 | 3 - 25 | -22 |

| `specification/network/resource-manager/Microsoft.Network/Network/Network` | 3 | 2 | 1 | 0 | 0 | 0 | 0 | 3 - 2 | 1 |

| `specification/newrelic/resource-manager/NewRelic.Observability/NewRelicObservability` | 1 | 0 | 1 | 0 | 0 | 1 | 0 | 0 - 0 | 0 |

| `specification/notificationhubs/resource-manager/Microsoft.NotificationHubs/NotificationHubs` | 42 | 57 | -15 | 0 | 0 | 8 | 0 | 34 - 57 | -23 |

| `specification/operationalinsights/resource-manager/Microsoft.OperationalInsights/OperationalInsights` | 7 | 5 | 2 | 0 | 0 | 3 | 0 | 4 - 5 | -1 |

| `specification/oracle/resource-manager/Oracle.Database/OracleDatabase` | 0 | 7 | -7 | 0 | 0 | 0 | 0 | 0 - 7 | -7 |

| `specification/postgresql/resource-manager/Microsoft.DBforPostgreSQL/PostgreSql` | 0 | 3 | -3 | 0 | 0 | 0 | 0 | 0 - 3 | -3 |

| `specification/programmableconnectivity/ProgrammableConnectivity.Management` | 0 | 6 | -6 | 0 | 0 | 0 | 0 | 0 - 6 | -6 |

| `specification/purview/resource-manager/Microsoft.Purview/Purview` | 4 | 3 | 1 | 0 | 0 | 2 | 0 | 2 - 3 | -1 |

| `specification/recoveryservicesbackup/resource-manager/Microsoft.RecoveryServices/RecoveryServicesBackup` | 2 | 1 | 1 | 0 | 0 | 2 | 0 | 0 - 1 | -1 |

| `specification/recoveryservicesdatareplication/resource-manager/Microsoft.DataReplication/DataReplication` | 3 | 1 | 2 | 0 | 0 | 0 | 0 | 3 - 1 | 2 |

| `specification/redhatopenshift/resource-manager/Microsoft.RedHatOpenShift/hcpopenshiftclusters` | 0 | 1 | -1 | 0 | 0 | 0 | 0 | 0 - 1 | -1 |

| `specification/redis/resource-manager/Microsoft.Cache/Redis` | 3 | 5 | -2 | 0 | 0 | 0 | 0 | 3 - 5 | -2 |

| `specification/redisenterprise/resource-manager/Microsoft.Cache/RedisEnterprise` | 3 | 1 | 2 | 0 | 0 | 2 | 0 | 1 - 1 | 0 |

| `specification/reservations/resource-manager/Microsoft.Capacity/Reservations/Reservations` | 1 | 3 | -2 | 0 | 0 | 0 | 0 | 1 - 3 | -2 |

| `specification/resources/resource-manager/Microsoft.Authorization/policy` | 1 | 2 | -1 | 0 | 0 | 0 | 0 | 1 - 2 | -1 |

| `specification/resources/resource-manager/Microsoft.Resources/resources` | 4 | 5 | -1 | 0 | 0 | 0 | 0 | 4 - 5 | -1 |

| `specification/search/resource-manager/Microsoft.Search/Search` | 5 | 39 | -34 | 0 | 0 | 1 | 0 | 4 - 39 | -35 |

| `specification/security/resource-manager/Microsoft.Security/Security/IoTSecurityAPI` | 2 | 3 | -1 | 0 | 0 | 0 | 0 | 2 - 3 | -1 |

| `specification/security/resource-manager/Microsoft.Security/Security/SecurityConnectorsDevOpsAPI` | 4 | 0 | 4 | 0 | 0 | 4 | 0 | 0 - 0 | 0 |

| `specification/servicefabric/resource-manager/Microsoft.ServiceFabric/ServiceFabric` | 15 | 29 | -14 | 0 | 0 | 1 | 0 | 14 - 29 | -15 |

| `specification/signalr/resource-manager/Microsoft.SignalRService/SignalRService` | 13 | 12 | 1 | 0 | 0 | 2 | 0 | 11 - 12 | -1 |

| `specification/solutions/resource-manager/Microsoft.Solutions/Solutions` | 12 | 6 | 6 | 0 | 0 | 4 | 0 | 8 - 6 | 2 |

| `specification/sql/resource-manager/Microsoft.Sql/SQL` | 47 | 17 | 30 | 0 | 0 | 4 | 0 | 43 - 17 | 26 |

| `specification/standbypool/resource-manager/Microsoft.StandbyPool/StandbyPool` | 4 | 6 | -2 | 0 | 0 | 0 | 0 | 4 - 6 | -2 |

| `specification/storage/resource-manager/Microsoft.Storage/Storage` | 14 | 15 | -1 | 0 | 0 | 2 | 0 | 12 - 15 | -3 |

| `specification/storageactions/resource-manager/Microsoft.StorageActions/StorageActions` | 3 | 4 | -1 | 0 | 0 | 1 | 0 | 2 - 4 | -2 |

| `specification/storagecache/resource-manager/Microsoft.StorageCache/StorageCache` | 13 | 15 | -2 | 0 | 0 | 1 | 0 | 12 - 15 | -3 |

| `specification/storagemover/resource-manager/Microsoft.StorageMover/StorageMover` | 1 | 3 | -2 | 0 | 0 | 0 | 0 | 1 - 3 | -2 |

| `specification/support/resource-manager/Microsoft.Support/Support` | 12 | 32 | -20 | 0 | 0 | 0 | 0 | 12 - 32 | -20 |

| `specification/web/resource-manager/Microsoft.Web/AppService` | 19 | 31 | -12 | 0 | 0 | 1 | 0 | 18 - 31 | -13 |

| `specification/webpubsub/resource-manager/Microsoft.SignalRService/SignalRService` | 12 | 11 | 1 | 0 | 0 | 2 | 0 | 10 - 11 | -1 |

| `specification/workloads/resource-manager/Microsoft.Workloads/SAPDiscoverySites` | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 1 - 0 | 1 |

### Project `specification/apicenter/resource-manager/Microsoft.ApiCenter/ApiCenter`

**Both-engine raw counts:** Swagger0 / TypeSpec1; signed gap-1.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 1) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement`

**Both-engine raw counts:** Swagger32 / TypeSpec46; signed gap-14.

**Original identity summaries:** 16 member/path keys; 32 exact-message signatures; 16 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** ConsistentPatchProperties/missing-layout:3; PatchBodyParametersSchema/default:13; PatchBodyParametersSchema/required:16.

**TypeSpec source-check families:** default:25; required:16; missing:5. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (3 - 0) + (0 - 0) + (29 - 46) = -14.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/app/resource-manager/Microsoft.App/ContainerApps`

**Both-engine raw counts:** Swagger19 / TypeSpec20; signed gap-1.

**Original identity summaries:** 10 member/path keys; 19 exact-message signatures; 9 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/default:6; PatchBodyParametersSchema/required:8; UnSupportedPatchProperties/reserved-field:5.

**TypeSpec source-check families:** default:14; required:6. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 3 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (6 - 0) + (0 - 0) + (13 - 20) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/authorization/resource-manager/Microsoft.Authorization/Authorization/AccessReview`

**Both-engine raw counts:** Swagger14 / TypeSpec3; signed gap11.

**Original identity summaries:** 3 member/path keys; 14 exact-message signatures; 11 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** ConsistentPatchProperties/missing-layout:12; PatchBodyParametersSchema/required:2.

**TypeSpec source-check families:** missing:3. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (14 - 3) = 11.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/authorization/resource-manager/Microsoft.Authorization/Authorization/RoleManagementAlerts`

**Both-engine raw counts:** Swagger2 / TypeSpec1; signed gap1.

**Original identity summaries:** 2 member/path keys; 2 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/required:2.

**TypeSpec source-check families:** required:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (2 - 1) = 1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/automation/resource-manager/Microsoft.Automation/Automation`

**Both-engine raw counts:** Swagger27 / TypeSpec39; signed gap-12.

**Original identity summaries:** 21 member/path keys; 27 exact-message signatures; 6 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** ConsistentPatchProperties/missing-layout:5; PatchBodyParametersSchema/required:9; UnSupportedPatchProperties/reserved-field:13.

**TypeSpec source-check families:** required:8; immutable:13; missing:18. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 3 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (2 - 0) + (0 - 0) + (25 - 39) = -12.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/azure-kusto/resource-manager/Microsoft.Kusto/Kusto`

**Both-engine raw counts:** Swagger30 / TypeSpec25; signed gap5.

**Original identity summaries:** 13 member/path keys; 30 exact-message signatures; 17 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/default:6; PatchBodyParametersSchema/original-message-preserved:3; PatchBodyParametersSchema/required:14; UnSupportedPatchProperties/reserved-field:7.

**TypeSpec source-check families:** default:11; immutable:3; required:11. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (5 - 0) + (0 - 0) + (25 - 25) = 5.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/azuredatatransfer/resource-manager/Microsoft.AzureDataTransfer/AzureDataTransfer`

**Both-engine raw counts:** Swagger0 / TypeSpec4; signed gap-4.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:4. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 4) = -4.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/azurefleet/resource-manager/Microsoft.AzureFleet/AzureFleet`

**Both-engine raw counts:** Swagger7 / TypeSpec8; signed gap-1.

**Original identity summaries:** 1 member/path keys; 7 exact-message signatures; 6 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/required:7.

**TypeSpec source-check families:** required:8. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (7 - 8) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/azureresiliencemanagement/resource-manager/Microsoft.AzureResilienceManagement/AzureResilienceManagement`

**Both-engine raw counts:** Swagger2 / TypeSpec0; signed gap2.

**Original identity summaries:** 2 member/path keys; 2 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/required:2.

**TypeSpec source-check families:** . No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (1 - 0) + (0 - 0) + (1 - 0) = 2.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/batch/resource-manager/Microsoft.Batch/Batch`

**Both-engine raw counts:** Swagger22 / TypeSpec25; signed gap-3.

**Original identity summaries:** 4 member/path keys; 22 exact-message signatures; 18 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/default:6; PatchBodyParametersSchema/required:15; UnSupportedPatchProperties/reserved-field:1.

**TypeSpec source-check families:** required:16; default:7; missing:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 3 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (6 - 0) + (0 - 0) + (16 - 25) = -3.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/billing/resource-manager/Microsoft.Billing/Billing`

**Both-engine raw counts:** Swagger6 / TypeSpec8; signed gap-2.

**Original identity summaries:** 4 member/path keys; 6 exact-message signatures; 2 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/required:4; UnSupportedPatchProperties/reserved-field:2.

**TypeSpec source-check families:** default:4; required:4. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 3 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (2 - 0) + (0 - 0) + (4 - 8) = -2.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/billingbenefits/resource-manager/Microsoft.BillingBenefits/BillingBenefits`

**Both-engine raw counts:** Swagger2 / TypeSpec5; signed gap-3.

**Original identity summaries:** 1 member/path keys; 2 exact-message signatures; 1 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** ConsistentPatchProperties/missing-layout:2.

**TypeSpec source-check families:** default:3; missing:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (2 - 5) = -3.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/botservice/resource-manager/Microsoft.BotService/BotService`

**Both-engine raw counts:** Swagger13 / TypeSpec16; signed gap-3.

**Original identity summaries:** 8 member/path keys; 13 exact-message signatures; 5 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/default:2; PatchBodyParametersSchema/required:7; UnSupportedPatchProperties/reserved-field:4.

**TypeSpec source-check families:** required:6; default:6; immutable:4. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (1 - 0) + (0 - 0) + (12 - 16) = -3.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/cdn/resource-manager/Microsoft.Cdn/Cdn`

**Both-engine raw counts:** Swagger15 / TypeSpec16; signed gap-1.

**Original identity summaries:** 6 member/path keys; 15 exact-message signatures; 9 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/default:11; PatchBodyParametersSchema/required:4.

**TypeSpec source-check families:** required:4; default:11; missing:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (15 - 16) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/certificateregistration/resource-manager/Microsoft.CertificateRegistration/CertificateRegistration`

**Both-engine raw counts:** Swagger6 / TypeSpec1; signed gap5.

**Original identity summaries:** 3 member/path keys; 6 exact-message signatures; 3 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/default:3; PatchBodyParametersSchema/required:1; UnSupportedPatchProperties/reserved-field:2.

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (2 - 0) + (0 - 0) + (4 - 1) = 5.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/cognitiveservices/resource-manager/Microsoft.CognitiveServices/CognitiveServices`

**Both-engine raw counts:** Swagger17 / TypeSpec19; signed gap-2.

**Original identity summaries:** 10 member/path keys; 17 exact-message signatures; 7 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** ConsistentPatchProperties/missing-layout:4; PatchBodyParametersSchema/default:1; PatchBodyParametersSchema/required:12.

**TypeSpec source-check families:** missing:2; default:1; required:16. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (17 - 19) = -2.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/compute/resource-manager/Microsoft.Compute/Compute/Compute`

**Both-engine raw counts:** Swagger14 / TypeSpec15; signed gap-1.

**Original identity summaries:** 6 member/path keys; 14 exact-message signatures; 8 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/required:14.

**TypeSpec source-check families:** required:15. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (1 - 0) + (0 - 0) + (13 - 15) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/computeschedule/resource-manager/Microsoft.ComputeSchedule/ComputeSchedule`

**Both-engine raw counts:** Swagger0 / TypeSpec2; signed gap-2.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 2) = -2.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/confidentialledger/resource-manager/Microsoft.ConfidentialLedger/ConfidentialLedger`

**Both-engine raw counts:** Swagger1 / TypeSpec0; signed gap1.

**Original identity summaries:** 1 member/path keys; 1 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/required:1.

**TypeSpec source-check families:** . No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (1 - 0) = 1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/containerregistry/resource-manager/Microsoft.ContainerRegistry/Registry`

**Both-engine raw counts:** Swagger15 / TypeSpec25; signed gap-10.

**Original identity summaries:** 6 member/path keys; 15 exact-message signatures; 9 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** ConsistentPatchProperties/missing-layout:3; PatchBodyParametersSchema/default:9; PatchBodyParametersSchema/required:3.

**TypeSpec source-check families:** required:3; default:16; missing:6. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (1 - 0) + (0 - 0) + (14 - 25) = -10.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/containerregistry/resource-manager/Microsoft.ContainerRegistry/RegistryTasks`

**Both-engine raw counts:** Swagger7 / TypeSpec10; signed gap-3.

**Original identity summaries:** 5 member/path keys; 7 exact-message signatures; 2 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** ConsistentPatchProperties/missing-layout:2; PatchBodyParametersSchema/default:1; PatchBodyParametersSchema/required:3; UnSupportedPatchProperties/reserved-field:1.

**TypeSpec source-check families:** missing:2; required:3; default:4; immutable:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (1 - 0) + (0 - 0) + (6 - 10) = -3.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/cosmos-db/resource-manager/Microsoft.DocumentDB/DocumentDB`

**Both-engine raw counts:** Swagger10 / TypeSpec7; signed gap3.

**Original identity summaries:** 7 member/path keys; 10 exact-message signatures; 3 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/original-message-preserved:2; PatchBodyParametersSchema/required:2; UnSupportedPatchProperties/reserved-field:6.

**TypeSpec source-check families:** immutable:5; required:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 1 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (2 - 0) + (0 - 0) + (8 - 7) = 3.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/dashboard/resource-manager/Microsoft.Dashboard/Dashboard`

**Both-engine raw counts:** Swagger5 / TypeSpec6; signed gap-1.

**Original identity summaries:** 2 member/path keys; 5 exact-message signatures; 3 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/default:4; PatchBodyParametersSchema/required:1.

**TypeSpec source-check families:** required:1; default:5. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (5 - 6) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/databox/resource-manager/Microsoft.DataBox/DataBox`

**Both-engine raw counts:** Swagger11 / TypeSpec20; signed gap-9.

**Original identity summaries:** 2 member/path keys; 11 exact-message signatures; 9 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** ConsistentPatchProperties/missing-layout:1; PatchBodyParametersSchema/default:3; PatchBodyParametersSchema/required:7.

**TypeSpec source-check families:** required:12; default:5; missing:3. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (6 - 0) + (0 - 0) + (5 - 20) = -9.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/datamigration/resource-manager/Microsoft.DataMigration/DataMigration`

**Both-engine raw counts:** Swagger7 / TypeSpec6; signed gap1.

**Original identity summaries:** 5 member/path keys; 7 exact-message signatures; 2 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/required:5; UnSupportedPatchProperties/reserved-field:2.

**TypeSpec source-check families:** required:6. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (3 - 0) + (0 - 0) + (4 - 6) = 1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/desktopvirtualization/resource-manager/Microsoft.DesktopVirtualization/DesktopVirtualization`

**Both-engine raw counts:** Swagger4 / TypeSpec18; signed gap-14.

**Original identity summaries:** 2 member/path keys; 4 exact-message signatures; 2 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/required:4.

**TypeSpec source-check families:** default:1; required:17. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 3 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (4 - 0) + (0 - 0) + (0 - 18) = -14.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/deviceregistry/resource-manager/Microsoft.DeviceRegistry/DeviceRegistry`

**Both-engine raw counts:** Swagger4 / TypeSpec17; signed gap-13.

**Original identity summaries:** 4 member/path keys; 4 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/default:2; PatchBodyParametersSchema/required:2.

**TypeSpec source-check families:** default:15; required:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (4 - 17) = -13.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/discovery/Discovery.Management`

**Both-engine raw counts:** Swagger0 / TypeSpec1; signed gap-1.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 1) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/dnsresolver/resource-manager/Microsoft.Network/DnsResolver`

**Both-engine raw counts:** Swagger2 / TypeSpec3; signed gap-1.

**Original identity summaries:** 2 member/path keys; 2 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** ConsistentPatchProperties/missing-layout:1; PatchBodyParametersSchema/default:1.

**TypeSpec source-check families:** missing:1; default:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (2 - 3) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/domainregistration/resource-manager/Microsoft.DomainRegistration/DomainRegistration`

**Both-engine raw counts:** Swagger16 / TypeSpec1; signed gap15.

**Original identity summaries:** 2 member/path keys; 16 exact-message signatures; 14 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/default:1; PatchBodyParametersSchema/required:14; UnSupportedPatchProperties/reserved-field:1.

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (10 - 0) + (0 - 0) + (6 - 1) = 15.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/domainservices/resource-manager/Microsoft.AAD/DomainServices`

**Both-engine raw counts:** Swagger16 / TypeSpec17; signed gap-1.

**Original identity summaries:** 2 member/path keys; 16 exact-message signatures; 14 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** ConsistentPatchProperties/missing-layout:3; PatchBodyParametersSchema/default:13.

**TypeSpec source-check families:** default:14; missing:3. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (16 - 17) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/dynatrace/resource-manager/Dynatrace.Observability/DynatraceObservability`

**Both-engine raw counts:** Swagger1 / TypeSpec0; signed gap1.

**Original identity summaries:** 1 member/path keys; 1 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** UnSupportedPatchProperties/reserved-field:1.

**TypeSpec source-check families:** . No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (1 - 0) + (0 - 0) + (0 - 0) = 1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/edge/resource-manager/Microsoft.Edge/configurationmanager`

**Both-engine raw counts:** Swagger0 / TypeSpec4; signed gap-4.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:4. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 4) = -4.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/edgeorder/resource-manager/Microsoft.EdgeOrder/EdgeOrder`

**Both-engine raw counts:** Swagger8 / TypeSpec29; signed gap-21.

**Original identity summaries:** 3 member/path keys; 8 exact-message signatures; 5 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** ConsistentPatchProperties/missing-layout:3; PatchBodyParametersSchema/required:5.

**TypeSpec source-check families:** required:5; missing:23; default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (8 - 29) = -21.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/elastic/resource-manager/Microsoft.Elastic/Elastic`

**Both-engine raw counts:** Swagger1 / TypeSpec0; signed gap1.

**Original identity summaries:** 1 member/path keys; 1 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** UnSupportedPatchProperties/reserved-field:1.

**TypeSpec source-check families:** . No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (1 - 0) + (0 - 0) + (0 - 0) = 1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/elasticsan/resource-manager/Microsoft.ElasticSan/ElasticSan`

**Both-engine raw counts:** Swagger0 / TypeSpec1; signed gap-1.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 8 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 1) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/eventgrid/resource-manager/Microsoft.EventGrid/EventGrid`

**Both-engine raw counts:** Swagger117 / TypeSpec200; signed gap-83.

**Original identity summaries:** 45 member/path keys; 117 exact-message signatures; 72 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** ConsistentPatchProperties/missing-layout:55; PatchBodyParametersSchema/default:18; PatchBodyParametersSchema/required:44.

**TypeSpec source-check families:** required:49; default:24; missing:127. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (27 - 0) + (0 - 0) + (90 - 200) = -83.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/eventhub/resource-manager/Microsoft.EventHub/Eventhub`

**Both-engine raw counts:** Swagger5 / TypeSpec4; signed gap1.

**Original identity summaries:** 4 member/path keys; 5 exact-message signatures; 1 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/default:2; PatchBodyParametersSchema/required:2; UnSupportedPatchProperties/reserved-field:1.

**TypeSpec source-check families:** required:2; default:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (1 - 0) + (0 - 0) + (4 - 4) = 1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/help/resource-manager/Microsoft.Help/Help`

**Both-engine raw counts:** Swagger1 / TypeSpec0; signed gap1.

**Original identity summaries:** 1 member/path keys; 1 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** UnSupportedPatchProperties/reserved-field:1.

**TypeSpec source-check families:** . No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (1 - 0) + (0 - 0) + (0 - 0) = 1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/imagebuilder/resource-manager/Microsoft.VirtualMachineImages/ImageBuilder`

**Both-engine raw counts:** Swagger0 / TypeSpec3; signed gap-3.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:3. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 3) = -3.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/informatica/resource-manager/Informatica.DataManagement/Informatica`

**Both-engine raw counts:** Swagger0 / TypeSpec24; signed gap-24.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** missing:24. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 24) = -24.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/iotoperationsmq/resource-manager/Microsoft.IoTOperationsMQ/IoTOperationsMQ`

**Both-engine raw counts:** Swagger55 / TypeSpec69; signed gap-14.

**Original identity summaries:** 9 member/path keys; 55 exact-message signatures; 46 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/default:55.

**TypeSpec source-check families:** default:69. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (5 - 0) + (0 - 0) + (50 - 69) = -14.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/kubernetesconfiguration/resource-manager/Microsoft.KubernetesConfiguration/fluxConfigurations`

**Both-engine raw counts:** Swagger0 / TypeSpec2; signed gap-2.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 2) = -2.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/loadtestservice/resource-manager/Microsoft.LoadTestService/playwright`

**Both-engine raw counts:** Swagger0 / TypeSpec1; signed gap-1.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 1) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/machinelearningservices/resource-manager/Microsoft.MachineLearningServices/MachineLearningServices`

**Both-engine raw counts:** Swagger6 / TypeSpec11; signed gap-5.

**Original identity summaries:** 5 member/path keys; 6 exact-message signatures; 1 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** ConsistentPatchProperties/missing-layout:1; PatchBodyParametersSchema/required:5.

**TypeSpec source-check families:** required:5; missing:3; default:3. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 5 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (6 - 11) = -5.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/managednetworkfabric/resource-manager/Microsoft.ManagedNetworkFabric/ManagedNetworkFabric`

**Both-engine raw counts:** Swagger0 / TypeSpec29; signed gap-29.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** missing:29. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 1 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 29) = -29.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/management/resource-manager/Microsoft.Management/ServiceGroups`

**Both-engine raw counts:** Swagger1 / TypeSpec0; signed gap1.

**Original identity summaries:** 1 member/path keys; 1 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** UnSupportedPatchProperties/reserved-field:1.

**TypeSpec source-check families:** . No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (1 - 0) + (0 - 0) + (0 - 0) = 1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/maps/resource-manager/Microsoft.Maps/Maps`

**Both-engine raw counts:** Swagger2 / TypeSpec3; signed gap-1.

**Original identity summaries:** 2 member/path keys; 2 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/required:2.

**TypeSpec source-check families:** required:2; default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (2 - 3) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/monitor/resource-manager/Microsoft.Insights/Insights/AutoScaleApi`

**Both-engine raw counts:** Swagger2 / TypeSpec6; signed gap-4.

**Original identity summaries:** 1 member/path keys; 2 exact-message signatures; 1 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/required:2.

**TypeSpec source-check families:** required:2; default:4. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (2 - 6) = -4.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/monitor/resource-manager/Microsoft.Insights/Insights/ScheduledQueryRuleApi`

**Both-engine raw counts:** Swagger0 / TypeSpec2; signed gap-2.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 2) = -2.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/monitoringservice/resource-manager/Microsoft.Monitor/PipelineGroups`

**Both-engine raw counts:** Swagger0 / TypeSpec13; signed gap-13.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:13. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 13) = -13.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/mysql/resource-manager/Microsoft.DBforMySQL/FlexibleServers`

**Both-engine raw counts:** Swagger8 / TypeSpec7; signed gap1.

**Original identity summaries:** 3 member/path keys; 8 exact-message signatures; 5 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/default:5; PatchBodyParametersSchema/required:3.

**TypeSpec source-check families:** required:3; default:4. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 1 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (8 - 7) = 1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/netapp/resource-manager/Microsoft.NetApp/NetApp`

**Both-engine raw counts:** Swagger3 / TypeSpec25; signed gap-22.

**Original identity summaries:** 3 member/path keys; 3 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** UnSupportedPatchProperties/reserved-field:3.

**TypeSpec source-check families:** immutable:4; missing:1; default:20. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 1 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (3 - 25) = -22.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/network/resource-manager/Microsoft.Network/Network/Network`

**Both-engine raw counts:** Swagger3 / TypeSpec2; signed gap1.

**Original identity summaries:** 1 member/path keys; 3 exact-message signatures; 2 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** UnSupportedPatchProperties/reserved-field:3.

**TypeSpec source-check families:** immutable:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (3 - 2) = 1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/newrelic/resource-manager/NewRelic.Observability/NewRelicObservability`

**Both-engine raw counts:** Swagger1 / TypeSpec0; signed gap1.

**Original identity summaries:** 1 member/path keys; 1 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** UnSupportedPatchProperties/reserved-field:1.

**TypeSpec source-check families:** . No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 2 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (1 - 0) + (0 - 0) + (0 - 0) = 1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/notificationhubs/resource-manager/Microsoft.NotificationHubs/NotificationHubs`

**Both-engine raw counts:** Swagger42 / TypeSpec57; signed gap-15.

**Original identity summaries:** 5 member/path keys; 42 exact-message signatures; 37 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/default:2; PatchBodyParametersSchema/required:39; UnSupportedPatchProperties/reserved-field:1.

**TypeSpec source-check families:** required:55; immutable:1; default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (8 - 0) + (0 - 0) + (34 - 57) = -15.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/operationalinsights/resource-manager/Microsoft.OperationalInsights/OperationalInsights`

**Both-engine raw counts:** Swagger7 / TypeSpec5; signed gap2.

**Original identity summaries:** 4 member/path keys; 7 exact-message signatures; 3 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/default:2; PatchBodyParametersSchema/required:3; UnSupportedPatchProperties/reserved-field:2.

**TypeSpec source-check families:** required:3; default:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (3 - 0) + (0 - 0) + (4 - 5) = 2.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/oracle/resource-manager/Oracle.Database/OracleDatabase`

**Both-engine raw counts:** Swagger0 / TypeSpec7; signed gap-7.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:7. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 7) = -7.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/postgresql/resource-manager/Microsoft.DBforPostgreSQL/PostgreSql`

**Both-engine raw counts:** Swagger0 / TypeSpec3; signed gap-3.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:3. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 2 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 3) = -3.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/programmableconnectivity/ProgrammableConnectivity.Management`

**Both-engine raw counts:** Swagger0 / TypeSpec6; signed gap-6.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** required:6. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 6) = -6.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/purview/resource-manager/Microsoft.Purview/Purview`

**Both-engine raw counts:** Swagger4 / TypeSpec3; signed gap1.

**Original identity summaries:** 2 member/path keys; 4 exact-message signatures; 2 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/default:3; UnSupportedPatchProperties/reserved-field:1.

**TypeSpec source-check families:** default:3. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (2 - 0) + (0 - 0) + (2 - 3) = 1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/recoveryservicesbackup/resource-manager/Microsoft.RecoveryServices/RecoveryServicesBackup`

**Both-engine raw counts:** Swagger2 / TypeSpec1; signed gap1.

**Original identity summaries:** 2 member/path keys; 2 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** UnSupportedPatchProperties/reserved-field:2.

**TypeSpec source-check families:** missing:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (2 - 0) + (0 - 0) + (0 - 1) = 1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/recoveryservicesdatareplication/resource-manager/Microsoft.DataReplication/DataReplication`

**Both-engine raw counts:** Swagger3 / TypeSpec1; signed gap2.

**Original identity summaries:** 2 member/path keys; 3 exact-message signatures; 1 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/required:3.

**TypeSpec source-check families:** required:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (3 - 1) = 2.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/redhatopenshift/resource-manager/Microsoft.RedHatOpenShift/hcpopenshiftclusters`

**Both-engine raw counts:** Swagger0 / TypeSpec1; signed gap-1.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 1) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/redis/resource-manager/Microsoft.Cache/Redis`

**Both-engine raw counts:** Swagger3 / TypeSpec5; signed gap-2.

**Original identity summaries:** 1 member/path keys; 3 exact-message signatures; 2 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/required:3.

**TypeSpec source-check families:** required:3; default:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (3 - 5) = -2.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/redisenterprise/resource-manager/Microsoft.Cache/RedisEnterprise`

**Both-engine raw counts:** Swagger3 / TypeSpec1; signed gap2.

**Original identity summaries:** 3 member/path keys; 3 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/required:1; UnSupportedPatchProperties/reserved-field:2.

**TypeSpec source-check families:** required:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (2 - 0) + (0 - 0) + (1 - 1) = 2.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/reservations/resource-manager/Microsoft.Capacity/Reservations/Reservations`

**Both-engine raw counts:** Swagger1 / TypeSpec3; signed gap-2.

**Original identity summaries:** 1 member/path keys; 1 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** ConsistentPatchProperties/missing-layout:1.

**TypeSpec source-check families:** missing:1; default:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (1 - 3) = -2.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/resources/resource-manager/Microsoft.Authorization/policy`

**Both-engine raw counts:** Swagger1 / TypeSpec2; signed gap-1.

**Original identity summaries:** 1 member/path keys; 1 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** UnSupportedPatchProperties/reserved-field:1.

**TypeSpec source-check families:** immutable:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (1 - 2) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/resources/resource-manager/Microsoft.Resources/resources`

**Both-engine raw counts:** Swagger4 / TypeSpec5; signed gap-1.

**Original identity summaries:** 4 member/path keys; 4 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** ConsistentPatchProperties/missing-layout:1; UnSupportedPatchProperties/reserved-field:3.

**TypeSpec source-check families:** immutable:3; missing:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (4 - 5) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/search/resource-manager/Microsoft.Search/Search`

**Both-engine raw counts:** Swagger5 / TypeSpec39; signed gap-34.

**Original identity summaries:** 2 member/path keys; 5 exact-message signatures; 3 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/default:4; UnSupportedPatchProperties/reserved-field:1.

**TypeSpec source-check families:** default:8; required:4; missing:27. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (1 - 0) + (0 - 0) + (4 - 39) = -34.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

**Specific source/policy limits:** Actual comparison is retained but non-object/union/visibility/parent-leaf or multiple-GET context remains unresolved.

### Project `specification/security/resource-manager/Microsoft.Security/Security/IoTSecurityAPI`

**Both-engine raw counts:** Swagger2 / TypeSpec3; signed gap-1.

**Original identity summaries:** 1 member/path keys; 2 exact-message signatures; 1 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/required:2.

**TypeSpec source-check families:** required:2; default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (2 - 3) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/security/resource-manager/Microsoft.Security/Security/SecurityConnectorsDevOpsAPI`

**Both-engine raw counts:** Swagger4 / TypeSpec0; signed gap4.

**Original identity summaries:** 4 member/path keys; 4 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** UnSupportedPatchProperties/reserved-field:4.

**TypeSpec source-check families:** . No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (4 - 0) + (0 - 0) + (0 - 0) = 4.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/servicefabric/resource-manager/Microsoft.ServiceFabric/ServiceFabric`

**Both-engine raw counts:** Swagger15 / TypeSpec29; signed gap-14.

**Original identity summaries:** 3 member/path keys; 15 exact-message signatures; 12 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/default:2; PatchBodyParametersSchema/required:13.

**TypeSpec source-check families:** required:14; default:15. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 2 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (1 - 0) + (0 - 0) + (14 - 29) = -14.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/signalr/resource-manager/Microsoft.SignalRService/SignalRService`

**Both-engine raw counts:** Swagger13 / TypeSpec12; signed gap1.

**Original identity summaries:** 8 member/path keys; 13 exact-message signatures; 5 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/default:7; PatchBodyParametersSchema/required:4; UnSupportedPatchProperties/reserved-field:2.

**TypeSpec source-check families:** default:10; required:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (2 - 0) + (0 - 0) + (11 - 12) = 1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/solutions/resource-manager/Microsoft.Solutions/Solutions`

**Both-engine raw counts:** Swagger12 / TypeSpec6; signed gap6.

**Original identity summaries:** 6 member/path keys; 12 exact-message signatures; 6 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/required:8; UnSupportedPatchProperties/reserved-field:4.

**TypeSpec source-check families:** required:4; immutable:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (4 - 0) + (0 - 0) + (8 - 6) = 6.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/sql/resource-manager/Microsoft.Sql/SQL`

**Both-engine raw counts:** Swagger47 / TypeSpec17; signed gap30.

**Original identity summaries:** 20 member/path keys; 47 exact-message signatures; 27 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** ConsistentPatchProperties/missing-layout:4; PatchBodyParametersSchema/original-message-preserved:23; PatchBodyParametersSchema/required:19; UnSupportedPatchProperties/reserved-field:1.

**TypeSpec source-check families:** required:13; missing:4. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (4 - 0) + (0 - 0) + (43 - 17) = 30.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/standbypool/resource-manager/Microsoft.StandbyPool/StandbyPool`

**Both-engine raw counts:** Swagger4 / TypeSpec6; signed gap-2.

**Original identity summaries:** 2 member/path keys; 4 exact-message signatures; 2 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/required:4.

**TypeSpec source-check families:** required:6. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (4 - 6) = -2.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/storage/resource-manager/Microsoft.Storage/Storage`

**Both-engine raw counts:** Swagger14 / TypeSpec15; signed gap-1.

**Original identity summaries:** 4 member/path keys; 14 exact-message signatures; 10 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/default:5; PatchBodyParametersSchema/required:9.

**TypeSpec source-check families:** required:9; default:6. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 8 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (2 - 0) + (0 - 0) + (12 - 15) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/storageactions/resource-manager/Microsoft.StorageActions/StorageActions`

**Both-engine raw counts:** Swagger3 / TypeSpec4; signed gap-1.

**Original identity summaries:** 1 member/path keys; 3 exact-message signatures; 2 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/required:3.

**TypeSpec source-check families:** required:4. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (1 - 0) + (0 - 0) + (2 - 4) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/storagecache/resource-manager/Microsoft.StorageCache/StorageCache`

**Both-engine raw counts:** Swagger13 / TypeSpec15; signed gap-2.

**Original identity summaries:** 3 member/path keys; 13 exact-message signatures; 10 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/default:3; PatchBodyParametersSchema/required:9; UnSupportedPatchProperties/reserved-field:1.

**TypeSpec source-check families:** required:9; default:6. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 3 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (1 - 0) + (0 - 0) + (12 - 15) = -2.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/storagemover/resource-manager/Microsoft.StorageMover/StorageMover`

**Both-engine raw counts:** Swagger1 / TypeSpec3; signed gap-2.

**Original identity summaries:** 1 member/path keys; 1 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/required:1.

**TypeSpec source-check families:** default:3. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (1 - 3) = -2.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/support/resource-manager/Microsoft.Support/Support`

**Both-engine raw counts:** Swagger12 / TypeSpec32; signed gap-20.

**Original identity summaries:** 2 member/path keys; 12 exact-message signatures; 10 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** ConsistentPatchProperties/missing-layout:12.

**TypeSpec source-check families:** missing:32. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (12 - 32) = -20.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/web/resource-manager/Microsoft.Web/AppService`

**Both-engine raw counts:** Swagger19 / TypeSpec31; signed gap-12.

**Original identity summaries:** 7 member/path keys; 19 exact-message signatures; 12 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/default:9; PatchBodyParametersSchema/required:10.

**TypeSpec source-check families:** required:8; default:23. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (1 - 0) + (0 - 0) + (18 - 31) = -12.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/webpubsub/resource-manager/Microsoft.SignalRService/SignalRService`

**Both-engine raw counts:** Swagger12 / TypeSpec11; signed gap1.

**Original identity summaries:** 8 member/path keys; 12 exact-message signatures; 4 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/default:6; PatchBodyParametersSchema/required:4; UnSupportedPatchProperties/reserved-field:2.

**TypeSpec source-check families:** default:9; required:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (2 - 0) + (0 - 0) + (10 - 11) = 1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/workloads/resource-manager/Microsoft.Workloads/SAPDiscoverySites`

**Both-engine raw counts:** Swagger1 / TypeSpec0; signed gap1.

**Original identity summaries:** 1 member/path keys; 1 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** PatchBodyParametersSchema/required:1.

**TypeSpec source-check families:** . No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (1 - 0) = 1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.
