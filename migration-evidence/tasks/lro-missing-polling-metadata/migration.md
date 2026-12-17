# LroExtension and XMSLongRunningOperationProperty migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/lro-missing-polling-metadata` is assessed against Swagger linters [`LroExtension`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/lro-extension.md) and [`XMSLongRunningOperationProperty`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/xms-long-running-operation-property.md). Original migration linter PR: [Azure/typespec-azure#5652](https://github.com/Azure/typespec-azure/pull/5652).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed with zero compilation failures or exclusions against pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99`. Reported diagnostics are combined individual occurrences across both mapped Swagger linters (`41` `LroExtension` + `6` `XMSLongRunningOperationProperty` = `47`) versus `lro-missing-polling-metadata` (`20` configured + `0` suppressed = `20`; exhaustive pre-suppression capture across all 490 programs with `0` unmatched configured findings).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |             47 |              20 |

**Assessed coverage:** `lro-missing-polling-metadata` covers **6 / 6 (100.0%)** of `XMSLongRunningOperationProperty` findings (`Advisor` `1`, `Help` `3`, `KeyVault` `2`, plus `1` stricter `HorizonDb` finding) and **14 / 41 (34.1%)** of `LroExtension` findings (`13` custom `PATCH 202` + `1` provider `POST 202` in `Advisor` overlapping `XMSLongRunningOperationProperty`). Empirical pre-suppression cross-checks of all `15` `LroExtension` projects against the three delegated `arm-{put,delete,post}-operation-response-codes` rules confirm those rules fire on **14 / 15** `LroExtension` projects (`211` response-code findings), while custom/unregistered routes such as `Components` (`POST .../purge`: `0` across all 4 rules) and `ApiManagement` (`POST .../reconnect`: `0` `arm-post` hits) escape because `arm-*-operation-response-codes` iterate deprecated `getArmResources(program)` (deferred to [Azure/typespec-azure#6395](https://github.com/Azure/typespec-azure/issues/6395)). Per-member assessments: [LroExtension](members/LroExtension/migration.md) and [XMSLongRunningOperationProperty](members/XMSLongRunningOperationProperty/migration.md).

**Analysis:** PR `#5652`'s deliberate ownership split keeps `XMSLongRunningOperationProperty` at 100% and avoids overlapping `arm-*-operation-response-codes` on registered ARM resources, while leaving custom/unregistered `PUT`/`DELETE`/`POST` `202` routes and Data Plane specs (`az-common.ts`) outside current coverage until `getArmResources` retirement lands. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Both columns use the section 2 two-member scope and exhaustive pre-suppression policy.

| Difference (with evidence) | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [Cross-rule overlap on `Advisor` `POST .../generateRecommendations`](evidence-details.md#1-cross-validator-overlap) | 2 / 1 | 1 | Both `LroExtension` (`202` without LRO marker) and `XMSLongRunningOperationProperty` (`Location` header without LRO marker) fire on the same endpoint; TypeSpec emits `1` consolidated diagnostic. **Coverage status:** covered. **Proposed action:** no code change recommended. |
| [`LroExtension` `PUT`/`DELETE`/non-collection `POST` `202` findings outside `lro-missing-polling-metadata`](members/LroExtension/migration.md) | 27 / 27 | 0 | `7` `PUT`, `6` `DELETE`, and `14` `POST` `202` operations (`RecoveryServicesBackup` `10`, `AppService` `3`, `CognitiveServices` `2`, `SecuritySolutionsAPI` `2`, plus `10` single-hit projects). Delegated `arm-{put,delete,post}-operation-response-codes` fire in `14 / 15` projects on registered resources, but miss custom/unregistered routes (`Components` `POST .../purge`, `ApiManagement` `POST .../reconnect`) because they rely on deprecated `getArmResources(program)`. **Coverage status:** partial coverage (registered resources delegated; custom/legacy routes missing). **Proposed action:** retain PR `#5652` split and defer custom-route retirement to [Azure/typespec-azure#6395](https://github.com/Azure/typespec-azure/issues/6395). |
| [TypeSpec-only finding in `HorizonDb`](evidence-details.md#3-native-only-finding-in-horizondb) | 0 / 0 | 1 | `HorizonDb` cluster `PUT` declares polling headers on `200`/`201` with legacy extension metadata lacking `getLroMetadata` polling semantics. **Coverage status:** stricter TypeSpec semantic check. **Proposed action:** retain check. |

**Raw-count reconciliation:** **`47 - 20 = (2 - 1) + (27 - 0) + (0 - 1) = +1 + 27 - 1 = +27`** (`0` unresolved residual; [evidence-details.md](evidence-details.md)).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Require LRO polling metadata on `PUT`/`PATCH`/`POST`/`DELETE` operations with `Location` or `Azure-AsyncOperation` header on `200`/`201`/`202`/`204` (`XMSLongRunningOperationProperty`) | Covered | Matches `6 / 6` Swagger observations (`Advisor`, `Help`, `KeyVault`) + `1` stricter `HorizonDb` finding (`lro-missing-polling-metadata.ts:59-65`; [member note](members/XMSLongRunningOperationProperty/migration.md)). |
| Require LRO polling metadata on `PATCH 202` and `@armResourceCollectionAction` `POST 202` (`LroExtension` subset) | Covered | Matches `14 / 14` in-contract Swagger observations (`lro-missing-polling-metadata.ts:53-58`; [member note](members/LroExtension/migration.md)). |
| Registered ARM resource `PUT`/`DELETE`/`POST` `202` without polling headers | Delegated (`arm-*-operation-response-codes`) | Empirically verified on `14 / 15` `LroExtension` projects (`211` pre-suppression findings across `arm-{put,delete,post}-operation-response-codes`). |
| Custom/unregistered ARM `PUT`/`DELETE`/`POST` `202` without polling headers & Data Plane specs (`az-common.ts`) | Missing / deferred to `#6395` | `arm-*-operation-response-codes` iterate `getArmResources(program)` only (leaving `Components` `POST .../purge` and `ApiManagement` `POST .../reconnect` uncovered); Data Plane specs are unassessed in this ARM baseline. |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `216ccf8e69` (rule identical on `origin/main` `c626402264`; core `c2b1bf6297`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`).
- **Counting evidence:** [LroExtension](members/LroExtension/migration.md), [XMSLongRunningOperationProperty](members/XMSLongRunningOperationProperty/migration.md), [evidence-details.md](evidence-details.md), [`runs/run-1/coverage.json`](runs/run-1/coverage.json), [`runs/run-1/coverage.md`](runs/run-1/coverage.md), [`runs/run-1/manifest.json`](runs/run-1/manifest.json).
- **Validation:** 490/490 projects assessed with exhaustive pre-suppression reconciliation (`0` unmatched); all 15 `LroExtension` projects additionally cross-checked against `arm-{put,delete,post}-operation-response-codes`; rule enabled in ARM `all` and disabled (`false`) in `@azure-tools/typespec-azure-rulesets/resource-manager`.
- **Follow-ups:** Custom-route `getArmResources` retirement tracked in [Azure/typespec-azure#6395](https://github.com/Azure/typespec-azure/issues/6395) ([Azure/typespec-azure#6444](https://github.com/Azure/typespec-azure/issues/6444) deferred to `#6395`).
