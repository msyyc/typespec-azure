# Bounded signed cause ledger: avoid-anonymous-types

## Counting and identity limits

This ledger preserves every original member/JSON-path/exact-message occurrence and every distinct TypeSpec event. Report-signature multiplicity is bookkeeping, not semantic-instance deduplication. PATCH has distinct messages at shared JSON paths; these are never counted as repetition. A zero residual is not an exact match. Original policy-pending and source-only scope terms are not false-positive or approval claims.

The [complete two-sided inventory](signed-cause-ledger.json) retains every original reported input/source document, check/message and canonical TypeSpec event/source-owner reference. The [full semantic case ledger](complete-cases.json) contains its source/HTTP/predicate witnesses. [Historical smoke source/schema examples](smoke-4-assessment.md) remain examples, not a complete-population gate.

## Every differing project

| Project | Swagger raw | TypeSpec scoped raw | Signed raw gap | Signature repeat term | Swagger FP term | Original policy term | TypeSpec scope/policy term | Residual operands | Signed residual |
| ------- | ----------: | ------------------: | -------------: | --------------------: | --------------: | -------------------: | -------------------------: | ----------------- | --------------: |

| `specification/azureresiliencemanagement/resource-manager/Microsoft.AzureResilienceManagement/AzureResilienceManagement` | 0 | 1 | -1 | 0 | 0 | 0 | 0 | 0 - 1 | -1 |

| `specification/containerservice/resource-manager/Microsoft.ContainerService/aks` | 0 | 2 | -2 | 0 | 0 | 0 | 0 | 0 - 2 | -2 |

| `specification/datafactory/resource-manager/Microsoft.DataFactory/DataFactory` | 3 | 0 | 3 | 0 | 0 | 0 | 0 | 3 - 0 | 3 |

| `specification/datamigration/resource-manager/Microsoft.DataMigration/DataMigration` | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 1 - 0 | 1 |

| `specification/developerhub/resource-manager/Microsoft.DevHub/DeveloperHub` | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 2 - 1 | 1 |

| `specification/deviceprovisioningservices/resource-manager/Microsoft.Devices/DeviceProvisioningServices` | 0 | 1 | -1 | 0 | 0 | 0 | 0 | 0 - 1 | -1 |

| `specification/edge/resource-manager/Microsoft.Edge/configurationmanager` | 0 | 7 | -7 | 0 | 0 | 0 | 0 | 0 - 7 | -7 |

| `specification/edge/resource-manager/Microsoft.Edge/configurations` | 0 | 1 | -1 | 0 | 0 | 0 | 0 | 0 - 1 | -1 |

| `specification/extendedlocation/resource-manager/Microsoft.ExtendedLocation/CustomLocations` | 0 | 1 | -1 | 0 | 0 | 0 | -1 | 0 - 0 | 0 |

| `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/ContainerClusters` | 0 | 1 | -1 | 0 | 0 | 0 | 0 | 0 - 1 | -1 |

| `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/SQLAdminInstances` | 0 | 1 | -1 | 0 | 0 | 0 | 0 | 0 - 1 | -1 |

| `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/StorageBucket` | 0 | 20 | -20 | 0 | 0 | 0 | 0 | 0 - 20 | -20 |

| `specification/guestconfiguration/resource-manager/Microsoft.GuestConfiguration/Assignments` | 0 | 1 | -1 | 0 | 0 | 0 | 0 | 0 - 1 | -1 |

| `specification/hdinsight/resource-manager/Microsoft.HDInsight/HDInsight` | 3 | 1 | 2 | 0 | 0 | 0 | 0 | 3 - 1 | 2 |

| `specification/impact/resource-manager/Microsoft.Impact/Impact` | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 1 - 0 | 1 |

| `specification/liftrcommvault/Commvault.ContentStore.Management` | 0 | 1 | -1 | 0 | 0 | 0 | 0 | 0 - 1 | -1 |

| `specification/machinelearningservices/resource-manager/Microsoft.MachineLearningServices/MachineLearningServices` | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 1 - 0 | 1 |

| `specification/migrate/resource-manager/Microsoft.OffAzure/OffAzure` | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 1 - 0 | 1 |

| `specification/network/resource-manager/Microsoft.Network/Network/Network` | 21 | 2 | 19 | 18 | 0 | 0 | 0 | 3 - 2 | 1 |

| `specification/onlineexperimentation/resource-manager/Microsoft.OnlineExperimentation/OnlineExperimentation` | 0 | 1 | -1 | 0 | 0 | 0 | 0 | 0 - 1 | -1 |

| `specification/powerbidedicated/resource-manager/Microsoft.PowerBIdedicated/PowerBIDedicated` | 0 | 2 | -2 | 0 | 0 | 0 | 0 | 0 - 2 | -2 |

| `specification/resources/resource-manager/Microsoft.Resources/deployments` | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 1 - 0 | 1 |

| `specification/securityinsights/resource-manager/Microsoft.SecurityInsights/SecurityInsights` | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 2 - 0 | 2 |

| `specification/storagemover/resource-manager/Microsoft.StorageMover/StorageMover` | 0 | 1 | -1 | 0 | 0 | 0 | 0 | 0 - 1 | -1 |

### Project `specification/azureresiliencemanagement/resource-manager/Microsoft.AzureResilienceManagement/AzureResilienceManagement`

**Both-engine raw counts:** Swagger0 / TypeSpec1; signed gap-1.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 1) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/containerservice/resource-manager/Microsoft.ContainerService/aks`

**Both-engine raw counts:** Swagger0 / TypeSpec2; signed gap-2.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 2) = -2.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/datafactory/resource-manager/Microsoft.DataFactory/DataFactory`

**Both-engine raw counts:** Swagger3 / TypeSpec0; signed gap3.

**Original identity summaries:** 3 member/path keys; 3 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** AvoidAnonymousParameter/anonymous-request:1; AvoidAnonymousTypes/anonymous-schema:2.

**TypeSpec source-check families:** . No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (3 - 0) = 3.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/datamigration/resource-manager/Microsoft.DataMigration/DataMigration`

**Both-engine raw counts:** Swagger1 / TypeSpec0; signed gap1.

**Original identity summaries:** 1 member/path keys; 1 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** AvoidAnonymousTypes/anonymous-schema:1.

**TypeSpec source-check families:** . No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (1 - 0) = 1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/developerhub/resource-manager/Microsoft.DevHub/DeveloperHub`

**Both-engine raw counts:** Swagger2 / TypeSpec1; signed gap1.

**Original identity summaries:** 2 member/path keys; 2 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** AvoidAnonymousParameter/anonymous-request:1; AvoidAnonymousTypes/anonymous-schema:1.

**TypeSpec source-check families:** response:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (2 - 1) = 1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/deviceprovisioningservices/resource-manager/Microsoft.Devices/DeviceProvisioningServices`

**Both-engine raw counts:** Swagger0 / TypeSpec1; signed gap-1.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 1) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/edge/resource-manager/Microsoft.Edge/configurationmanager`

**Both-engine raw counts:** Swagger0 / TypeSpec7; signed gap-7.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:7. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 7) = -7.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/edge/resource-manager/Microsoft.Edge/configurations`

**Both-engine raw counts:** Swagger0 / TypeSpec1; signed gap-1.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 1) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/extendedlocation/resource-manager/Microsoft.ExtendedLocation/CustomLocations`

**Both-engine raw counts:** Swagger0 / TypeSpec1; signed gap-1.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 1 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 1) + (0 - 0) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/ContainerClusters`

**Both-engine raw counts:** Swagger0 / TypeSpec1; signed gap-1.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 1) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/SQLAdminInstances`

**Both-engine raw counts:** Swagger0 / TypeSpec1; signed gap-1.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 1) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/StorageBucket`

**Both-engine raw counts:** Swagger0 / TypeSpec20; signed gap-20.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:20. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 20) = -20.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/guestconfiguration/resource-manager/Microsoft.GuestConfiguration/Assignments`

**Both-engine raw counts:** Swagger0 / TypeSpec1; signed gap-1.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 1) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/hdinsight/resource-manager/Microsoft.HDInsight/HDInsight`

**Both-engine raw counts:** Swagger3 / TypeSpec1; signed gap2.

**Original identity summaries:** 3 member/path keys; 3 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** AvoidAnonymousParameter/anonymous-request:1; AvoidAnonymousTypes/anonymous-schema:2.

**TypeSpec source-check families:** response:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (3 - 1) = 2.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/impact/resource-manager/Microsoft.Impact/Impact`

**Both-engine raw counts:** Swagger1 / TypeSpec0; signed gap1.

**Original identity summaries:** 1 member/path keys; 1 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** AvoidAnonymousTypes/anonymous-schema:1.

**TypeSpec source-check families:** . No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (1 - 0) = 1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/liftrcommvault/Commvault.ContentStore.Management`

**Both-engine raw counts:** Swagger0 / TypeSpec1; signed gap-1.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 1) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/machinelearningservices/resource-manager/Microsoft.MachineLearningServices/MachineLearningServices`

**Both-engine raw counts:** Swagger1 / TypeSpec0; signed gap1.

**Original identity summaries:** 1 member/path keys; 1 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** AvoidAnonymousParameter/anonymous-request:1.

**TypeSpec source-check families:** . No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (1 - 0) = 1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/migrate/resource-manager/Microsoft.OffAzure/OffAzure`

**Both-engine raw counts:** Swagger1 / TypeSpec0; signed gap1.

**Original identity summaries:** 1 member/path keys; 1 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** AvoidAnonymousParameter/anonymous-request:1.

**TypeSpec source-check families:** . No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (1 - 0) = 1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/network/resource-manager/Microsoft.Network/Network/Network`

**Both-engine raw counts:** Swagger21 / TypeSpec2; signed gap19.

**Original identity summaries:** 3 member/path keys; 3 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** AvoidAnonymousTypes/anonymous-schema:21.

**TypeSpec source-check families:** response:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (18 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (3 - 2) = 19.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/onlineexperimentation/resource-manager/Microsoft.OnlineExperimentation/OnlineExperimentation`

**Both-engine raw counts:** Swagger0 / TypeSpec1; signed gap-1.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 1) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/powerbidedicated/resource-manager/Microsoft.PowerBIdedicated/PowerBIDedicated`

**Both-engine raw counts:** Swagger0 / TypeSpec2; signed gap-2.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 2) = -2.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/resources/resource-manager/Microsoft.Resources/deployments`

**Both-engine raw counts:** Swagger1 / TypeSpec0; signed gap1.

**Original identity summaries:** 1 member/path keys; 1 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** AvoidAnonymousTypes/anonymous-schema:1.

**TypeSpec source-check families:** . No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (1 - 0) = 1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/securityinsights/resource-manager/Microsoft.SecurityInsights/SecurityInsights`

**Both-engine raw counts:** Swagger2 / TypeSpec0; signed gap2.

**Original identity summaries:** 2 member/path keys; 2 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** AvoidAnonymousTypes/anonymous-schema:2.

**TypeSpec source-check families:** . No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (2 - 0) = 2.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/storagemover/resource-manager/Microsoft.StorageMover/StorageMover`

**Both-engine raw counts:** Swagger0 / TypeSpec1; signed gap-1.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** default:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 1) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.
