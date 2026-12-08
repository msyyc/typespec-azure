# LroExtension + XMSLongRunningOperationProperty migration

## 1. Scope

- **TypeSpec linter:** `@azure-tools/typespec-azure-resource-manager/lro-missing-polling-metadata`
- **Original Swagger linters:**
  - [`LroExtension`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/lro-extension.md) — [member report](members/LroExtension/migration.md)
  - [`XMSLongRunningOperationProperty`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/xms-long-running-operation-property.md) — [member report](members/XMSLongRunningOperationProperty/migration.md)
- **Original migration linter PR:** [Azure/typespec-azure#5652](https://github.com/Azure/typespec-azure/pull/5652)

## 2. Coverage

Assessed across all **490 / 490** ARM TypeSpec projects in the frozen shared Swagger baseline (`swagger-arm-20261117-6eeeaa99`; `0` failed or unassessed projects; `0` diagnostics under default project configuration because the rule is enabled in ARM `all` and disabled in `@azure-tools/typespec-azure-rulesets/resource-manager`).

| Count | Swagger linter | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics | 47 | 20 |

**Analysis:** **Assessed coverage:** Across 490 real ARM projects, `@azure-tools/typespec-azure-resource-manager/lro-missing-polling-metadata` covers **100.0% (6 / 6)** of `XMSLongRunningOperationProperty` findings (`Advisor` 1, `Help` 3, `KeyVault` 2) and **34.1% (14 / 41)** of `LroExtension` findings (`13` custom PATCH `202` operations + `1` provider POST `202` in `Advisor` that also fires `XMSLongRunningOperationProperty`), plus **1** native-only finding (`HorizonDb` legacy PUT LRO headers). The remaining **27** `LroExtension` Swagger occurrences fall outside this rule's contract (registered resource PUT/DELETE/POST operations owned by existing ARM response-code rules or legacy/suppressed handwritten operations). See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

| Difference (with evidence) | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | Analysis |
| --- | --- | ---: | --- |
| Cross-validator overlap on `Advisor` `POST .../generateRecommendations` ([details](evidence-details.md#1-cross-validator-overlap)) | 2 / 1 | 1 | Both `LroExtension` (`202` without `x-ms-long-running-operation: true`) and `XMSLongRunningOperationProperty` (`Location` header without LRO extension) fire on the same endpoint; the consolidated TypeSpec rule emits one diagnostic. **Coverage status:** covered. **Proposed action:** none (expected many-to-one consolidation). |
| `LroExtension` findings outside this rule's native contract ([details](evidence-details.md#2-lroextension-findings-outside-lro-missing-polling-metadata)) | 27 / 27 | 0 | Registered resource PUT (`7`), DELETE (`6`), and POST (`14`) operations returning `202` without LRO metadata (largest: `RecoveryServicesBackup` `10`, `AppService` `3`, `CognitiveServices` `2`, `SecuritySolutionsAPI` `2`, plus `10` single-occurrence projects). Registered lifecycle/action response codes are owned by `arm-put-operation-response-codes`, `arm-delete-operation-response-codes`, and `arm-post-operation-response-codes`, or are legacy/suppressed handwritten routes. **Coverage status:** intentionally outside this rule's contract (partial Swagger coverage). **Proposed action:** retain existing rule ownership split; no change to `lro-missing-polling-metadata`. |
| Native-only finding in `HorizonDb` ([details](evidence-details.md#3-native-only-finding-in-horizondb)) | 0 / 0 | 1 | `HorizonDb` cluster PUT declares polling headers on `200`/`201` with legacy LRO metadata lacking native `getLroMetadata` polling semantics (`x-ms-long-running-operation: true` is emitted via legacy extension, satisfying Swagger but not native polling metadata). **Coverage status:** stricter native semantic check. **Proposed action:** retain native semantic check (back-compat suppression in specs PR). |

**Signed reconciliation (`Swagger - TypeSpec`):** `47 - 20 = +27` = `+1` (cross-validator overlap in `Advisor`) `+ 27` (`LroExtension` occurrences outside this rule's contract) `- 1` (`HorizonDb` native-only semantic finding) `+ 0` (unresolved).

## 4. Function-level coverage

| Behavior | Result | Analysis |
| --- | --- | --- |
| Require native polling metadata on PUT/PATCH/POST/DELETE operations whose explicit numeric `200`/`201`/`202`/`204` response has a case-insensitive `Location` or `Azure-AsyncOperation` header (`XMSLongRunningOperationProperty`) | Covered | Matches 6 / 6 Swagger findings (`Advisor`, `Help`, `KeyVault`) plus 1 stricter native semantic finding (`HorizonDb`) and unit tests in `lro-missing-polling-metadata.test.ts`. |
| Require native polling metadata on custom PATCH and marked ARM provider/collection POST operations with explicit numeric `202` (`LroExtension` subset) | Covered | Matches 14 / 14 in-contract Swagger findings (`AppService` 9, `Eventhub` 2, `DomainRegistration` 1, `ServiceBus` 1, `Advisor` 1). |
| Registered resource PUT/DELETE/POST `202` operations without polling headers (`LroExtension` remainder) | Partial / delegated to existing ARM rules | Owned by `arm-put-operation-response-codes`, `arm-delete-operation-response-codes`, and `arm-post-operation-response-codes`; 27 Swagger occurrences are not duplicated by this rule. |
| Exclude GET/HEAD operations, non-polling headers (`Operation-Location`, `Retry-After`), and non-matching status codes | Covered | Verified across 482 compliant ARM projects and unit tests. |

## NOTES

- **Assessed revision & baseline:** `Azure/typespec-azure` `main` @ `216ccf8e69c96faa956791399edc4fe648bd70d9` (`core` @ `c2b1bf62972de761df5aefe4337d611dc5e25c34`, merged rule PR [#5652](https://github.com/Azure/typespec-azure/pull/5652)), pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99` (`msyyc/azure-rest-api-specs` `evidence/shared-swagger-baseline` @ `2c35e1f6a7139768b03234983ad201d8fefa4d0b`, specs commit `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`), `--baseline-policy frozen-reference`.
- **Specs suppression cross-check:** All 20 native diagnostics across 8 projects (`Advisor` 1, `DomainRegistration` 1, `Eventhub` 2, `Help` 3, `HorizonDb` 1, `KeyVault` 2, `ServiceBus` 1, `AppService` 9) match the 20 suppressions in `Azure/azure-rest-api-specs#48638`.
- **Supporting evidence:** [LroExtension](members/LroExtension/migration.md), [XMSLongRunningOperationProperty](members/XMSLongRunningOperationProperty/migration.md), [evidence-details.md](evidence-details.md), [coverage.md](runs/run-1/coverage.md), [coverage.json](runs/run-1/coverage.json), [manifest.json](runs/run-1/manifest.json).
