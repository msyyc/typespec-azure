# OperationIdNounConflictingModelNames migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-client-generator-core/no-operation-group-name-conflict` is assessed against Swagger linter rule [`OperationIdNounConflictingModelNames`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/operation-id-noun-conflicting-model-names.md).
Original migration linter PR: [Azure/typespec-azure#5591](https://github.com/Azure/typespec-azure/pull/5591).

## 2. Coverage

Assessed across all **490 / 490** frozen ARM TypeSpec projects in the shared Swagger baseline (`swagger-arm-20261117-6eeeaa99`; `0` failed or unassessed projects; rule registered in TCGC `all` and disabled in default client-SDK presets; data-plane corpus parity is not assessed by this ARM baseline).
Reported diagnostics are individual source-mode occurrences with exhaustive pre-suppression capture across all 490 compiled programs: **`654` raw Swagger linter diagnostics (`506` file-independent across `59` projects)** versus **`27` TypeSpec linter diagnostics (`27` configured + `0` captured suppressed across `23` projects)**.

| Count | Swagger linter | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics | 654 | 27 |

**Analysis:** **Assessed coverage:** `@azure-tools/typespec-client-generator-core/no-operation-group-name-conflict` enforces the **common-SDK TCGC operation-group vs. reachable API-type naming policy** (once per conflicting operation group, case-sensitive on common SDK names) rather than Swagger's per-operation serialized `operationId` `Noun_Verb` prefix matching. Across 490 ARM projects, `7` projects overlap, `52` are Swagger-only, `16` are TypeSpec-only, and `415` have equal counts. Because the two rules intentionally evaluate different semantic naming domains (common-SDK subclient/type names vs. AutoRest-serialized `operationId` nouns and per-operation repetition), raw totals are not comparable defect counts and equivalent-defect percentages remain **unassessed**. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Grouped Swagger counts below use file-independent `(project, rule, JSON path)` keys. Grouping preserves distinct observations and does not assert equivalent defects. Both columns retain section 2's inclusion and exhaustive pre-suppression policy.

| Difference (with evidence) | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | analysis |
| --- | --- | ---: | --- |
| Multi-file Swagger emission on Swagger-higher projects (primarily `Network`: `161 -> 13`) ([details](evidence-details.md#top-differing-projects)) | 148 (duplicate component) / 0 | 0 | `Network` (`+148`) repeats serialized `operationId` warnings across emitted files. **Coverage status:** emission multiplicity. **Proposed action:** none. |
| Serialized `operationId` `Noun_Verb` heuristic & per-operation reporting vs. per-group common-SDK TCGC policy (59 Swagger-higher projects) ([details](evidence-details.md#top-differing-projects)) | 506 (file-indep) / 506 | 10 | Swagger reports on every operation whose serialized `operationId` prefix matches a Swagger definition name (including AutoRest-only serialized names, case-insensitive matches, and multi-operation groups: e.g., `Automation` `120 -> 0`, `Batch` `35 -> 1`, `MachineLearningServices` `29 -> 1`, `Marketplace` `25 -> 0`, `SQL` `20 -> 2`), whereas TCGC reports once per conflicting common-SDK operation group (`+496`). **Coverage status:** intentional common-SDK policy boundary. **Proposed action:** retain TCGC common-SDK contract; do not port serialized `operationId` splitting. |
| Common-SDK group/type conflicts without serialized Swagger conflict (16 TypeSpec-higher projects, incl. 16 TypeSpec-only) ([details](evidence-details.md#top-differing-projects)) | 0 / 0 | 17 | `16` TypeSpec-only projects (e.g., `AppConfiguration`, `Bulkactions`, `Confluent`, `HDInsight`, `Maintenance`) have genuine common-SDK operation-group vs. reachable type name collisions hidden from Swagger by serialized `operationId` naming or referenced common types (`-17`). **Coverage status:** intentional common-SDK coverage. **Proposed action:** retain check. |

**Raw-count reconciliation:** `654 - 27 = +627 = (+148 multi-file Swagger duplicates) + (+496 serialized operationId / per-operation policy differences across 59 projects) + (-17 common-SDK conflicts across 16 TypeSpec-higher projects) + 0` (unresolved). Directional excesses are `+644` Swagger-higher and `-17` TypeSpec-higher.

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Detect common-SDK operation-group names colliding with reachable common-SDK API type names (once per group) | Covered | Verified across `27` real ARM conflicts in `23` projects and canonical unit tests in `no-operation-group-name-conflict.test.ts`. |
| Honor common `@clientName`, actual subclient ownership, and case-sensitive common scope without allocating unreachable sibling types | Covered | Verified by unit tests in PR [#5591](https://github.com/Azure/typespec-azure/pull/5591). |
| Serialized AutoRest `operationId` `Noun_Verb` prefix parsing & per-operation repetition | Intentionally excluded (common-SDK policy) | Explains the `52` Swagger-only projects; TCGC checks SDK client/model names rather than OpenAPI v2 `operationId` strings. |
| Data-plane real-spec corpus parity | Unassessed | This run evaluates ARM projects only (`swagger-arm-20261117-6eeeaa99`). |

## NOTES

- **Inputs:** Fresh 490-project pre-suppression run at `Azure/typespec-azure` `main` @ `216ccf8e69c96faa956791399edc4fe648bd70d9` (`core` @ `c2b1bf62972de761df5aefe4337d611dc5e25c34`, rule unchanged since PR [#5591](https://github.com/Azure/typespec-azure/pull/5591)), shared Swagger baseline `swagger-arm-20261117-6eeeaa99` (`msyyc/azure-rest-api-specs` `evidence/shared-swagger-baseline` @ `2c35e1f6a7139768b03234983ad201d8fefa4d0b`, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`), `--baseline-policy frozen-reference`.
- **Counting evidence:** [evidence-details.md](evidence-details.md), [coverage.md](runs/run-1/coverage.md), [coverage.json](runs/run-1/coverage.json), [manifest.json](runs/run-1/manifest.json).
- **Validation:** Rule implementation and unit tests (`no-operation-group-name-conflict.test.ts`) merged in PR [#5591](https://github.com/Azure/typespec-azure/pull/5591); 490/490 frozen ARM projects compiled with 0 failures in [manifest.json](runs/run-1/manifest.json).
