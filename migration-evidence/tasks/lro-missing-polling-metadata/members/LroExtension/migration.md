# LroExtension migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/lro-missing-polling-metadata` (`PATCH 202` and `@armResourceCollectionAction` `POST 202` checks) is assessed against Swagger linter [`LroExtension`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/lro-extension.md). Member of [lro-missing-polling-metadata migration](../../migration.md).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed against baseline `swagger-arm-20261117-6eeeaa99` with exhaustive pre-suppression capture (`0` suppressed). `LroExtension` reports `41` findings across `15` projects; `lro-missing-polling-metadata` catches `14` directly (`13` custom `PATCH 202` + `1` provider `POST 202` in `Advisor`).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |             41 |              14 |

**Assessed coverage:** **14 / 41 (34.1%)** direct coverage across **5 / 15** projects (`Advisor`, `AppService`, `DomainRegistration`, `Eventhub`, `ServiceBus`). Cross-checking all `15` projects against `arm-{put,delete,post}-operation-response-codes` shows those delegated rules fire on **14 / 15** projects (`211` total response-code findings), while custom/unregistered routes (`Components` `POST .../purge`, `ApiManagement` `POST .../reconnect`) are missed by all four rules because `arm-*-operation-response-codes` rely on deprecated `getArmResources(program)`.

**Analysis:** Keeping PR `#5652`'s ownership split avoids duplicate warnings on registered ARM resources while deferring custom-route coverage to `getArmResources` retirement ([Azure/typespec-azure#6395](https://github.com/Azure/typespec-azure/issues/6395)). See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [Registered & custom `PUT`/`DELETE`/non-collection `POST` `202` routes outside `lro-missing-polling-metadata`](../../migration.md#3-why-diagnostic-counts-differ) | 27 | 0 | `7` `PUT`, `6` `DELETE`, `14` `POST` `202` operations. Registered resource operations are delegated to `arm-{put,delete,post}-operation-response-codes` (`14 / 15` projects fire), whereas custom/unregistered routes (`Components` `POST .../purge`, `ApiManagement` `POST .../reconnect`) remain uncovered. **Coverage status:** partial (custom routes missing). **Proposed action:** retain PR `#5652` split; defer custom routes to [Azure/typespec-azure#6395](https://github.com/Azure/typespec-azure/issues/6395). |

**Raw-count reconciliation:** **`41 - 14 = +27`** (`0` unresolved residual; see [umbrella report](../../migration.md#3-why-diagnostic-counts-differ)).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Custom `PATCH 202` and `@armResourceCollectionAction` `POST 202` without LRO metadata | Covered | Matches `14 / 14` in-contract Swagger observations (`lro-missing-polling-metadata.ts:53-58`). |
| Registered ARM `PUT`/`DELETE`/`POST` `202` without polling headers | Delegated (`arm-*-operation-response-codes`) | Empirically verified on `14 / 15` projects (`211` pre-suppression findings). |
| Custom/unregistered ARM `PUT`/`DELETE`/`POST` `202` & Data Plane specs (`az-common.ts`) | Missing / deferred | Escapes `getArmResources`-only delegated rules (`Components`, `ApiManagement`); deferred to [Azure/typespec-azure#6395](https://github.com/Azure/typespec-azure/issues/6395). |

## NOTES

- **Inputs:** Shared 490/490 pre-suppression assessment on `216ccf8e69` / `6eeeaa99` — see [umbrella NOTES](../../migration.md#notes).
