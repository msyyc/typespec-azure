# XMSSecretInResponse migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/secret-prop` is assessed against Swagger linter [XMSSecretInResponse](https://github.com/Azure/azure-openapi-validator/blob/main/docs/xms-secret-in-response.md).

## 2. Coverage

Assessed **490 / 490 frozen ARM projects** (`0` failures/exclusions) against pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99` with exhaustive pre-suppression capture (`0` configured + `445` suppressed = **`445`**; `0` unmatched configured findings):

| Count | Swagger linter (raw / file-independent) | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics | 1,496 / 496 | 445 |

**Assessed coverage:** **93 / 104 (89.4%)** Swagger project overlap across `490` projects (`11` Swagger-only projects, `25` TypeSpec-only projects, `361 / 490` equal at `0`). Every one of the **11 Swagger-only projects** is verified by source witness below: **10 / 11** are non-output (`UsageFlags.Output === false`) models/parameters that never appear in any HTTP response (giving **93 / 94 = 98.9%** recall on actual output models), and **1 / 11** (`fluxConfigurations`) is a `string | null` union boundary closed as `not planned` in [Azure/typespec-azure#6442](https://github.com/Azure/typespec-azure/issues/6442).

## 3. Why diagnostic counts differ

| Difference (with evidence) | Swagger raw (file-indep) | TypeSpec | Analysis |
| --- | ---: | ---: | --- |
| [Multi-file Swagger duplication (`SQL`, `Network`)](evidence-details.md#top-project-differences) | 1,067 (`67`) | 36 | `SQL` (`800` raw -> `30` file-indep vs. `15` TS) and `Network` (`267` raw -> `37` file-indep vs. `21` TS) account for `1,000` pure multi-file Swagger duplicate occurrences. |
| [`6` `Migrate` Swagger-only projects (`CommonModels.tsp:118-120`)](evidence-details.md#detailed-causal-notes-and-witnesses) | 6 (`6`) | 0 | **Unreferenced dead model (`UsageFlags.Output === false`):** `MigrationGuidelineContext.contextKey` in `AKSAssessments`, `AvsAssessments`, `HeterogenousAssessments`, `MachineAssessments`, `WebAppAssessments`, and `WebAppCompoundAssessments` has zero references in any operation or response; emitted to Swagger only because `omit-unreachable-types: false`. |
| [`4` input-only / request-parameter Swagger-only projects](evidence-details.md#detailed-causal-notes-and-witnesses) | 5 (`5`) | 0 | **Non-output (`UsageFlags.Output === false`):** `Automation` (`SourceControlSecurityTokenProperties.accessToken`/`refreshToken`), `AzureResilienceManagement` (`ServiceGroupTenantParameters.skipToken`), `ResourceChanges` & `ResourceHistory` (`$skipToken` request options). Swagger scans all `$.definitions.*.properties` regardless of response usage; `secret-prop` intentionally scopes to `UsageFlags.Output`. |
| [`fluxConfigurations` nullable secret property (`models.tsp:467, 1135`)](evidence-details.md#detailed-causal-notes-and-witnesses) | 2 (`2`) | 0 | **Accepted `string \| null` boundary:** `BucketDefinition.accessKey?: string \| null` and `BucketPatchDefinition.accessKey?: string \| null` are TypeSpec `Union` types, not `tk.builtin.string`. Triaged and closed as `not planned` in [Azure/typespec-azure#6442](https://github.com/Azure/typespec-azure/issues/6442). |
| [Other overlapping & TypeSpec-only differences (`ApiManagement`, `BotService`, `AppService`, `25` TS-only projects)](evidence-details.md#top-project-differences) | 416 (`416`) | 409 | Net `+7` (`+89` across overlapping projects where Swagger flags input-only/derived-string/unreferenced definitions, offset by `-82` where TypeSpec flags bare keyword names like `key`, non-`publicKey` names containing `public`, and unemitted/client models). |

**Raw-count reconciliation:** **`1,496 - 445 = (1,067 - 36) + (6 - 0) + (5 - 0) + (2 - 0) + (416 - 409) = +1,051`** (file-independent: `496 - 445 = +51`; `0` unresolved residual).

## 4. Function-level coverage

| Behavior | Result | Analysis |
| --- | --- | --- |
| Unmarked `string` output property ending in one of 8 secret keywords (`access`, `credential`, `secret`, `password`, `key`, `token`, `auth`, `connection`) | Covered (`secret-prop`) | Checks `UsageFlags.Output`, `!isSecret(...)`, and all 8 keywords (`secret-prop.ts:1-74`). Note: `secret-prop.test.ts` currently exercises 4 of 8 keywords (`Auth`, `Password`, `Token`, `Secret`). |
| `{key, value}` 2-property key-value pair exemption | Covered | `isKeyValuePairKeyProp` exempts exact `key` in 2-property `{key, value}` models. |
| `"public"` substring exemption | Stricter in TypeSpec | Swagger exempts any name containing `"public"`; TypeSpec exempts only names ending in `PUBLICKEY`. |
| Input-only and unreferenced definitions | Intentionally excluded | `UsageFlags.Output` avoids false positives on request parameters and dead models (`10 / 11` Swagger-only projects). |
| Derived string scalars (`scalar Token extends string`), nullable strings (`string \| null`), and `@encodedName` wire names | **Accepted boundaries (`#6442` closed)** | `secret-prop.ts` checks strict `property.type === tk.builtin.string` and authored `property.name` (TypeSpec-first policy per PR `#5663`/`#5361`). Reviewed and closed as `not planned` in [Azure/typespec-azure#6442](https://github.com/Azure/typespec-azure/issues/6442). |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `216ccf8e69` (rule identical on `origin/main` `38067df8fc`; core `c2b1bf6297`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`).
- **Ruleset status:** Enabled by default in `@azure-tools/typespec-azure-rulesets/resource-manager`.
- **Receipts:** [evidence-details.md](evidence-details.md), [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json), [`runs/batch-20261215/manifest.json`](runs/batch-20261215/manifest.json).
