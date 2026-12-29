# OperationIdNounVerb supporting evidence

## Difference summary

Only differing groups are listed below. The complete 490-project source/input receipts, 117 exact matches and all raw project rows remain in [current-case-ledger.json](current-case-ledger.json).

| Project                                                                                                    | Exact method/ID                                               | Swagger | TypeSpec | Cause                                                         | Disposition                                           |
| ---------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------- | ------- | -------- | ------------------------------------------------------------- | ----------------------------------------------------- |
| specification/billing/resource-manager/Microsoft.Billing/Billing                                           | Transactions_TransactionsDownloadByInvoice                    | 1       | 0        | capitalize serializer introduces initial noun match           | Known contract difference; wire-policy owner decision |
| specification/network/resource-manager/Microsoft.Network/Network/Vmss                                      | NetworkInterfaces_ListVirtualMachineScaleSetNetworkInterfaces | 1       | 0        | autorest-only clientLocation group                            | Known contract difference; wire-policy owner decision |
| specification/network/resource-manager/Microsoft.Network/Network/Vmss                                      | PublicIPAddresses_ListVirtualMachineScaleSetPublicIPAddresses | 1       | 0        | autorest-only clientLocation group                            | Known contract difference; wire-policy owner decision |
| specification/resources/resource-manager/Microsoft.Resources/resources                                     | Providers_ProviderPermissions                                 | 1       | 0        | capitalize serializer introduces initial noun match           | Known contract difference; wire-policy owner decision |
| specification/cosmos-db/resource-manager/Microsoft.DocumentDB/DocumentDB                                   | deleteGraphResource                                           | 0       | 1        | Actual source SDK repetition; no selected operation mapping   | outside selected-version comparison                   |
| specification/desktopvirtualization/resource-manager/Microsoft.DesktopVirtualization/DesktopVirtualization | listSingleSessionHostRegistrationTokens                       | 0       | 1        | Explicit wire ID hides actual common method/client repetition | confirmed additional common-SDK check                 |
| specification/fileshares/resource-manager/Microsoft.FileShares/FileShares                                  | getFileShareSnapshot                                          | 0       | 1        | Explicit wire ID hides actual common method/client repetition | confirmed additional common-SDK check                 |
| specification/fileshares/resource-manager/Microsoft.FileShares/FileShares                                  | createOrUpdateFileShareSnapshot                               | 0       | 1        | Explicit wire ID hides actual common method/client repetition | confirmed additional common-SDK check                 |
| specification/fileshares/resource-manager/Microsoft.FileShares/FileShares                                  | updateFileShareSnapshot                                       | 0       | 1        | Explicit wire ID hides actual common method/client repetition | confirmed additional common-SDK check                 |
| specification/fileshares/resource-manager/Microsoft.FileShares/FileShares                                  | deleteFileShareSnapshot                                       | 0       | 1        | Explicit wire ID hides actual common method/client repetition | confirmed additional common-SDK check                 |

## Current assessment

Independent valid groups are 121 Swagger /123 TypeSpec. Exact corresponding groups are 117/117. Four unmatched Swagger groups have known capitalization or AutoRest-only client ownership causes, not automatically false positives. Five selected TypeSpec-only warnings enforce actual common-SDK repetition hidden by explicit operationId; one DocumentDB source operation is not selected. Raw264/123: difference141=147-6,483 equal projects. No opposite differences are cancelled.

The exact bridge reproduces the pinned underscore-component capitalization, actual client/method, selected route/verb/version and retained ID. It never lowercases names or replaces path parameter names. Installed canonical diagnostics are unchanged. A match requires both actual predicates to fail.

## Gap analysis and decision

- **Coverage status:** 117 observed original checks correspond. Four original serialized-contract findings are outside the source common-SDK predicate. Five additional common-SDK warnings and one source-only warning are independently valid.
- **Cause/evidence:** Billing and Resources initial capitalization; Vmss AutoRest-only clientLocation; DesktopVirtualization and FileShares explicit wire IDs; DocumentDB selected-operation absence. Every group has actual metadata/decorator witnesses in the current ledger.
- **Analysis/action:** preserve common SDK semantics. An owner must decide whether separate serialized-ID enforcement is needed for the four original cases. Do not silently retire them, implement fuzzy matching, or change production casing/ownership to equalize totals.

## Retained code-backed examples

The following excerpts remain pinned to their originally cited source snapshots. They explain the mechanisms, not a regenerated current corpus. The current ledger independently confirms each applicable mechanism and current selected-operation ownership.

## Gap example: method casing introduced by serialization

- **Classification:** count-only.
- **Status:** intentional common-SDK naming boundary.
- **Project/API version:** `specification/billing/resource-manager/Microsoft.Billing/Billing` / `2024-04-01`.
- **Source:** [`Invoice.tsp`](https://github.com/msyyc/azure-rest-api-specs/blob/2cd3c5dd6d00a5f53214fe594afd2aef3f44d3f9/specification/billing/resource-manager/Microsoft.Billing/Billing/Invoice.tsp#L240)
  and [`back-compatible.tsp`](https://github.com/msyyc/azure-rest-api-specs/blob/2cd3c5dd6d00a5f53214fe594afd2aef3f44d3f9/specification/billing/resource-manager/Microsoft.Billing/Billing/back-compatible.tsp#L473).

```typespec
@action("transactionsDownload")
transactionsDownloadByInvoice is InvoiceOps.ActionAsync<
  Invoice,
  void,
  DocumentDownloadResult
>;
```

```typespec
@@clientLocation(Invoices.transactionsDownloadByInvoice, "Transactions");
```

The saved POST operation at
`/providers/Microsoft.Billing/billingAccounts/{billingAccountName}/invoices/{invoiceName}/transactionsDownload`
contains:

```json
{ "operationId": "Transactions_TransactionsDownloadByInvoice" }
```

| Engine          | Observed result                                                                                                     |
| --------------- | ------------------------------------------------------------------------------------------------------------------- |
| Swagger linter  | One finding: serialized `TransactionsDownloadByInvoice` contains `Transaction`.                                     |
| TypeSpec linter | No finding on this operation: common `transactionsDownloadByInvoice` does not contain case-sensitive `Transaction`. |

**Explanation:** serialization changes the first character's case. The production
TypeSpec rule intentionally does not reconstruct that casing. Its close
case-sensitive compliant controls cover this boundary.

**Disposition:** no TypeSpec rule update required for the approved common-SDK
contract. This is not exact serialized-ID equivalence.

## Gap example: explicit operation ID hides a common SDK repetition

- **Classification:** TypeSpec-linter-only.
- **Status:** intentional common-SDK naming boundary.
- **Project/API version:** `specification/desktopvirtualization/resource-manager/Microsoft.DesktopVirtualization/DesktopVirtualization` / `2026-04-01-preview`.
- **Source:** [`SessionHost.tsp`](https://github.com/msyyc/azure-rest-api-specs/blob/2cd3c5dd6d00a5f53214fe594afd2aef3f44d3f9/specification/desktopvirtualization/resource-manager/Microsoft.DesktopVirtualization/DesktopVirtualization/SessionHost.tsp#L125).

```typespec
@operationId("SessionHosts_ListSingleRegistrationTokens")
@added(Versions.vLatestPreview)
listSingleSessionHostRegistrationTokens is ArmResourceActionSync<
  SessionHost,
  ScopedRegistrationTokenProperties,
  RegistrationTokenList
>;
```

The saved POST operation at
`/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.DesktopVirtualization/hostPools/{hostPoolName}/sessionHosts/{sessionHostName}/listSingleSessionHostRegistrationTokens`
contains:

```json
{ "operationId": "SessionHosts_ListSingleRegistrationTokens" }
```

| Engine          | Observed result                                                                                               |
| --------------- | ------------------------------------------------------------------------------------------------------------- |
| Swagger linter  | No target finding: explicit `ListSingleRegistrationTokens` does not repeat `SessionHost`.                     |
| TypeSpec linter | One finding at `SessionHost.tsp:128:3`: the common SDK method contains its owning group's `SessionHost` noun. |

**Explanation:** the explicit serialized ID removes text that remains in the
common SDK method. The operation exists in the saved selected API version, so
this example is not explained by an absent version or an unassessed compilation.

**Disposition:** no TypeSpec rule update required for the approved common-SDK
contract. The native tests also prove independence from explicit operation IDs.

### Same cause: FileShares explicit operation IDs

The selected FileShares API version is `2026-06-01`. The exact saved operations
and source overrides establish the same difference, not a missing version:

| Authored common method            | Explicit saved operation ID        | Swagger / TypeSpec findings |
| --------------------------------- | ---------------------------------- | --------------------------- |
| `getFileShareSnapshot`            | `FileShareSnapshot_Get`            | 0 / 1                       |
| `createOrUpdateFileShareSnapshot` | `FileShareSnapshot_CreateOrUpdate` | 0 / 1                       |
| `updateFileShareSnapshot`         | `FileShareSnapshot_Update`         | 0 / 1                       |
| `deleteFileShareSnapshot`         | `FileShareSnapshot_Delete`         | 0 / 1                       |

These are methods on the actual `FileShareSnapshots` interface in
[`fileshares.tsp:344-380`](https://github.com/msyyc/azure-rest-api-specs/blob/2cd3c5dd6d00a5f53214fe594afd2aef3f44d3f9/specification/fileshares/resource-manager/Microsoft.FileShares/FileShares/fileshares.tsp#L344).
The following exact source fragment shows the mechanism:

```typespec
@armResourceOperations
interface FileShareSnapshots {
  @operationId("FileShareSnapshot_Get")
  getFileShareSnapshot is ArmResourceRead<FileShareSnapshot, BaseParameters<FileShareSnapshot>>;
}
```

The saved GET on
`/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.FileShares/fileShares/{resourceName}/fileShareSnapshots/{name}`
has `"operationId": "FileShareSnapshot_Get"`. PUT, PATCH and DELETE on that same
route carry the other three explicit IDs. The fifth, compliant list operation has
`FileShareSnapshot_List` and common method `listByFileShare`; neither linter reports it.

All four additional findings enforce the approved common-SDK contract.
**Disposition:** no TypeSpec rule update required; exact wire equivalence is not claimed.

## Gap example: AutoRest-only operation-group relocation

- **Classification:** count-only.
- **Status:** intentional common-SDK ownership boundary.
- **Project/API version:** `specification/network/resource-manager/Microsoft.Network/Network/Vmss` / `2018-10-01`.
- **Source:** [`routes.tsp`](https://github.com/msyyc/azure-rest-api-specs/blob/2cd3c5dd6d00a5f53214fe594afd2aef3f44d3f9/specification/network/resource-manager/Microsoft.Network/Network/Vmss/routes.tsp#L42)
  and [`back-compatible.tsp:118-128`](https://github.com/msyyc/azure-rest-api-specs/blob/2cd3c5dd6d00a5f53214fe594afd2aef3f44d3f9/specification/network/resource-manager/Microsoft.Network/Network/Vmss/back-compatible.tsp#L118).

```typespec
interface NetworkInterfacesOperationGroup {}
```

Its authored method is `listVirtualMachineScaleSetNetworkInterfaces`. The source
relocates it only for the AutoRest emitter:

```typespec
@@clientLocation(
  Microsoft.Compute.NetworkInterfacesOperationGroup.listVirtualMachineScaleSetNetworkInterfaces,
  Microsoft.Compute.NetworkInterfaces,
  "autorest"
);
```

The saved GET on
`/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Compute/virtualMachineScaleSets/{virtualMachineScaleSetName}/networkInterfaces`
has:

```json
{ "operationId": "NetworkInterfaces_ListVirtualMachineScaleSetNetworkInterfaces" }
```

| Exact differing target                 | Swagger / TypeSpec findings | Cause                                                                                            |
| -------------------------------------- | --------------------------- | ------------------------------------------------------------------------------------------------ |
| Scale-set-level network-interface list | 1 / 0                       | AutoRest group is `NetworkInterfaces`; common source group is `NetworkInterfacesOperationGroup`. |
| Scale-set-level public-IP-address list | 1 / 0                       | AutoRest group is `PublicIPAddresses`; common source group is `PublicIPAddressesOperationGroup`. |

The second method is `listVirtualMachineScaleSetPublicIPAddresses`, on
`PublicIPAddressesOperationGroup`, with the same `"autorest"`-scoped relocation.
Its exact saved GET route replaces the final `networkInterfaces` segment above
with `publicipaddresses` and carries
`PublicIPAddresses_ListVirtualMachineScaleSetPublicIPAddresses`.

The other three saved observations correspond to the virtual-machine-level
methods listed in the native receipt; both linters report those three.
Thus the project's 5 / 3 raw difference is not repeated-input multiplicity.
Source inspection, the scoped decorator, captured findings and the actual
common-owner metadata establish the boundary. The saved
[semantic metadata](semantic-operation-metadata.json) independently records both
`OperationGroup` owners and the three shorter common owners. This is not a trace
of the historical AutoRest emitter's internal execution.

**Disposition:** no TypeSpec rule update required. The common policy does not
apply AutoRest-only relocation or remove arbitrary `OperationGroup` suffixes.

## Network reference and attribution evidence

The saved Network shard has 154 individual occurrences at 11 distinct exact
JSON paths. The selected project has 19 Swagger files. Nine validator input
files produced these findings. Per-path repetition ranges from 9 to 15.

Eleven observations retain reported source documents. The other 143 have
`sourceAttribution: input-fallback` and empty `sourceDocuments`. Their
`swaggerFile` is the input fallback, not proof of the defining source document.
Exact JSON-pointer lookup across the 19 inventoried documents finds one candidate
definition for every target. This locates saved targets but does not restore
missing callback source attribution.

The deterministic extraction preserves all occurrences, per-input multiplicities,
11 candidate definitions and the actual cross-document `$ref` edges. Repeated
JSON paths are conservative location summaries, not independently established
actionable defects. No repeat is silently removed from the raw scorecard.

The completed TypeSpec run reports exactly 11 findings. Independent semantic
metadata captures one source operation for each exact path/verb target, with
zero HTTP metadata diagnostics. All 11 map to individual source diagnostics.
Per-target raw Swagger multiplicities are 10, 9 and nine groups of 15, versus
one TypeSpec finding each: `10 + 9 + 9 * 15 = 154`; excess is 143.
All 154 observations remain in the published member shard.

The 143 fallback observations and the raw excess happen to have the same total;
this is not proof that each excess occurrence has restored callback attribution.
The extraction retains nine input counts, the 19-file inventory, exact defining
candidates and reference edges. Actual callback provenance for those 143
observations remains unavailable.

### Gap example: repeated Network operation observations

- **Classification:** count-only.
- **Status:** explained saved-observation multiplicity; callback attribution remains limited.
- **Project/API version:** Network / `2026-03-01`.
- **Source:** [`VirtualHub.tsp:164-166`](https://github.com/msyyc/azure-rest-api-specs/blob/2cd3c5dd6d00a5f53214fe594afd2aef3f44d3f9/specification/network/resource-manager/Microsoft.Network/Network/Network/VirtualHub.tsp#L164).

```typespec
@action("effectiveRoutes")
@autoRoute
getEffectiveVirtualHubRoutes is ArmResourceActionAsync<
```

The exact saved POST target ends with
`/providers/Microsoft.Network/virtualHubs/{virtualHubName}/effectiveRoutes`.
Its unique exact-pointer definition in `virtualWan.json` contains:

```json
{ "operationId": "VirtualHubs_GetEffectiveVirtualHubRoutes" }
```

| Engine          | Observed result                                                                                          |
| --------------- | -------------------------------------------------------------------------------------------------------- |
| Swagger linter  | 10 retained observations at that exact operation-ID JSON path                                            |
| TypeSpec linter | One finding on `VirtualHub.tsp:166:3`, common owner `VirtualHubs`, method `getEffectiveVirtualHubRoutes` |

**Explanation:** repeated validator-input observations describe the same saved
route/verb target; source lint reports the authored operation once. The exact
semantic HTTP join independently identifies that source operation. This does
not establish a new full-corpus actionable identity or reconstruct callback
source attribution.

**Disposition:** no TypeSpec rule update required. Retain all raw observations,
the exact route/verb grouping and attribution limitation separately.

## Gap example: Resources casing and explicit route bridges

- **Classification:** count-only.
- **Status:** intentional common-SDK naming boundary; bridge spelling differences explained.
- **Project/API version:** Resources / `2025-04-01`.
- **Source:** [`routes.tsp:68-71`](https://github.com/msyyc/azure-rest-api-specs/blob/2cd3c5dd6d00a5f53214fe594afd2aef3f44d3f9/specification/resources/resource-manager/Microsoft.Resources/resources/routes.tsp#L68).

```typespec
@tag("Providers")
@route("/subscriptions/{subscriptionId}/providers/{resourceProviderNamespace}/providerPermissions")
@get
providerPermissions(
```

The exact saved GET operation contains:

```json
{ "operationId": "Providers_ProviderPermissions" }
```

| Exact operation         | Swagger / TypeSpec findings | Evidence                                                                                     |
| ----------------------- | --------------------------- | -------------------------------------------------------------------------------------------- |
| `providerPermissions`   | 1 / 0                       | Actual owner `Providers`; lowercase common method does not contain case-sensitive `Provider` |
| `listByResourceGroup`   | 1 / 1                       | Exact route/verb and authored source-coordinate join                                         |
| `moveResources`         | 1 / 1                       | Explicit legacy parameter-rename bridge                                                      |
| `validateMoveResources` | 1 / 1                       | Explicit legacy parameter-rename bridge                                                      |
| **Total**               | **4 / 3**                   | Complete accounting                                                                          |

**Explanation:** serialized casing accounts for the one excess finding.
The two other route spelling differences do not represent missing findings.
Saved Swagger uses `{sourceResourceGroupName}`, while captured HTTP metadata
uses `{resourceGroupName}`. The source explicitly annotates each operation:

```typespec
@Azure.ResourceManager.Legacy.renamePathParameter(
  "resourceGroupName",
  "sourceResourceGroupName"
)
moveResources is ArmResourceActionAsync<
```

The same annotation precedes `validateMoveResources`. Both source coordinates,
the exact saved POST paths and each individual source diagnostic are retained in
[semantic-route-bridges.json](semantic-route-bridges.json). The original
[automatic correspondence](semantic-correspondence.json) remains unchanged,
including its unresolved automatic spellings. Only these two explicitly
annotated operations are bridged; no generic placeholder normalization is used.

**Disposition:** no TypeSpec rule update required. The group-name comparison is
common-SDK policy, not exact serialized-ID parity.

## Validation and finite recovery

Completed full-3 at216/corec2b/specs6eee provides all490 source-native/metadata successes, exact canonical-versus-observer multiset reconciliation, complete input closure and package/baseline audits. Fresh public packet recovery passed all1637indexedfiles and490 projectchannels, with20 representative downloaded common controls. This is saved evidence recovery, not emission/regeneration or whole CI/default/approval evidence. Old unbound run-7 remains excluded; another manifest never seals it.
