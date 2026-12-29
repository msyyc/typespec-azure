# Bounded signed cause ledger: xms-secret-in-response

## Counting and identity limits

This ledger preserves every original member/JSON-path/exact-message occurrence and every distinct TypeSpec event. Report-signature multiplicity is bookkeeping, not semantic-instance deduplication. PATCH has distinct messages at shared JSON paths; these are never counted as repetition. A zero residual is not an exact match. Original policy-pending and source-only scope terms are not false-positive or approval claims.

The [complete two-sided inventory](signed-cause-ledger.json) retains every original reported input/source document, check/message and canonical TypeSpec event/source-owner reference. The [full semantic case ledger](complete-cases.json) contains its source/HTTP/predicate witnesses. [Historical smoke source/schema examples](smoke-4-assessment.md) remain examples, not a complete-population gate.

## Every differing project

| Project | Swagger raw | TypeSpec scoped raw | Signed raw gap | Signature repeat term | Swagger FP term | Original policy term | TypeSpec scope/policy term | Residual operands | Signed residual |
| ------- | ----------: | ------------------: | -------------: | --------------------: | --------------: | -------------------: | -------------------------: | ----------------- | --------------: |

| `specification/apimanagement/resource-manager/Microsoft.ApiManagement/AIGateway` | 0 | 1 | -1 | 0 | 0 | 0 | 0 | 0 - 1 | -1 |

| `specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement` | 19 | 6 | 13 | 0 | 10 | 0 | 0 | 9 - 6 | 3 |

| `specification/app/resource-manager/Microsoft.App/ContainerApps` | 3 | 2 | 1 | 0 | 0 | 0 | 0 | 3 - 2 | 1 |

| `specification/appcomplianceautomation/resource-manager/Microsoft.AppComplianceAutomation/AppComplianceAutomation` | 3 | 1 | 2 | 0 | 0 | 0 | 0 | 3 - 1 | 2 |

| `specification/appconfiguration/resource-manager/Microsoft.AppConfiguration/AppConfiguration` | 0 | 2 | -2 | 0 | 0 | 0 | 0 | 0 - 2 | -2 |

| `specification/applicationinsights/resource-manager/Microsoft.Insights/ApplicationInsights/Components` | 4 | 2 | 2 | 0 | 0 | 0 | 0 | 4 - 2 | 2 |

| `specification/automation/resource-manager/Microsoft.Automation/Automation` | 2 | 0 | 2 | 0 | 2 | 0 | 0 | 0 - 0 | 0 |

| `specification/awsconnector/ApiGatewayRestApi.Management` | 0 | 1 | -1 | 0 | 0 | 0 | 0 | 0 - 1 | -1 |

| `specification/awsconnector/AutoScalingAutoScalingGroup.Management` | 0 | 1 | -1 | 0 | 0 | 0 | 0 | 0 - 1 | -1 |

| `specification/awsconnector/CodeBuildProject.Management` | 2 | 3 | -1 | 0 | 0 | 0 | 0 | 2 - 3 | -1 |

| `specification/awsconnector/EksNodegroup.Management` | 1 | 2 | -1 | 0 | 0 | 0 | 0 | 1 - 2 | -1 |

| `specification/azureresiliencemanagement/resource-manager/Microsoft.AzureResilienceManagement/AzureResilienceManagement` | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 0 - 0 | 0 |

| `specification/botservice/resource-manager/Microsoft.BotService/BotService` | 18 | 9 | 9 | 0 | 1 | 0 | 0 | 17 - 9 | 8 |

| `specification/carbon/resource-manager/Microsoft.Carbon/Carbon` | 3 | 1 | 2 | 0 | 2 | 0 | 0 | 1 - 1 | 0 |

| `specification/certificateregistration/resource-manager/Microsoft.CertificateRegistration/CertificateRegistration` | 4 | 1 | 3 | 0 | 2 | 0 | 0 | 2 - 1 | 1 |

| `specification/cognitiveservices/resource-manager/Microsoft.CognitiveServices/CognitiveServices` | 0 | 1 | -1 | 0 | 0 | 0 | 0 | 0 - 1 | -1 |

| `specification/compute/resource-manager/Microsoft.Compute/Compute/Compute` | 5 | 2 | 3 | 0 | 0 | 0 | 0 | 5 - 2 | 3 |

| `specification/confidentialledger/resource-manager/Microsoft.ConfidentialLedger/ConfidentialLedger` | 0 | 1 | -1 | 0 | 0 | 0 | 0 | 0 - 1 | -1 |

| `specification/containerregistry/resource-manager/Microsoft.ContainerRegistry/RegistryTasks` | 9 | 6 | 3 | 0 | 2 | 0 | 0 | 7 - 6 | 1 |

| `specification/containerservice/resource-manager/Microsoft.ContainerService/aks` | 0 | 2 | -2 | 0 | 0 | 0 | 0 | 0 - 2 | -2 |

| `specification/containerservice/resource-manager/Microsoft.ContainerService/fleet` | 0 | 3 | -3 | 0 | 0 | 0 | 0 | 0 - 3 | -3 |

| `specification/cosmos-db/resource-manager/Microsoft.DocumentDB/DocumentDB` | 5 | 4 | 1 | 0 | 0 | 0 | 0 | 5 - 4 | 1 |

| `specification/databox/resource-manager/Microsoft.DataBox/DataBox` | 13 | 14 | -1 | 0 | 0 | 0 | 0 | 13 - 14 | -1 |

| `specification/databoxedge/resource-manager/Microsoft.DataBoxEdge/DataBoxEdge` | 4 | 2 | 2 | 0 | 0 | 0 | 0 | 4 - 2 | 2 |

| `specification/datadog/resource-manager/Microsoft.Datadog/Datadog` | 0 | 2 | -2 | 0 | 0 | 0 | 0 | 0 - 2 | -2 |

| `specification/datafactory/resource-manager/Microsoft.DataFactory/DataFactory` | 119 | 117 | 2 | 0 | 2 | 0 | 0 | 117 - 117 | 0 |

| `specification/datamigration/resource-manager/Microsoft.DataMigration/DataMigration` | 2 | 5 | -3 | 0 | 0 | 0 | 0 | 2 - 5 | -3 |

| `specification/developerhub/resource-manager/Microsoft.DevHub/DeveloperHub` | 2 | 4 | -2 | 0 | 0 | 0 | 0 | 2 - 4 | -2 |

| `specification/deviceregistry/resource-manager/Microsoft.DeviceRegistry/DeviceRegistry` | 4 | 3 | 1 | 0 | 2 | 0 | 0 | 2 - 3 | -1 |

| `specification/devtestlabs/resource-manager/Microsoft.DevTestLab/DevTestLabs` | 6 | 3 | 3 | 0 | 0 | 0 | 0 | 6 - 3 | 3 |

| `specification/eventgrid/resource-manager/Microsoft.EventGrid/EventGrid` | 0 | 3 | -3 | 0 | 0 | 0 | 0 | 0 - 3 | -3 |

| `specification/extendedlocation/resource-manager/Microsoft.ExtendedLocation/CustomLocations` | 0 | 1 | -1 | 0 | 0 | 0 | 0 | 0 - 1 | -1 |

| `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/CloudFunction` | 1 | 4 | -3 | 0 | 0 | 0 | 0 | 1 - 4 | -3 |

| `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/ComputeInstance` | 0 | 2 | -2 | 0 | 0 | 0 | 0 | 0 - 2 | -2 |

| `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/ContainerClusters` | 2 | 5 | -3 | 0 | 0 | 0 | 0 | 2 - 5 | -3 |

| `specification/hanaonazure/resource-manager/Microsoft.HanaOnAzure/HanaOnAzure` | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 2 - 1 | 1 |

| `specification/hdinsight/resource-manager/Microsoft.HDInsight/HDInsight` | 8 | 5 | 3 | 0 | 5 | 0 | 0 | 3 - 5 | -2 |

| `specification/hybridkubernetes/resource-manager/Microsoft.Kubernetes/HybridKubernetes` | 0 | 1 | -1 | 0 | 0 | 0 | 0 | 0 - 1 | -1 |

| `specification/informatica/resource-manager/Informatica.DataManagement/Informatica` | 2 | 1 | 1 | 0 | 1 | 0 | 0 | 1 - 1 | 0 |

| `specification/iothub/resource-manager/Microsoft.Devices/IoTHub` | 2 | 3 | -1 | 0 | 0 | 0 | 0 | 2 - 3 | -1 |

| `specification/iotoperations/resource-manager/Microsoft.IoTOperations/IoTOperations` | 1 | 12 | -11 | 0 | 0 | 0 | 0 | 1 - 12 | -11 |

| `specification/iotoperationsmq/resource-manager/Microsoft.IoTOperationsMQ/IoTOperationsMQ` | 0 | 2 | -2 | 0 | 0 | 0 | 0 | 0 - 2 | -2 |

| `specification/keyvault/resource-manager/Microsoft.KeyVault/KeyVault` | 0 | 1 | -1 | 0 | 0 | 0 | 0 | 0 - 1 | -1 |

| `specification/kubernetesconfiguration/resource-manager/Microsoft.KubernetesConfiguration/fluxConfigurations` | 2 | 0 | 2 | 0 | 1 | 0 | 0 | 1 - 0 | 1 |

| `specification/kubernetesconfiguration/resource-manager/Microsoft.KubernetesConfiguration/kubernetesResources` | 0 | 2 | -2 | 0 | 0 | 0 | 0 | 0 - 2 | -2 |

| `specification/machinelearningservices/resource-manager/Microsoft.MachineLearningServices/MachineLearningServices` | 3 | 1 | 2 | 0 | 1 | 0 | 0 | 2 - 1 | 1 |

| `specification/managednetworkfabric/resource-manager/Microsoft.ManagedNetworkFabric/ManagedNetworkFabric` | 0 | 1 | -1 | 0 | 0 | 0 | 0 | 0 - 1 | -1 |

| `specification/migrate/resource-manager/Microsoft.Migrate/AKSAssessments` | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 0 - 0 | 0 |

| `specification/migrate/resource-manager/Microsoft.Migrate/AssessmentProjects` | 0 | 1 | -1 | 0 | 0 | 0 | 0 | 0 - 1 | -1 |

| `specification/migrate/resource-manager/Microsoft.Migrate/AvsAssessments` | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 0 - 0 | 0 |

| `specification/migrate/resource-manager/Microsoft.Migrate/HeterogenousAssessments` | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 0 - 0 | 0 |

| `specification/migrate/resource-manager/Microsoft.Migrate/MachineAssessments` | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 0 - 0 | 0 |

| `specification/migrate/resource-manager/Microsoft.Migrate/WebAppAssessments` | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 0 - 0 | 0 |

| `specification/migrate/resource-manager/Microsoft.Migrate/WebAppCompoundAssessments` | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 0 - 0 | 0 |

| `specification/netapp/resource-manager/Microsoft.NetApp/NetApp` | 4 | 1 | 3 | 0 | 1 | 0 | 0 | 3 - 1 | 2 |

| `specification/network/resource-manager/Microsoft.Network/Network/Network` | 267 | 21 | 246 | 230 | 3 | 0 | 0 | 34 - 21 | 13 |

| `specification/operationalinsights/resource-manager/Microsoft.OperationalInsights/OperationalInsights` | 2 | 3 | -1 | 0 | 0 | 0 | 0 | 2 - 3 | -1 |

| `specification/paloaltonetworks/resource-manager/PaloAltoNetworks.Cloudngfw/Cloudngfw` | 3 | 4 | -1 | 0 | 0 | 0 | 0 | 3 - 4 | -1 |

| `specification/peering/resource-manager/Microsoft.Peering/Peering` | 7 | 5 | 2 | 0 | 0 | 0 | 0 | 7 - 5 | 2 |

| `specification/purestorage/resource-manager/PureStorage.Block/PureStorageBlock` | 0 | 1 | -1 | 0 | 0 | 0 | 0 | 0 - 1 | -1 |

| `specification/recoveryservices/resource-manager/Microsoft.RecoveryServices/RecoveryServices` | 4 | 2 | 2 | 0 | 0 | 0 | 0 | 4 - 2 | 2 |

| `specification/recoveryservicesbackup/resource-manager/Microsoft.RecoveryServices/RecoveryServicesBackup` | 2 | 3 | -1 | 0 | 0 | 0 | 0 | 2 - 3 | -1 |

| `specification/redhatopenshift/resource-manager/Microsoft.RedHatOpenShift/hcpopenshiftclusters` | 0 | 1 | -1 | 0 | 0 | 0 | 0 | 0 - 1 | -1 |

| `specification/resourceconnector/resource-manager/Microsoft.ResourceConnector/ResourceConnector` | 2 | 3 | -1 | 0 | 0 | 0 | 0 | 2 - 3 | -1 |

| `specification/resourcegraph/resource-manager/Microsoft.ResourceGraph/ResourceGraph/ResourceChanges` | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 0 - 0 | 0 |

| `specification/resourcegraph/resource-manager/Microsoft.ResourceGraph/ResourceGraph/ResourceGraphApi` | 2 | 1 | 1 | 0 | 1 | 0 | 0 | 1 - 1 | 0 |

| `specification/resourcegraph/resource-manager/Microsoft.ResourceGraph/ResourceGraph/ResourceHistory` | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 0 - 0 | 0 |

| `specification/resources/resource-manager/Microsoft.Authorization/policy` | 0 | 1 | -1 | 0 | 0 | 0 | 0 | 0 - 1 | -1 |

| `specification/search/resource-manager/Microsoft.Search/Search` | 2 | 3 | -1 | 0 | 0 | 0 | 0 | 2 - 3 | -1 |

| `specification/security/resource-manager/Microsoft.Security/Security/AlertsAPI` | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 2 - 1 | 1 |

| `specification/security/resource-manager/Microsoft.Security/Security/SecurityStandardsAPI` | 4 | 3 | 1 | 0 | 0 | 0 | 0 | 4 - 3 | 1 |

| `specification/security/resource-manager/Microsoft.Security/Security/StandardsAPI` | 0 | 2 | -2 | 0 | 0 | 0 | 0 | 0 - 2 | -2 |

| `specification/securityinsights/resource-manager/Microsoft.SecurityInsights/SecurityInsights` | 7 | 5 | 2 | 0 | 3 | 0 | 0 | 4 - 5 | -1 |

| `specification/signalr/resource-manager/Microsoft.SignalRService/SignalRService` | 0 | 1 | -1 | 0 | 0 | 0 | 0 | 0 - 1 | -1 |

| `specification/sql/resource-manager/Microsoft.Sql/SQL` | 800 | 15 | 785 | 770 | 22 | 0 | -9 | 8 - 6 | 2 |

| `specification/sqlvirtualmachine/resource-manager/Microsoft.SqlVirtualMachine/SqlVirtualMachine` | 7 | 8 | -1 | 0 | 4 | 0 | -5 | 3 - 3 | 0 |

| `specification/storage/resource-manager/Microsoft.Storage/Storage` | 2 | 3 | -1 | 0 | 0 | 0 | 0 | 2 - 3 | -1 |

| `specification/trafficmanager/resource-manager/Microsoft.Network/TrafficManager` | 0 | 1 | -1 | 0 | 0 | 0 | 0 | 0 - 1 | -1 |

| `specification/vmware/resource-manager/Microsoft.AVS/AVS` | 7 | 4 | 3 | 0 | 0 | 0 | 0 | 7 - 4 | 3 |

| `specification/web/resource-manager/Microsoft.Web/AppService` | 34 | 27 | 7 | 0 | 4 | 0 | 0 | 30 - 27 | 3 |

| `specification/webpubsub/resource-manager/Microsoft.SignalRService/SignalRService` | 0 | 1 | -1 | 0 | 0 | 0 | 0 | 0 - 1 | -1 |

### Project `specification/apimanagement/resource-manager/Microsoft.ApiManagement/AIGateway`

**Both-engine raw counts:** Swagger0 / TypeSpec1; signed gap-1.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 1) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement`

**Both-engine raw counts:** Swagger19 / TypeSpec6; signed gap13.

**Original identity summaries:** 19 member/path keys; 19 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:19.

**TypeSpec source-check families:** default:6. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (10 - 0) + (0 - 0) + (0 - 0) + (9 - 6) = 13.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/app/resource-manager/Microsoft.App/ContainerApps`

**Both-engine raw counts:** Swagger3 / TypeSpec2; signed gap1.

**Original identity summaries:** 3 member/path keys; 3 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:3.

**TypeSpec source-check families:** default:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (3 - 2) = 1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/appcomplianceautomation/resource-manager/Microsoft.AppComplianceAutomation/AppComplianceAutomation`

**Both-engine raw counts:** Swagger3 / TypeSpec1; signed gap2.

**Original identity summaries:** 3 member/path keys; 3 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:3.

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (3 - 1) = 2.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/appconfiguration/resource-manager/Microsoft.AppConfiguration/AppConfiguration`

**Both-engine raw counts:** Swagger0 / TypeSpec2; signed gap-2.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 2) = -2.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/applicationinsights/resource-manager/Microsoft.Insights/ApplicationInsights/Components`

**Both-engine raw counts:** Swagger4 / TypeSpec2; signed gap2.

**Original identity summaries:** 4 member/path keys; 4 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:4.

**TypeSpec source-check families:** default:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (4 - 2) = 2.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/automation/resource-manager/Microsoft.Automation/Automation`

**Both-engine raw counts:** Swagger2 / TypeSpec0; signed gap2.

**Original identity summaries:** 2 member/path keys; 2 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:2.

**TypeSpec source-check families:** . No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (2 - 0) + (0 - 0) + (0 - 0) + (0 - 0) = 2.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/awsconnector/ApiGatewayRestApi.Management`

**Both-engine raw counts:** Swagger0 / TypeSpec1; signed gap-1.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 1) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/awsconnector/AutoScalingAutoScalingGroup.Management`

**Both-engine raw counts:** Swagger0 / TypeSpec1; signed gap-1.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 1) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/awsconnector/CodeBuildProject.Management`

**Both-engine raw counts:** Swagger2 / TypeSpec3; signed gap-1.

**Original identity summaries:** 2 member/path keys; 2 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:2.

**TypeSpec source-check families:** default:3. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (2 - 3) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/awsconnector/EksNodegroup.Management`

**Both-engine raw counts:** Swagger1 / TypeSpec2; signed gap-1.

**Original identity summaries:** 1 member/path keys; 1 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:1.

**TypeSpec source-check families:** default:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (1 - 2) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/azureresiliencemanagement/resource-manager/Microsoft.AzureResilienceManagement/AzureResilienceManagement`

**Both-engine raw counts:** Swagger1 / TypeSpec0; signed gap1.

**Original identity summaries:** 1 member/path keys; 1 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:1.

**TypeSpec source-check families:** . No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (1 - 0) + (0 - 0) + (0 - 0) + (0 - 0) = 1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/botservice/resource-manager/Microsoft.BotService/BotService`

**Both-engine raw counts:** Swagger18 / TypeSpec9; signed gap9.

**Original identity summaries:** 18 member/path keys; 18 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:18.

**TypeSpec source-check families:** default:9. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (1 - 0) + (0 - 0) + (0 - 0) + (17 - 9) = 9.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/carbon/resource-manager/Microsoft.Carbon/Carbon`

**Both-engine raw counts:** Swagger3 / TypeSpec1; signed gap2.

**Original identity summaries:** 3 member/path keys; 3 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:3.

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (2 - 0) + (0 - 0) + (0 - 0) + (1 - 1) = 2.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/certificateregistration/resource-manager/Microsoft.CertificateRegistration/CertificateRegistration`

**Both-engine raw counts:** Swagger4 / TypeSpec1; signed gap3.

**Original identity summaries:** 4 member/path keys; 4 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:4.

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (2 - 0) + (0 - 0) + (0 - 0) + (2 - 1) = 3.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/cognitiveservices/resource-manager/Microsoft.CognitiveServices/CognitiveServices`

**Both-engine raw counts:** Swagger0 / TypeSpec1; signed gap-1.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 1) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/compute/resource-manager/Microsoft.Compute/Compute/Compute`

**Both-engine raw counts:** Swagger5 / TypeSpec2; signed gap3.

**Original identity summaries:** 5 member/path keys; 5 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:5.

**TypeSpec source-check families:** default:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (5 - 2) = 3.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/confidentialledger/resource-manager/Microsoft.ConfidentialLedger/ConfidentialLedger`

**Both-engine raw counts:** Swagger0 / TypeSpec1; signed gap-1.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 1) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/containerregistry/resource-manager/Microsoft.ContainerRegistry/RegistryTasks`

**Both-engine raw counts:** Swagger9 / TypeSpec6; signed gap3.

**Original identity summaries:** 9 member/path keys; 9 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:9.

**TypeSpec source-check families:** default:6. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (2 - 0) + (0 - 0) + (0 - 0) + (7 - 6) = 3.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/containerservice/resource-manager/Microsoft.ContainerService/aks`

**Both-engine raw counts:** Swagger0 / TypeSpec2; signed gap-2.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 2) = -2.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/containerservice/resource-manager/Microsoft.ContainerService/fleet`

**Both-engine raw counts:** Swagger0 / TypeSpec3; signed gap-3.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:3. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 3) = -3.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/cosmos-db/resource-manager/Microsoft.DocumentDB/DocumentDB`

**Both-engine raw counts:** Swagger5 / TypeSpec4; signed gap1.

**Original identity summaries:** 5 member/path keys; 5 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:5.

**TypeSpec source-check families:** default:4. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (5 - 4) = 1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/databox/resource-manager/Microsoft.DataBox/DataBox`

**Both-engine raw counts:** Swagger13 / TypeSpec14; signed gap-1.

**Original identity summaries:** 13 member/path keys; 13 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:13.

**TypeSpec source-check families:** default:14. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (13 - 14) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/databoxedge/resource-manager/Microsoft.DataBoxEdge/DataBoxEdge`

**Both-engine raw counts:** Swagger4 / TypeSpec2; signed gap2.

**Original identity summaries:** 4 member/path keys; 4 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:4.

**TypeSpec source-check families:** default:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (4 - 2) = 2.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/datadog/resource-manager/Microsoft.Datadog/Datadog`

**Both-engine raw counts:** Swagger0 / TypeSpec2; signed gap-2.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 2) = -2.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/datafactory/resource-manager/Microsoft.DataFactory/DataFactory`

**Both-engine raw counts:** Swagger119 / TypeSpec117; signed gap2.

**Original identity summaries:** 119 member/path keys; 119 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:119.

**TypeSpec source-check families:** default:117. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (2 - 0) + (0 - 0) + (0 - 0) + (117 - 117) = 2.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/datamigration/resource-manager/Microsoft.DataMigration/DataMigration`

**Both-engine raw counts:** Swagger2 / TypeSpec5; signed gap-3.

**Original identity summaries:** 2 member/path keys; 2 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:2.

**TypeSpec source-check families:** default:5. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (2 - 5) = -3.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/developerhub/resource-manager/Microsoft.DevHub/DeveloperHub`

**Both-engine raw counts:** Swagger2 / TypeSpec4; signed gap-2.

**Original identity summaries:** 2 member/path keys; 2 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:2.

**TypeSpec source-check families:** default:4. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (2 - 4) = -2.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/deviceregistry/resource-manager/Microsoft.DeviceRegistry/DeviceRegistry`

**Both-engine raw counts:** Swagger4 / TypeSpec3; signed gap1.

**Original identity summaries:** 4 member/path keys; 4 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:4.

**TypeSpec source-check families:** default:3. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (2 - 0) + (0 - 0) + (0 - 0) + (2 - 3) = 1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/devtestlabs/resource-manager/Microsoft.DevTestLab/DevTestLabs`

**Both-engine raw counts:** Swagger6 / TypeSpec3; signed gap3.

**Original identity summaries:** 6 member/path keys; 6 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:6.

**TypeSpec source-check families:** default:3. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (6 - 3) = 3.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/eventgrid/resource-manager/Microsoft.EventGrid/EventGrid`

**Both-engine raw counts:** Swagger0 / TypeSpec3; signed gap-3.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:3. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 3) = -3.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/extendedlocation/resource-manager/Microsoft.ExtendedLocation/CustomLocations`

**Both-engine raw counts:** Swagger0 / TypeSpec1; signed gap-1.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 1) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/CloudFunction`

**Both-engine raw counts:** Swagger1 / TypeSpec4; signed gap-3.

**Original identity summaries:** 1 member/path keys; 1 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:1.

**TypeSpec source-check families:** default:4. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (1 - 4) = -3.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/ComputeInstance`

**Both-engine raw counts:** Swagger0 / TypeSpec2; signed gap-2.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 2) = -2.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/ContainerClusters`

**Both-engine raw counts:** Swagger2 / TypeSpec5; signed gap-3.

**Original identity summaries:** 2 member/path keys; 2 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:2.

**TypeSpec source-check families:** default:5. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (2 - 5) = -3.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/hanaonazure/resource-manager/Microsoft.HanaOnAzure/HanaOnAzure`

**Both-engine raw counts:** Swagger2 / TypeSpec1; signed gap1.

**Original identity summaries:** 2 member/path keys; 2 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:2.

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (2 - 1) = 1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/hdinsight/resource-manager/Microsoft.HDInsight/HDInsight`

**Both-engine raw counts:** Swagger8 / TypeSpec5; signed gap3.

**Original identity summaries:** 8 member/path keys; 8 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:8.

**TypeSpec source-check families:** default:5. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (5 - 0) + (0 - 0) + (0 - 0) + (3 - 5) = 3.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/hybridkubernetes/resource-manager/Microsoft.Kubernetes/HybridKubernetes`

**Both-engine raw counts:** Swagger0 / TypeSpec1; signed gap-1.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 1) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/informatica/resource-manager/Informatica.DataManagement/Informatica`

**Both-engine raw counts:** Swagger2 / TypeSpec1; signed gap1.

**Original identity summaries:** 2 member/path keys; 2 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:2.

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (1 - 0) + (0 - 0) + (0 - 0) + (1 - 1) = 1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/iothub/resource-manager/Microsoft.Devices/IoTHub`

**Both-engine raw counts:** Swagger2 / TypeSpec3; signed gap-1.

**Original identity summaries:** 2 member/path keys; 2 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:2.

**TypeSpec source-check families:** default:3. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (2 - 3) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/iotoperations/resource-manager/Microsoft.IoTOperations/IoTOperations`

**Both-engine raw counts:** Swagger1 / TypeSpec12; signed gap-11.

**Original identity summaries:** 1 member/path keys; 1 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:1.

**TypeSpec source-check families:** default:12. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (1 - 12) = -11.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/iotoperationsmq/resource-manager/Microsoft.IoTOperationsMQ/IoTOperationsMQ`

**Both-engine raw counts:** Swagger0 / TypeSpec2; signed gap-2.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 2) = -2.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/keyvault/resource-manager/Microsoft.KeyVault/KeyVault`

**Both-engine raw counts:** Swagger0 / TypeSpec1; signed gap-1.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 1) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/kubernetesconfiguration/resource-manager/Microsoft.KubernetesConfiguration/fluxConfigurations`

**Both-engine raw counts:** Swagger2 / TypeSpec0; signed gap2.

**Original identity summaries:** 2 member/path keys; 2 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:2.

**TypeSpec source-check families:** . No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (1 - 0) + (0 - 0) + (0 - 0) + (1 - 0) = 2.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/kubernetesconfiguration/resource-manager/Microsoft.KubernetesConfiguration/kubernetesResources`

**Both-engine raw counts:** Swagger0 / TypeSpec2; signed gap-2.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 2) = -2.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/machinelearningservices/resource-manager/Microsoft.MachineLearningServices/MachineLearningServices`

**Both-engine raw counts:** Swagger3 / TypeSpec1; signed gap2.

**Original identity summaries:** 3 member/path keys; 3 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:3.

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (1 - 0) + (0 - 0) + (0 - 0) + (2 - 1) = 2.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/managednetworkfabric/resource-manager/Microsoft.ManagedNetworkFabric/ManagedNetworkFabric`

**Both-engine raw counts:** Swagger0 / TypeSpec1; signed gap-1.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 1) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/migrate/resource-manager/Microsoft.Migrate/AKSAssessments`

**Both-engine raw counts:** Swagger1 / TypeSpec0; signed gap1.

**Original identity summaries:** 1 member/path keys; 1 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:1.

**TypeSpec source-check families:** . No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (1 - 0) + (0 - 0) + (0 - 0) + (0 - 0) = 1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/migrate/resource-manager/Microsoft.Migrate/AssessmentProjects`

**Both-engine raw counts:** Swagger0 / TypeSpec1; signed gap-1.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 1) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/migrate/resource-manager/Microsoft.Migrate/AvsAssessments`

**Both-engine raw counts:** Swagger1 / TypeSpec0; signed gap1.

**Original identity summaries:** 1 member/path keys; 1 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:1.

**TypeSpec source-check families:** . No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (1 - 0) + (0 - 0) + (0 - 0) + (0 - 0) = 1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/migrate/resource-manager/Microsoft.Migrate/HeterogenousAssessments`

**Both-engine raw counts:** Swagger1 / TypeSpec0; signed gap1.

**Original identity summaries:** 1 member/path keys; 1 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:1.

**TypeSpec source-check families:** . No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (1 - 0) + (0 - 0) + (0 - 0) + (0 - 0) = 1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/migrate/resource-manager/Microsoft.Migrate/MachineAssessments`

**Both-engine raw counts:** Swagger1 / TypeSpec0; signed gap1.

**Original identity summaries:** 1 member/path keys; 1 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:1.

**TypeSpec source-check families:** . No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (1 - 0) + (0 - 0) + (0 - 0) + (0 - 0) = 1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/migrate/resource-manager/Microsoft.Migrate/WebAppAssessments`

**Both-engine raw counts:** Swagger1 / TypeSpec0; signed gap1.

**Original identity summaries:** 1 member/path keys; 1 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:1.

**TypeSpec source-check families:** . No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (1 - 0) + (0 - 0) + (0 - 0) + (0 - 0) = 1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/migrate/resource-manager/Microsoft.Migrate/WebAppCompoundAssessments`

**Both-engine raw counts:** Swagger1 / TypeSpec0; signed gap1.

**Original identity summaries:** 1 member/path keys; 1 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:1.

**TypeSpec source-check families:** . No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (1 - 0) + (0 - 0) + (0 - 0) + (0 - 0) = 1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/netapp/resource-manager/Microsoft.NetApp/NetApp`

**Both-engine raw counts:** Swagger4 / TypeSpec1; signed gap3.

**Original identity summaries:** 4 member/path keys; 4 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:4.

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (1 - 0) + (0 - 0) + (0 - 0) + (3 - 1) = 3.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/network/resource-manager/Microsoft.Network/Network/Network`

**Both-engine raw counts:** Swagger267 / TypeSpec21; signed gap246.

**Original identity summaries:** 37 member/path keys; 37 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:267.

**TypeSpec source-check families:** default:21. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (230 - 0) + (3 - 0) + (0 - 0) + (0 - 0) + (34 - 21) = 246.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/operationalinsights/resource-manager/Microsoft.OperationalInsights/OperationalInsights`

**Both-engine raw counts:** Swagger2 / TypeSpec3; signed gap-1.

**Original identity summaries:** 2 member/path keys; 2 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:2.

**TypeSpec source-check families:** default:3. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (2 - 3) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/paloaltonetworks/resource-manager/PaloAltoNetworks.Cloudngfw/Cloudngfw`

**Both-engine raw counts:** Swagger3 / TypeSpec4; signed gap-1.

**Original identity summaries:** 3 member/path keys; 3 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:3.

**TypeSpec source-check families:** default:4. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (3 - 4) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/peering/resource-manager/Microsoft.Peering/Peering`

**Both-engine raw counts:** Swagger7 / TypeSpec5; signed gap2.

**Original identity summaries:** 7 member/path keys; 7 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:7.

**TypeSpec source-check families:** default:5. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (7 - 5) = 2.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/purestorage/resource-manager/PureStorage.Block/PureStorageBlock`

**Both-engine raw counts:** Swagger0 / TypeSpec1; signed gap-1.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 1) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/recoveryservices/resource-manager/Microsoft.RecoveryServices/RecoveryServices`

**Both-engine raw counts:** Swagger4 / TypeSpec2; signed gap2.

**Original identity summaries:** 4 member/path keys; 4 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:4.

**TypeSpec source-check families:** default:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (4 - 2) = 2.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/recoveryservicesbackup/resource-manager/Microsoft.RecoveryServices/RecoveryServicesBackup`

**Both-engine raw counts:** Swagger2 / TypeSpec3; signed gap-1.

**Original identity summaries:** 2 member/path keys; 2 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:2.

**TypeSpec source-check families:** default:3. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (2 - 3) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/redhatopenshift/resource-manager/Microsoft.RedHatOpenShift/hcpopenshiftclusters`

**Both-engine raw counts:** Swagger0 / TypeSpec1; signed gap-1.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 1) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/resourceconnector/resource-manager/Microsoft.ResourceConnector/ResourceConnector`

**Both-engine raw counts:** Swagger2 / TypeSpec3; signed gap-1.

**Original identity summaries:** 2 member/path keys; 2 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:2.

**TypeSpec source-check families:** default:3. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (2 - 3) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/resourcegraph/resource-manager/Microsoft.ResourceGraph/ResourceGraph/ResourceChanges`

**Both-engine raw counts:** Swagger1 / TypeSpec0; signed gap1.

**Original identity summaries:** 1 member/path keys; 1 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:1.

**TypeSpec source-check families:** . No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (1 - 0) + (0 - 0) + (0 - 0) + (0 - 0) = 1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/resourcegraph/resource-manager/Microsoft.ResourceGraph/ResourceGraph/ResourceGraphApi`

**Both-engine raw counts:** Swagger2 / TypeSpec1; signed gap1.

**Original identity summaries:** 2 member/path keys; 2 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:2.

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (1 - 0) + (0 - 0) + (0 - 0) + (1 - 1) = 1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/resourcegraph/resource-manager/Microsoft.ResourceGraph/ResourceGraph/ResourceHistory`

**Both-engine raw counts:** Swagger1 / TypeSpec0; signed gap1.

**Original identity summaries:** 1 member/path keys; 1 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:1.

**TypeSpec source-check families:** . No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (1 - 0) + (0 - 0) + (0 - 0) + (0 - 0) = 1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/resources/resource-manager/Microsoft.Authorization/policy`

**Both-engine raw counts:** Swagger0 / TypeSpec1; signed gap-1.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 1) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/search/resource-manager/Microsoft.Search/Search`

**Both-engine raw counts:** Swagger2 / TypeSpec3; signed gap-1.

**Original identity summaries:** 2 member/path keys; 2 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:2.

**TypeSpec source-check families:** default:3. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (2 - 3) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/security/resource-manager/Microsoft.Security/Security/AlertsAPI`

**Both-engine raw counts:** Swagger2 / TypeSpec1; signed gap1.

**Original identity summaries:** 2 member/path keys; 2 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:2.

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (2 - 1) = 1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/security/resource-manager/Microsoft.Security/Security/SecurityStandardsAPI`

**Both-engine raw counts:** Swagger4 / TypeSpec3; signed gap1.

**Original identity summaries:** 4 member/path keys; 4 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:4.

**TypeSpec source-check families:** default:3. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (4 - 3) = 1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/security/resource-manager/Microsoft.Security/Security/StandardsAPI`

**Both-engine raw counts:** Swagger0 / TypeSpec2; signed gap-2.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 2) = -2.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/securityinsights/resource-manager/Microsoft.SecurityInsights/SecurityInsights`

**Both-engine raw counts:** Swagger7 / TypeSpec5; signed gap2.

**Original identity summaries:** 7 member/path keys; 7 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:7.

**TypeSpec source-check families:** default:5. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (3 - 0) + (0 - 0) + (0 - 0) + (4 - 5) = 2.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/signalr/resource-manager/Microsoft.SignalRService/SignalRService`

**Both-engine raw counts:** Swagger0 / TypeSpec1; signed gap-1.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 1) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/sql/resource-manager/Microsoft.Sql/SQL`

**Both-engine raw counts:** Swagger800 / TypeSpec15; signed gap785.

**Original identity summaries:** 30 member/path keys; 30 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:800.

**TypeSpec source-check families:** default:15. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 9 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (770 - 0) + (22 - 0) + (0 - 0) + (0 - 9) + (8 - 6) = 785.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

**Specific source/policy limits:** Model-level compiler Output bit alone cannot prove actual property response reachability.

### Project `specification/sqlvirtualmachine/resource-manager/Microsoft.SqlVirtualMachine/SqlVirtualMachine`

**Both-engine raw counts:** Swagger7 / TypeSpec8; signed gap-1.

**Original identity summaries:** 7 member/path keys; 7 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:7.

**TypeSpec source-check families:** default:8. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 5 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (4 - 0) + (0 - 0) + (0 - 5) + (3 - 3) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

**Specific source/policy limits:** Model-level compiler Output bit alone cannot prove actual property response reachability.

### Project `specification/storage/resource-manager/Microsoft.Storage/Storage`

**Both-engine raw counts:** Swagger2 / TypeSpec3; signed gap-1.

**Original identity summaries:** 2 member/path keys; 2 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:2.

**TypeSpec source-check families:** default:3. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (2 - 3) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/trafficmanager/resource-manager/Microsoft.Network/TrafficManager`

**Both-engine raw counts:** Swagger0 / TypeSpec1; signed gap-1.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 1) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/vmware/resource-manager/Microsoft.AVS/AVS`

**Both-engine raw counts:** Swagger7 / TypeSpec4; signed gap3.

**Original identity summaries:** 7 member/path keys; 7 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:7.

**TypeSpec source-check families:** default:4. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (7 - 4) = 3.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/web/resource-manager/Microsoft.Web/AppService`

**Both-engine raw counts:** Swagger34 / TypeSpec27; signed gap7.

**Original identity summaries:** 34 member/path keys; 34 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XMSSecretInResponse/response-secret:34.

**TypeSpec source-check families:** default:27. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (4 - 0) + (0 - 0) + (0 - 0) + (30 - 27) = 7.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/webpubsub/resource-manager/Microsoft.SignalRService/SignalRService`

**Both-engine raw counts:** Swagger0 / TypeSpec1; signed gap-1.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 1) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.
