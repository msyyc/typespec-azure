# Evidence Details: `list-response-envelope`

**Current assessment:**[562/562 = 100.00% exact original recall](numeric-coverage.md). Original attribution and validity are complete;0 required original gaps remain. The original raw/suppression tables below keep their own channel/input scopes, not the current scoped source denominator. [Current source/schema examples](current-recovery-examples.md) and [current signed causes](signed-cause-ledger.md) supersede earlier unresolved-attribution conclusions.

## Per-member Swagger observations (490 projects)

| Swagger linter                         | Raw observations | File-independent | Projects |
| -------------------------------------- | ---------------: | ---------------: | -------: |
| `GetCollectionOnlyHasValueAndNextLink` |              436 |              311 |       65 |
| `XmsPageableForListCalls`              |              461 |              276 |       77 |
| `CollectionObjectPropertiesNaming`     |                3 |                3 |        2 |
| **Combined (3 members)**               |          **900** |          **590** |   **82** |

## TypeSpec diagnostic message families (490 projects)

- `322` — Collection response models must contain exactly `value` and `nextLink` properties.
- `280` — Collection GET operations must use `@list`.
- `7` — Collection responses must declare a `value` property of array type.
- `3` — Collection responses must use JSON-named `value` and `nextLink` properties.
- **Total:** `612` (`612` configured + `0` suppressed).

## Top differing projects

| Project                                                                                                            | Swagger raw | Swagger file-indep | TypeSpec configured | TypeSpec suppressed | TypeSpec total | Diff (S - T) |
| ------------------------------------------------------------------------------------------------------------------ | ----------: | -----------------: | ------------------: | ------------------: | -------------: | -----------: |
| `specification/network/resource-manager/Microsoft.Network/Network/Network`                                         |         340 |                 32 |                  32 |                   0 |             32 |         +308 |
| `specification/policyinsights/resource-manager/Microsoft.PolicyInsights/PolicyInsights/PolicyInsightsApi`          |           1 |                  1 |                  18 |                   0 |             18 |          -17 |
| `specification/dataprotection/resource-manager/Microsoft.DataProtection/DataProtection`                            |          15 |                 15 |                   0 |                   0 |              0 |          +15 |
| `specification/recoveryservicesbackup/resource-manager/Microsoft.RecoveryServices/RecoveryServicesBackup`          |          13 |                 13 |                   0 |                   0 |              0 |          +13 |
| `specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement`                               |         112 |                112 |                 122 |                   0 |            122 |          -10 |
| `specification/search/resource-manager/Microsoft.Search/Search`                                                    |           0 |                  0 |                   5 |                   0 |              5 |           -5 |
| `specification/azurearcdata/resource-manager/Microsoft.AzureArcData/AzureArcData`                                  |           0 |                  0 |                   4 |                   0 |              4 |           -4 |
| `specification/compute/resource-manager/Microsoft.Compute/Bulkactions`                                             |           0 |                  0 |                   4 |                   0 |              4 |           -4 |
| `specification/cosmos-db/resource-manager/Microsoft.DocumentDB/DocumentDB`                                         |           4 |                  4 |                   8 |                   0 |              8 |           -4 |
| `specification/security/resource-manager/Microsoft.Security/Security/BatchPricingsAPI`                             |           4 |                  2 |                   0 |                   0 |              0 |           +4 |
| `specification/web/resource-manager/Microsoft.Web/AppService`                                                      |          67 |                 67 |                  69 |                   0 |             69 |           -2 |
| `specification/attestation/resource-manager/Microsoft.Attestation/Attestation`                                     |          10 |                 10 |                  11 |                   0 |             11 |           -1 |
| `specification/machinelearningservices/resource-manager/Microsoft.MachineLearningServices/MachineLearningServices` |           5 |                  5 |                   6 |                   0 |              6 |           -1 |
| `specification/management/resource-manager/Microsoft.Management/ManagementGroups`                                  |           3 |                  3 |                   4 |                   0 |              4 |           -1 |
| `specification/purview/resource-manager/Microsoft.Purview/Purview`                                                 |           3 |                  3 |                   4 |                   0 |              4 |           -1 |
| `specification/resourcehealth/resource-manager/Microsoft.ResourceHealth/ResourceHealth`                            |           1 |                  1 |                   2 |                   0 |              2 |           -1 |
| `specification/serialconsole/resource-manager/Microsoft.SerialConsole/SerialConsole`                               |           5 |                  5 |                   6 |                   0 |              6 |           -1 |

## Reviewed owner admission and differences

Pricing is a measured owning project of the same `list-response-envelope` rule, not an added rule or two new warnings. The two foreign original edges already use existing missingList/invalidEnvelope events in the612-source inventory. Member strict recalls are envelope282/282, pageability275/275 and array3/3; only the main-group cross-check is560/560.

[Current complete reconciliation](signed-cause-ledger.json) preserves signed, absolute and relative differences with explicit Swagger denominators for all490 project rows and member scopes. Main raw directional excesses340/52 sum to392 absolute project differences, not merely the net288. Zero Swagger denominator is Not applicable. These are bookkeeping metrics, not recall.
