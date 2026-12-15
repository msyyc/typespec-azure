# XMSSecretInResponse migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/secret-prop` is assessed against Swagger linter [XMSSecretInResponse](https://github.com/Azure/azure-openapi-validator/blob/main/docs/xms-secret-in-response.md).

## 2. Coverage

The frozen ARM comparison assessed **490 / 490 projects** with **zero compilation failures or exclusions**, reusing the pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99`.

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |          1,496 |             445 |

TypeSpec comprises **0 configured + 445 captured suppressed** diagnostics across **118 projects**, with exact pre-suppression multiset reconciliation (`0` unmatched).

**Assessed coverage:** All 490/490 projects were evaluated. **93 / 104 (89.4%)** Swagger-affected projects overlap with TypeSpec; **11** projects are Swagger-only (`14` raw Swagger diagnostics) and **25** projects are TypeSpec-only.

**Analysis:** Over **92% of the Swagger-higher count excess (`1,031 / 1,120`)** is multi-file Swagger reference duplication in `SQL` (`800` raw / `30` paths vs `15` TypeSpec) and `Network` (`267` raw / `37` paths vs `21` TypeSpec). The 11 Swagger-only projects are **intentional policy differences** (input-only request models checked by Swagger's broad `$.definitions.*.properties` selector while TypeSpec `secret-prop` scopes accurately to `UsageFlags.Output` response models, plus shared `MigrationGuidelineContext.contextKey` in 6 Migrate projects). Conversely, TypeSpec flags **25** TypeSpec-only projects primarily because TypeSpec flags exact bare `"key"` (`54` findings) on models with >=3 properties, whereas Swagger's `!lowerName.startsWith(keyword)` guard skips exact bare keywords. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

| Difference (with evidence)                                                                                                  | Swagger diagnostics (raw / paths) | TypeSpec diagnostics for the same check | analysis                                                                                                                                                                                                                              |
| --------------------------------------------------------------------------------------------------------------------------- | --------------------------------: | --------------------------------------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [`SQL` & `Network`: multi-file Swagger reference multiplicity](evidence-details.md#detailed-causal-notes-and-witnesses)     |                        1,067 / 67 |                                      36 | `SQL` (`800` raw / `30` unique paths vs `15` TypeSpec, `+785`) and `Network` (`267` raw / `37` paths vs `21` TypeSpec, `+246`) repeat shared definitions across many Swagger files and also include input-only models.               |
| [11 Swagger-only projects: input-only request models & shared Migrate `contextKey`](evidence-details.md#detailed-causal-notes-and-witnesses) |                           14 / 14 |                                       0 | `Automation` (`SourceControlSecurityTokenProperties`), `AzureResilienceManagement` (`ServiceGroupTenantParameters.skipToken`), `KubernetesConfiguration/fluxConfigurations` (`BucketDefinition`/`BucketPatchDefinition`), and `ResourceGraph` (2 projects, `$skipToken` request parameters) are input-only models (`UsageFlags.Output === false`), intentionally excluded by `secret-prop`; 6 `Migrate` assessment projects share `CommonModels.tsp:120` `MigrationGuidelineContext.contextKey`. |
| [All other 477 projects (overlap + 25 TypeSpec-only projects, e.g., bare `key` properties)](evidence-details.md#top-project-differences) |                         415 / 415 |                                     409 | Mix of remaining Swagger-higher input-only/derived-string cases (`+75` across e.g. `ApiManagement` +13, `BotService` +9, `AppService` +7) and TypeSpec-higher findings (`-69` across 25 TypeSpec-only + overlap projects) where TypeSpec flags exact bare `"key"` (`54` findings) that Swagger's `!startsWith` check skips, plus non-`publicKey` names containing `"public"`. |

**Raw-count reconciliation:** **`1,496 - 445 = (1,067 - 36) + (14 - 0) + (415 - 409) = +1,031 + 14 + 6 = +1,051`**. Across all 490 projects, Swagger-higher excess is **1,120**, TypeSpec-higher excess is **69**, and **409 / 490** projects have equal raw counts. Exact per-property correspondence within the `415 vs 409` bucket is partially unallocated.

## 4. Function-level coverage

| Behavior                                                                         | Result                                                    | analysis                                                                                                                                                                                             |
| -------------------------------------------------------------------------------- | --------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Output/response `string` property ending with sensitive keyword without `@secret` | Covered (`secret-prop`)                                   | Matches the same 8 keywords (`access`, `credential`, `secret`, `password`, `key`, `token`, `auth`, `connection`) and excludes `publicKey` and 2-property `{key, value}` pairs ([source](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/secret-prop.ts)). |
| Input-only request models (`UsageFlags.Output === false`)                        | Intentional policy difference (more accurate in TypeSpec) | `secret-prop` checks `usages.isUsedAs(property.model, UsageFlags.Output)` to match the response-security guideline (`RPC-Put-V1-13`), whereas Swagger scans all `$.definitions.*.properties`.       |
| Exact bare keyword names (`key`, `password`, `token`, `secret`) on non-KV models | Stricter in TypeSpec                                      | TypeSpec checks `upperName.endsWith(keyword)`; Swagger adds `&& !lowerName.startsWith(keyword)`, skipping exact bare names (driving 54 TypeSpec `key` findings).                                     |
| String scalars derived from `string` (e.g., `scalar CustomSecret extends string`) | Minor potential gap (`property.type === tk.builtin.string`) | `secret-prop` checks exact equality `property.type === tk.builtin.string` rather than derived string scalars, whereas Swagger checks emitted `type === "string"`. Recommend reviewing if custom string scalars should be included. |
| Properties containing `"public"` other than `*publicKey`                         | Stricter in TypeSpec                                      | Swagger skips any property containing `"public"`; TypeSpec excludes only names ending in `"publicKey"`.                                                                                              |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `main` at `216ccf8e69` (core `c2b1bf6297`, Azure `0.74.0`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`). Evidence-only backfill run.
- **Validation:** 490/490 projects assessed with zero compile failures and exact pre-suppression multiset reconciliation. Full evidence: [evidence-details.md](evidence-details.md) and [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json).
