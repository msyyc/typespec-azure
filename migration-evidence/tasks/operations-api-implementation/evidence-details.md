# OperationsAPIImplementation supporting evidence

## Difference summary

| Project                                                                                                          | Swagger raw | TypeSpec raw | Cause                                                  | Disposition                                        |
| ---------------------------------------------------------------------------------------------------------------- | ----------- | ------------ | ------------------------------------------------------ | -------------------------------------------------- |
| specification/network/resource-manager/Microsoft.Network/Network/Network                                         | 18          | 0            | Sibling-file false positive                            | Swagger false positive                             |
| specification/sql/resource-manager/Microsoft.Sql/SQL                                                             | 141         | 0            | Sibling-file false positive                            | Swagger false positive                             |
| specification/developerhub/resource-manager/Microsoft.DevHub/DeveloperHub                                        | 0           | 1            | Actual GET path; source name/list/segment helper fails | Stronger source policy; ARM owner approval pending |
| specification/devtestlabs/resource-manager/Microsoft.DevTestLab/DevTestLabs                                      | 0           | 1            | Actual GET path; source name/list/segment helper fails | Stronger source policy; ARM owner approval pending |
| specification/quota/resource-manager/Microsoft.Quota/Quota                                                       | 0           | 1            | Actual GET path; source name/list/segment helper fails | Stronger source policy; ARM owner approval pending |
| specification/reservations/resource-manager/Microsoft.Capacity/Reservations/Reservations                         | 0           | 1            | Actual GET path; source name/list/segment helper fails | Stronger source policy; ARM owner approval pending |
| specification/resourcehealth/resource-manager/Microsoft.ResourceHealth/ResourceHealth                            | 0           | 1            | Actual GET path; source name/list/segment helper fails | Stronger source policy; ARM owner approval pending |
| specification/servicefabricmanagedclusters/resource-manager/Microsoft.ServiceFabric/ServiceFabricManagedClusters | 0           | 1            | Actual GET path; source name/list/segment helper fails | Stronger source policy; ARM owner approval pending |
| specification/security/resource-manager/Microsoft.Security/Security/BatchPricingsAPI                             | 2           | 1            | Emitted multiplicity                                   | Count-only                                         |

## Current matching

All244valid original absence groups have corresponding namespace/provider/helper and selected-path absence witnesses in [current ledger](current-case-ledger.json). The six stronger source-policy findings have actual GET endpoints. Two invalid absence groups contain159 raw sibling-file observations. Raw404/250 gives154=160-6;481 equalprojects. No count equality substitutes for these identities.

## Detailed Causal Notes and Witnesses

The assessed TypeSpec helper recognizes an interface named `Operations`, a
`list` operation and segment `operations`. It does not compare canonical
template identity. The six custom-interface dispositions below remain source
policy findings, not proof that every hand-written interface fails or that
its HTTP endpoint is absent. Current exact correspondence needs the actual
service namespace, helper result, selected path/method/version and emitted
inventory for each captured diagnostic. The 244-project intersection alone
does not supply that relation.

Read-only inspection of the retained rulesets `2.2.6` implementation confirms
the original Global root selector calls `ArmHelper.getOperationApi()`.
Its anchored case-insensitive tenant-path regex walks `paths` and `x-ms-paths`
across `inventory.getDocuments()`. A qualifying path supplies a result even
when GET, 200 or its schema is absent. Thus the original predicate is path
presence, not a direct GET/body-validity test. The root inventory is not
automatically the union of all sibling service files. Actual per-root inventory
membership still needs execution evidence; this source inspection does not
reconstruct historical callback inventories.

- **2 Swagger-only projects (multi-file false positives):**
  - `Microsoft.Sql/SQL`: 141 emitted Swagger files flagged individually even though `SQL` defines `Azure.ResourceManager.Operations`.
  - `Microsoft.Network/Network/Network`: 18 emitted Swagger files flagged individually even though `Network` defines `Azure.ResourceManager.Operations`.
- **6 TypeSpec-only projects (hand-written custom `interface Operations` without `extends Azure.ResourceManager.Operations`, all suppressed in `main.tsp`):**
  - `Microsoft.DevHub/DeveloperHub` (`main.tsp:39`)
  - `Microsoft.DevTestLab/DevTestLabs` (`main.tsp:49`)
  - `Microsoft.Quota/Quota` (`main.tsp:45`)
  - `Microsoft.Capacity/Reservations/Reservations` (`main.tsp:35`)
  - `Microsoft.ResourceHealth/ResourceHealth` (`main.tsp:38`)
  - `Microsoft.ServiceFabric/ServiceFabricManagedClusters` (`main.tsp:37`)

## Gap analysis and decision

**Coverage status:** all244valid absence groups correspond; six stronger source checks are separately valid. **Cause/evidence:** actual helper checks literal Operations/list/operations segment, not canonical inheritance or HTTP body; original Global inventory accepts a qualifying path even without GET. **Analysis/action:** do not port sibling-file false positives. ARM owners must approve applying the stronger named-interface requirement to the six legacy custom services. No production correction or blanket policy equivalence is implied.

## Recovery and scope

Full-3 all490source/metadata and allpackage/input/baseline audits passed; fresh public1637file/490channel audit and20 representative common controls passed. This is saved-evidence recovery, not a regenerated corpus, whole CI, default activation or acceptance.
