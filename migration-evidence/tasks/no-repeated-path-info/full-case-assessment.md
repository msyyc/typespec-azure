# Complete current-source case assessment

## Scope and provenance

Assessed source `216ccf8e69c96faa956791399edc4fe648bd70d9` / core `c2b1bf62972de761df5aefe4337d611dc5e25c34`.
All490 source and metadata executions, original baseline-before/after and all-file/
package/source/channel audits are complete. No generic new-corpus or metadata-data gap remains.
The [published source packet](https://github.com/msyyc/typespec-azure/releases/download/migration-unassessed-20261229-native/historical-216-native-semantic.zip) retains raw/native/metadata/input/tools and
exact source/package closure. Downloaded saved-audit and representative controls passed;
this does not mean full regeneration, semantic acceptance or policy approval.

The grouping unit is original member/project/path/method/check and TypeSpec qualified
rule/actual semantic operation/actual target/check. Location/message summaries remain
separate. Matching uses actual isolated callback owners, actual mutator source mappings,
exact retained method/path/status/property/header witnesses and the scoped native predicate.
No project overlap, common-name, count or position-only matching is used.

## Difference-group summary

| Project                                                                                             | Swagger raw | TypeSpec scoped raw | Signed cause contributions                | Difference |
| --------------------------------------------------------------------------------------------------- | ----------: | ------------------: | ----------------------------------------- | ---------: |
| `specification/confidentialledger/resource-manager/Microsoft.ConfidentialLedger/ConfidentialLedger` |           1 |                   2 | -1 Source-only/unpaired TypeSpec findings |         -1 |
| `specification/cosmos-db/resource-manager/Microsoft.DocumentDB/DocumentDB`                          |           0 |                   1 | -1 Source-only/unpaired TypeSpec findings |         -1 |

## Same-check relations

59 original keys reach 59 distinct
warnings in 59 proven relation components.
Connected grouping preserves actual edges; it does not invent cross-pairs or merge
distinct original checks or raw warnings.

| Project                                                                                                   | Original checks | TypeSpec checks | Matched original keys | Distinct matched warnings |
| --------------------------------------------------------------------------------------------------------- | --------------: | --------------: | --------------------: | ------------------------: |
| `specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement`                      |               3 |               3 |                     3 |                         3 |
| `specification/applicationinsights/resource-manager/Microsoft.Insights/ApplicationInsights/WorkbooksApi`  |               1 |               1 |                     1 |                         1 |
| `specification/authorization/resource-manager/Microsoft.Authorization/Authorization/Authorization`        |               3 |               3 |                     3 |                         3 |
| `specification/authorization/resource-manager/Microsoft.Authorization/Authorization/DenyAssignment`       |               1 |               1 |                     1 |                         1 |
| `specification/authorization/resource-manager/Microsoft.Authorization/Authorization/RoleAssignment`       |               1 |               1 |                     1 |                         1 |
| `specification/botservice/resource-manager/Microsoft.BotService/BotService`                               |               1 |               1 |                     1 |                         1 |
| `specification/cdn/resource-manager/Microsoft.Cdn/Cdn`                                                    |               9 |               9 |                     9 |                         9 |
| `specification/confidentialledger/resource-manager/Microsoft.ConfidentialLedger/ConfidentialLedger`       |               1 |               2 |                     1 |                         1 |
| `specification/cosmos-db/resource-manager/Microsoft.DocumentDB/DocumentDB`                                |               0 |               1 |                     0 |                         0 |
| `specification/cost-management/resource-manager/Microsoft.CostManagement/CostManagement`                  |               2 |               2 |                     2 |                         2 |
| `specification/iothub/resource-manager/Microsoft.Devices/IoTHub`                                          |               1 |               1 |                     1 |                         1 |
| `specification/liftrmongodb/resource-manager/MongoDB.Atlas/MongoDBAtlas`                                  |               2 |               2 |                     2 |                         2 |
| `specification/marketplace/resource-manager/Microsoft.Marketplace/Marketplace`                            |               3 |               3 |                     3 |                         3 |
| `specification/notificationhubs/resource-manager/Microsoft.NotificationHubs/NotificationHubs`             |               1 |               1 |                     1 |                         1 |
| `specification/operationalinsights/resource-manager/Microsoft.OperationalInsights/OperationalInsights`    |               2 |               2 |                     2 |                         2 |
| `specification/paloaltonetworks/resource-manager/PaloAltoNetworks.Cloudngfw/Cloudngfw`                    |               3 |               3 |                     3 |                         3 |
| `specification/recoveryservicesbackup/resource-manager/Microsoft.RecoveryServices/RecoveryServicesBackup` |               2 |               2 |                     2 |                         2 |
| `specification/resources/resource-manager/Microsoft.Authorization/policy`                                 |               1 |               1 |                     1 |                         1 |
| `specification/securityinsights/resource-manager/Microsoft.SecurityInsights/SecurityInsights`             |               2 |               2 |                     2 |                         2 |
| `specification/sphere/resource-manager/Microsoft.AzureSphere/AzureSphere`                                 |               1 |               1 |                     1 |                         1 |
| `specification/sql/resource-manager/Microsoft.Sql/SQL`                                                    |              10 |              10 |                    10 |                        10 |
| `specification/storage/resource-manager/Microsoft.Storage/Storage`                                        |               1 |               1 |                     1 |                         1 |
| `specification/storagesync/resource-manager/Microsoft.StorageSync/StorageSync`                            |               1 |               1 |                     1 |                         1 |
| `specification/web/resource-manager/Microsoft.Web/AppService`                                             |               7 |               7 |                     7 |                         7 |

## One-sided causes

The ledger below accounts for every unpaired original/source check. Actual related
status-owner observations are not exact literal-marker pairs. Source-only validity
is separate from selected-version correspondence.

### Project: `specification/confidentialledger/resource-manager/Microsoft.ConfidentialLedger/ConfidentialLedger`

#### Case 1: Outside comparison scope

**Cause:** Source declaration is absent from the complete selected service/version operation inventory.

**Source warning:** `191:@azure-tools/typespec-azure-resource-manager/no-repeated-path-info:1`.

**TypeSpec source**

```typespec
  /**
   * Retrieves the properties of a Managed CCF app.
   */
  get is ArmResourceRead<ManagedCCF>;

  /**
   * Creates a Managed CCF with the specified Managed CCF parameters.
   */
  #suppress "@azure-tools/typespec-azure-resource-manager/arm-put-operation-response-codes" "FIXME: Update justification, follow aka.ms/tsp/conversion-fix for details"
  create is ArmResourceCreateOrReplaceAsync<
    ManagedCCF,
    Response =
      | ArmResourceUpdatedResponse<ManagedCCF>
      | (CreatedResponse & ArmAsyncOperationHeader<FinalResult = ManagedCCF>)
  >;
```

**Actual metadata / retained selected response witness**

```json
{
  "sourceStatusCodes": [200, 201, "*"],
  "completeSelectedInventory": [],
  "retainedWireWitnesses": []
}
```

| Retained wire section/path | Method | Response codes |
| -------------------------- | ------ | -------------- |

**Coverage status:** independently valid source check; selected comparison scope is recorded separately.

**Gap analysis and decision:** retain the source policy and exact selected/SDK/emission limit. No code change or additional recall is inferred from an unmatched source warning.

### Project: `specification/cosmos-db/resource-manager/Microsoft.DocumentDB/DocumentDB`

#### Case 2: Outside comparison scope

**Cause:** Source declaration is absent from the complete selected service/version operation inventory.

**Source warning:** `206:@azure-tools/typespec-azure-resource-manager/no-repeated-path-info:0`.

**TypeSpec source**

```typespec
  /**
   * Get a Data Transfer Job.
   */
  get is ArmResourceRead<DataTransferJobGetResults, Error = CloudError>;

  /**
   * Creates a Data Transfer Job.
   */
  #suppress "@azure-tools/typespec-azure-resource-manager/arm-put-operation-response-codes" "FIXME: Update justification, follow aka.ms/tsp/conversion-fix for details"
  create is Azure.ResourceManager.Legacy.CreateOrUpdateSync<
    DataTransferJobGetResults,
    Request = CreateJobRequest,
    Response = ArmResourceUpdatedResponse<DataTransferJobGetResults>,
    Error = CloudError
  >;
```

**Actual metadata / retained selected response witness**

```json
{
  "sourceStatusCodes": [200, "*"],
  "completeSelectedInventory": [],
  "retainedWireWitnesses": []
}
```

| Retained wire section/path | Method | Response codes |
| -------------------------- | ------ | -------------- |

**Coverage status:** independently valid source check; selected comparison scope is recorded separately.

**Gap analysis and decision:** retain the source policy and exact selected/SDK/emission limit. No code change or additional recall is inferred from an unmatched source warning.

## Signed accounting

Raw equation: `59 - 61 = -2`.
Opposing per-project excesses: `+0 - 2`;
absolute sum `2`. Complete signed/absolute/relative
per-project rows, exclusions, original keys, raw warnings, matched endpoints and actual
relation components are in [the deterministic ledger](full-case-ledger.json).

## Semantic conclusion and remaining decisions

Observed counterpart coverage is quantified separately from full behavior equivalence.
No metadata/corpus/input gate remains missing. Required gaps and policy boundaries are
listed under the relevant behavior, not converted into blanket acceptance.
Other retained c162/71355/20261228 assessments keep their own source,
core, policy, raw totals and reviewer boundaries; they are not relabeled216 captures.
