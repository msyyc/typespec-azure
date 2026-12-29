# Bounded signed cause ledger: list-response-envelope

## Counting and identity limits

This ledger preserves every original member/JSON-path/exact-message occurrence and every distinct TypeSpec event. Report-signature multiplicity is bookkeeping, not semantic-instance deduplication. PATCH has distinct messages at shared JSON paths; these are never counted as repetition. A zero residual is not an exact match. Original policy-pending and source-only scope terms are not false-positive or approval claims.

The [complete two-sided inventory](signed-cause-ledger.json) retains every original reported input/source document, check/message and canonical TypeSpec event/source-owner reference. The [full semantic case ledger](complete-cases.json) contains its source/HTTP/predicate witnesses. [Historical smoke source/schema examples](smoke-4-assessment.md) remain examples, not a complete-population gate.

## Every differing project

| Project | Swagger raw | TypeSpec scoped raw | Signed raw gap | Signature repeat term | Swagger FP term | Original policy term | TypeSpec scope/policy term | Residual operands | Signed residual |
| ------- | ----------: | ------------------: | -------------: | --------------------: | --------------: | -------------------: | -------------------------: | ----------------- | --------------: |

| `specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement` | 112 | 122 | -10 | 0 | 0 | 0 | 0 | 112 - 122 | -10 |

| `specification/attestation/resource-manager/Microsoft.Attestation/Attestation` | 10 | 11 | -1 | 0 | 0 | 0 | 0 | 10 - 11 | -1 |

| `specification/azurearcdata/resource-manager/Microsoft.AzureArcData/AzureArcData` | 0 | 4 | -4 | 0 | 0 | 0 | 0 | 0 - 4 | -4 |

| `specification/compute/resource-manager/Microsoft.Compute/Bulkactions` | 0 | 4 | -4 | 0 | 0 | 0 | 0 | 0 - 4 | -4 |

| `specification/cosmos-db/resource-manager/Microsoft.DocumentDB/DocumentDB` | 4 | 8 | -4 | 0 | 0 | 0 | 0 | 4 - 8 | -4 |

| `specification/dataprotection/resource-manager/Microsoft.DataProtection/DataProtection` | 15 | 0 | 15 | 0 | 15 | 0 | 0 | 0 - 0 | 0 |

| `specification/machinelearningservices/resource-manager/Microsoft.MachineLearningServices/MachineLearningServices` | 5 | 6 | -1 | 0 | 0 | 0 | 0 | 5 - 6 | -1 |

| `specification/management/resource-manager/Microsoft.Management/ManagementGroups` | 3 | 4 | -1 | 0 | 0 | 0 | 0 | 3 - 4 | -1 |

| `specification/network/resource-manager/Microsoft.Network/Network/Network` | 340 | 32 | 308 | 308 | 0 | 0 | 0 | 32 - 32 | 0 |

| `specification/policyinsights/resource-manager/Microsoft.PolicyInsights/PolicyInsights/PolicyInsightsApi` | 1 | 18 | -17 | 0 | 0 | 0 | 0 | 1 - 18 | -17 |

| `specification/purview/resource-manager/Microsoft.Purview/Purview` | 3 | 4 | -1 | 0 | 0 | 0 | 0 | 3 - 4 | -1 |

| `specification/recoveryservicesbackup/resource-manager/Microsoft.RecoveryServices/RecoveryServicesBackup` | 13 | 0 | 13 | 0 | 13 | 0 | 0 | 0 - 0 | 0 |

| `specification/resourcehealth/resource-manager/Microsoft.ResourceHealth/ResourceHealth` | 1 | 2 | -1 | 0 | 0 | 0 | 0 | 1 - 2 | -1 |

| `specification/search/resource-manager/Microsoft.Search/Search` | 0 | 5 | -5 | 0 | 0 | 0 | 0 | 0 - 5 | -5 |

| `specification/security/resource-manager/Microsoft.Security/Security/BatchPricingsAPI` | 4 | 0 | 4 | 2 | 0 | 2 | 0 | 0 - 0 | 0 |

| `specification/serialconsole/resource-manager/Microsoft.SerialConsole/SerialConsole` | 5 | 6 | -1 | 0 | 0 | 0 | 0 | 5 - 6 | -1 |

| `specification/web/resource-manager/Microsoft.Web/AppService` | 67 | 69 | -2 | 0 | 0 | 0 | 0 | 67 - 69 | -2 |

### Project `specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement`

**Both-engine raw counts:** Swagger112 / TypeSpec122; signed gap-10.

**Original identity summaries:** 112 member/path keys; 112 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** GetCollectionOnlyHasValueAndNextLink/envelope:98; XmsPageableForListCalls/missing-list-extension:14.

**TypeSpec source-check families:** invalidEnvelope:108; missingList:14. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (112 - 122) = -10.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/attestation/resource-manager/Microsoft.Attestation/Attestation`

**Both-engine raw counts:** Swagger10 / TypeSpec11; signed gap-1.

**Original identity summaries:** 10 member/path keys; 10 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** GetCollectionOnlyHasValueAndNextLink/envelope:4; XmsPageableForListCalls/missing-list-extension:6.

**TypeSpec source-check families:** missingList:6; invalidEnvelope:5. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (10 - 11) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/azurearcdata/resource-manager/Microsoft.AzureArcData/AzureArcData`

**Both-engine raw counts:** Swagger0 / TypeSpec4; signed gap-4.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** valueArray:2; invalidEnvelope:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 4) = -4.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/compute/resource-manager/Microsoft.Compute/Bulkactions`

**Both-engine raw counts:** Swagger0 / TypeSpec4; signed gap-4.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** valueArray:2; invalidEnvelope:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 4) = -4.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/cosmos-db/resource-manager/Microsoft.DocumentDB/DocumentDB`

**Both-engine raw counts:** Swagger4 / TypeSpec8; signed gap-4.

**Original identity summaries:** 4 member/path keys; 4 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** GetCollectionOnlyHasValueAndNextLink/envelope:2; XmsPageableForListCalls/missing-list-extension:2.

**TypeSpec source-check families:** missingList:6; invalidEnvelope:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (4 - 8) = -4.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/dataprotection/resource-manager/Microsoft.DataProtection/DataProtection`

**Both-engine raw counts:** Swagger15 / TypeSpec0; signed gap15.

**Original identity summaries:** 15 member/path keys; 15 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** GetCollectionOnlyHasValueAndNextLink/envelope:15.

**TypeSpec source-check families:** . No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (15 - 0) + (0 - 0) + (0 - 0) + (0 - 0) = 15.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/machinelearningservices/resource-manager/Microsoft.MachineLearningServices/MachineLearningServices`

**Both-engine raw counts:** Swagger5 / TypeSpec6; signed gap-1.

**Original identity summaries:** 5 member/path keys; 5 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** CollectionObjectPropertiesNaming/value-array:1; GetCollectionOnlyHasValueAndNextLink/envelope:2; XmsPageableForListCalls/missing-list-extension:2.

**TypeSpec source-check families:** valueArray:1; invalidEnvelope:3; missingList:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (5 - 6) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/management/resource-manager/Microsoft.Management/ManagementGroups`

**Both-engine raw counts:** Swagger3 / TypeSpec4; signed gap-1.

**Original identity summaries:** 3 member/path keys; 3 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** GetCollectionOnlyHasValueAndNextLink/envelope:2; XmsPageableForListCalls/missing-list-extension:1.

**TypeSpec source-check families:** missingList:1; invalidEnvelope:3. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (3 - 4) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/network/resource-manager/Microsoft.Network/Network/Network`

**Both-engine raw counts:** Swagger340 / TypeSpec32; signed gap308.

**Original identity summaries:** 32 member/path keys; 32 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** GetCollectionOnlyHasValueAndNextLink/envelope:137; XmsPageableForListCalls/missing-list-extension:203.

**TypeSpec source-check families:** missingList:19; invalidEnvelope:13. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (308 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (32 - 32) = 308.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/policyinsights/resource-manager/Microsoft.PolicyInsights/PolicyInsights/PolicyInsightsApi`

**Both-engine raw counts:** Swagger1 / TypeSpec18; signed gap-17.

**Original identity summaries:** 1 member/path keys; 1 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XmsPageableForListCalls/missing-list-extension:1.

**TypeSpec source-check families:** missingList:1; invalidEnvelope:17. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (1 - 18) = -17.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/purview/resource-manager/Microsoft.Purview/Purview`

**Both-engine raw counts:** Swagger3 / TypeSpec4; signed gap-1.

**Original identity summaries:** 3 member/path keys; 3 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** GetCollectionOnlyHasValueAndNextLink/envelope:1; XmsPageableForListCalls/missing-list-extension:2.

**TypeSpec source-check families:** invalidEnvelope:2; missingList:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (3 - 4) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/recoveryservicesbackup/resource-manager/Microsoft.RecoveryServices/RecoveryServicesBackup`

**Both-engine raw counts:** Swagger13 / TypeSpec0; signed gap13.

**Original identity summaries:** 13 member/path keys; 13 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** GetCollectionOnlyHasValueAndNextLink/envelope:13.

**TypeSpec source-check families:** . No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (13 - 0) + (0 - 0) + (0 - 0) + (0 - 0) = 13.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/resourcehealth/resource-manager/Microsoft.ResourceHealth/ResourceHealth`

**Both-engine raw counts:** Swagger1 / TypeSpec2; signed gap-1.

**Original identity summaries:** 1 member/path keys; 1 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** XmsPageableForListCalls/missing-list-extension:1.

**TypeSpec source-check families:** missingList:1; invalidEnvelope:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (1 - 2) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/search/resource-manager/Microsoft.Search/Search`

**Both-engine raw counts:** Swagger0 / TypeSpec5; signed gap-5.

**Original identity summaries:** 0 member/path keys; 0 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** .

**TypeSpec source-check families:** missingList:4; invalidEnvelope:1. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (0 - 5) = -5.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/security/resource-manager/Microsoft.Security/Security/BatchPricingsAPI`

**Both-engine raw counts:** Swagger4 / TypeSpec0; signed gap4.

**Original identity summaries:** 2 member/path keys; 2 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** GetCollectionOnlyHasValueAndNextLink/envelope:2; XmsPageableForListCalls/missing-list-extension:2.

**TypeSpec source-check families:** . No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (2 - 0) + (0 - 0) + (2 - 0) + (0 - 0) + (0 - 0) = 4.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/serialconsole/resource-manager/Microsoft.SerialConsole/SerialConsole`

**Both-engine raw counts:** Swagger5 / TypeSpec6; signed gap-1.

**Original identity summaries:** 5 member/path keys; 5 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** GetCollectionOnlyHasValueAndNextLink/envelope:2; XmsPageableForListCalls/missing-list-extension:3.

**TypeSpec source-check families:** missingList:3; invalidEnvelope:3. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (5 - 6) = -1.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.

### Project `specification/web/resource-manager/Microsoft.Web/AppService`

**Both-engine raw counts:** Swagger67 / TypeSpec69; signed gap-2.

**Original identity summaries:** 67 member/path keys; 67 exact-message signatures; 0 additional distinct messages at shared keys. All raw occurrences remain retained.

**Original check families:** CollectionObjectPropertiesNaming/value-array:2; GetCollectionOnlyHasValueAndNextLink/envelope:25; XmsPageableForListCalls/missing-list-extension:40.

**TypeSpec source-check families:** missingList:40; invalidEnvelope:27; valueArray:2. No fabricated per-member contribution or exact pair is assigned.

**Scope exclusions:** 0 other owning-rule checks excluded; 0 explicitly known source-only/non-Read policy targets counted once. Native source-policy categories: `{}`.

**Signed reconciliation:** (0 - 0) + (0 - 0) + (0 - 0) + (0 - 0) + (67 - 69) = -2.

**Exact remaining identity:** Exact source semantic owner/concrete generic or sourceProperty instance → selected HTTP payload/wire owner → retained Swagger member/path/check occurrence, including version/visibility/reference boundaries. No producer byte-equal reconstruction is invented. Exact original paths/check messages and TypeSpec source files/Type IDs are listed for this project in signed-cause-ledger.json, not hidden behind aggregate counts.
