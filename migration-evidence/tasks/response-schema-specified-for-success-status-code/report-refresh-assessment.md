# PUT required bodies: PR6489 assessment

## Differing-project summary

Only Network differs in the actual mapped PUT200/201 slice.

| Project / exact target                                         | Swagger raw / valid groups | TypeSpec raw / valid targets | Coverage status, exact cause and proposed action                                                                        |
| -------------------------------------------------------------- | -------------------------: | ---------------------------: | ----------------------------------------------------------------------------------------------------------------------- |
| Network `SwapResources.create`, `SwapResource.tsp:129`, PUT200 |                     15 / 1 |                        1 / 1 | One actual missing-body check, repeated original validation observations. Preserve raw multiplicity, not extra defects. |

The other eight original contexts contribute 8/8 raw. The [full 490-project CSV](runs/refresh-20261228-pr6489/project-accounting.csv) preserves all matching/zero projects. Signed raw difference is +14, with positive 14 and negative 0.

## Independent predicates and correspondence

The [original function](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/packages/rulesets/src/spectral/functions/response-schema-specified-for-success-status-code.ts) loops existing PUT 200 and 201 responses separately and reports when schema is absent. Each diagnostic includes its checked status in the message; status identity is retained even though the JSON path ends at the PUT operation.

All 23 captured original occurrences are 200 checks in nine distinct project/PUT/status contexts. All nine TypeSpec events have actual source/selected PUT200 responses with a missing body. Event operation identity plus exact source/selected route/verb/status/body and the retained same-status wire witness establish each pair. Source-node candidates or names alone do not.

| Project                | Original raw / groups | TypeSpec scoped events | Exact current target                                                                                          |
| ---------------------- | --------------------: | ---------------------: | ------------------------------------------------------------------------------------------------------------- |
| Automation             |                 1 / 1 |                      1 | `DscNodeConfigurations.createOrUpdate`, `DscNodeConfiguration.tsp:45`                                         |
| HDInsight              |                 4 / 4 |                      4 | `Extensions.enableMonitoring/enableAzureMonitor/enableAzureMonitorAgent/create`, `routes.tsp:161/201/241/279` |
| Marketplace            |                 1 / 1 |                      1 | `PrivateStores.createOrUpdate`, `PrivateStore.tsp:43`                                                         |
| Network                |                15 / 1 |                      1 | `SwapResources.create`, `SwapResource.tsp:129`                                                                |
| RecoveryServicesBackup |                 1 / 1 |                      1 | `BackupResourceEncryptionConfigs.update`, `BackupResourceEncryptionConfigExtendedResource.tsp:74`             |
| SQL                    |                 1 / 1 |                      1 | `MaintenanceWindowsOperationGroup.createOrUpdate`, `MaintenanceWindows.tsp:57`                                |

All nine events are captured suppressed. Source compatibility directives do not make the underlying bodyless response compliant.

**Gap analysis and decision:** observed original coverage is complete at these nine contexts; no code change is justified solely by Network repetition. This is not general equivalence or independent coverage of every 201/ordering branch.

## Exact mixed-owner accounting

The same sealed capture has 379 events. The only mapped required-PUT slice is the **nine actual default/PUT/200 events**, not the whole default family.

| Owner family     | Raw events | Disposition for this report                                                                                   |
| ---------------- | ---------: | ------------------------------------------------------------------------------------------------------------- |
| default          |         66 | Nine PUT200 included. Other 57 excluded: 36 valid other-verb 2xx source checks and 21 wrong first-404 checks. |
| shouldBeEmpty200 |         41 | DELETE forbidden-body requirement, excluded.                                                                  |
| shouldBeEmpty202 |        260 | Different status/body requirement, excluded.                                                                  |
| shouldBeEmpty204 |         12 | Forbidden-body requirement across actual verbs, excluded.                                                     |
| Total            |        379 | Nine included, 370 excluded, no lost raw events.                                                              |

The 36 valid broader default events are 25 GET200, 10 PATCH200 and one POST201. They are not 36 additional original PUT findings or a recall gain. The remaining 21 are independently false under the documented success-body requirement.

## First-404 false positives

There are **21 distinct actual default-family source targets** whose first non-202/204 response is bodyless404: Search2 and AppService19. They are outside the mapped PUT slice, but are a current confirmed TypeSpec owning-predicate defect—not approved additional enforcement.

Representative Search source is `SharedPrivateLinkResources.delete`, `SharedPrivateLinkResource.tsp:83`. It customizes a standard async DELETE to return accepted/no-content/not-found responses. Actual source metadata is:

```json
[
  { "statusCodes": 202, "variants": [{ "hasBody": false }] },
  { "statusCodes": 204, "variants": [{ "hasBody": false }] },
  { "statusCodes": 404, "variants": [{ "hasBody": false }] },
  { "statusCodes": "*", "variants": [{ "hasBody": true }] }
]
```

This is the retained response/body subset, not regenerated Swagger. TypeSpec `responses.find(v => v.statusCodes !== 204 && v.statusCodes !== 202)` selects404, then emits “The body of responses with success (2xx) status codes … should not be empty.” No required success body exists in this selected branch. The original PUT rule does not select DELETE.

| Exact target                                                  | Swagger mapped check | TypeSpec default event | Assessment                                                             |
| ------------------------------------------------------------- | -------------------: | ---------------------: | ---------------------------------------------------------------------- |
| Search service `SharedPrivateLinkResources.delete`            |                    0 |                      1 | Wrong-status false positive, outside PUT scope.                        |
| Search client `SharedPrivateLinkResourcesDeleteCustomization` |                    0 |                      1 | Same first404 mechanism, distinct source target.                       |
| AppService service/client targets listed in accounting        |                    0 |                     19 | Actual first404/bodyless witnesses, not inferred from total agreement. |

All 21 exact operation/source/status records are retained in [accounting](runs/refresh-20261228-pr6489/accounting.json). AppService examples include Sites/WebApps host-secret deletes, FunctionEnvelope deletes, ProcessInfo deletes, SiteExtensionInfo deletes and their client overrides. Different source owners remain distinct.

**Gap analysis and decision:** keep [Azure/typespec-azure#6439](https://github.com/Azure/typespec-azure/issues/6439) visible. Its historical “not planned” state is not policy approval. A prospective owning-rule correction belongs in `no-response-body.ts`: select actual numeric success statuses rather than any non-202/204 response, and evaluate material required-body statuses independently. It needs this real 202/204/404 DELETE violation control, a compliant error-only/HEAD/POST200 control and an earlier-good200/later-empty201 regression. No production fix or new capture is authorized by this report refresh.

## First-response and exemption limits

Swagger checks both existing 200 and 201 independently. The current TypeSpec source only checks the first non-202/204 response, without a 2xx filter. An earlier good200 can hide an empty201; the captured nine original positives are all200, so they do not measure that missing branch. Do not report a fabricated 201 miss count.

HEAD returns before every branch; POST/DELETE200 are exempt from required bodies. The separate 202/204 forbidden-body branches have their own counts and cannot be attributed to this original rule. Current alias/inherited-endpoint tests preserve the source targets, but do not settle every response-order/range shape.

**Gap analysis and decision:** known broader predicate defects remain missing/different functionality even though the nine observed PUT contexts match. Preserve ownership, proposed controls and pending decisions; do not turn “no immediate change in this report task” into equivalence.

## Current controls, source and publication boundary

[Source4782bf](https://github.com/Azure/typespec-azure/blob/4782bf32fc101ca7a4e961fba1180af3a9af1430/packages/typespec-azure-resource-manager/src/rules/no-response-body.ts), coreb2a/compiler1.19, 26 focused tests and six canonical/instrumented compilations are independently bound by [the sealed manifest](runs/refresh-20261228-pr6489/manifest.json) and [validation](runs/refresh-20261228-pr6489/validation.json). All 490 programs succeeded; 15 archives/3,005 members and full baseline integrity passed. No author compilation/rerun is claimed.

All manifest-indexed packet files are retained unchanged. Actual compiler input union4,342 is separate from project snapshots4,338. Historical unfiltered379 equality does not prove current case equality. Public replay/publication, PR-wide CI, normal activation and migration acceptance remain unassessed.
