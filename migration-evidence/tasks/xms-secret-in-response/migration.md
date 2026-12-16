# XMSSecretInResponse migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/secret-prop` is assessed against Swagger linter [`XMSSecretInResponse`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/xms-secret-in-response.md).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed with zero compilation failures or exclusions against pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99`. Reported diagnostics are individual occurrences within the unprojected source comparison scope, with exhaustive pre-suppression capture across all 490 programs (`0` configured + `445` suppressed = `445`; `0` unmatched configured findings).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |          1,496 |             445 |

**Assessed coverage:** **93 / 104 (89.4%)** raw Swagger project overlap (`11` Swagger-only projects; `25` TypeSpec-only projects; `361 / 490` equal at `0`). Source inspection of all 11 Swagger-only projects confirms **10 / 11** are non-output (`UsageFlags.Output === false`) models/parameters that never appear in any HTTP response (**93 / 94 = 98.9%** recall on actual output models), and **1 / 11** (`fluxConfigurations`) is a `string | null` union boundary. Exact comparable-defect correspondence across the remaining overlapping projects remains unassessed.

**Analysis:** `1,000` of the `+1,051` raw count excess comes from multi-file Swagger duplication in `SQL` and `Network` (`1,496` raw -> `496` file-independent vs. `445` TypeSpec). All three narrower TypeSpec boundaries (derived string scalars, `string | null`, and `@encodedName` wire names) were reviewed and closed as `not planned` in [Azure/typespec-azure#6442](https://github.com/Azure/typespec-azure/issues/6442). See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Both columns use the section 2 source scope and exhaustive pre-suppression policy. Grouped Swagger counts show **file-independent JSONPaths** (`raw / file-independent`) to separate multi-file Swagger repetition from distinct definitions.

| Difference (with evidence) | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [Multi-file Swagger duplication (`SQL`, `Network`)](evidence-details.md#top-project-differences) | 1,067 / 67 | 36 | `SQL` (`800` raw -> `30` file-independent vs. `15` TypeSpec) and `Network` (`267` raw -> `37` file-independent vs. `21` TypeSpec) account for `1,000` pure multi-file duplicate occurrences plus `+31` file-independent excess. **Coverage status:** covered (multiplicity + non-output/derived-string scope). **Proposed action:** no code change recommended. |
| [`6` `Migrate` Swagger-only projects (`CommonModels.tsp:118-120`)](evidence-details.md#detailed-causal-notes-and-witnesses) | 6 / 6 | 0 | `MigrationGuidelineContext.contextKey` in `AKSAssessments`, `AvsAssessments`, `HeterogenousAssessments`, `MachineAssessments`, `WebAppAssessments`, and `WebAppCompoundAssessments` is an unreferenced dead model (`UsageFlags.Output === false`, emitted only because `omit-unreachable-types: false`). **Coverage status:** intentional response-only scope. **Proposed action:** no code change recommended. |
| [`4` input-only / request-parameter Swagger-only projects](evidence-details.md#detailed-causal-notes-and-witnesses) | 5 / 5 | 0 | `Automation` (`SourceControlSecurityTokenProperties.accessToken`/`refreshToken`), `AzureResilienceManagement` (`ServiceGroupTenantParameters.skipToken`), and `ResourceChanges`/`ResourceHistory` (`$skipToken` request options) are non-output models (`UsageFlags.Output === false`). **Coverage status:** intentional response-only scope. **Proposed action:** no code change recommended. |
| [`fluxConfigurations` nullable secret property (`models.tsp:467, 1135`)](evidence-details.md#detailed-causal-notes-and-witnesses) | 2 / 2 | 0 | `BucketDefinition.accessKey?: string \| null` and `BucketPatchDefinition.accessKey?: string \| null` are TypeSpec `Union` types rather than `tk.builtin.string`. **Coverage status:** deferred narrow-type boundary. **Proposed action:** closed as `not planned` in [Azure/typespec-azure#6442](https://github.com/Azure/typespec-azure/issues/6442). |
| [Other overlapping & TypeSpec-only differences (`ApiManagement`, `BotService`, `AppService`, `25` TypeSpec-only projects)](evidence-details.md#top-project-differences) | 416 / 416 | 409 | Net `+7` (`+89` in overlapping projects where Swagger flags input-only/derived-string/unreferenced definitions, offset by `-82` where TypeSpec flags bare keywords like `key`, non-`publicKey` names containing `public`, and unemitted/client models). **Coverage status:** mixed scope / stricter TypeSpec policy. **Proposed action:** retain current checks. |

**Raw-count reconciliation:** **`1,496 - 445 = (1,067 - 36) + (6 - 0) + (5 - 0) + (2 - 0) + (416 - 409) = +1,031 + 6 + 5 + 2 + 7 = +1,051`** (file-independent: `496 - 445 = +51`; `0` unresolved residual; [evidence-details.md](evidence-details.md)).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Unmarked `string` output property ending in any of 8 secret keywords (`access`, `credential`, `secret`, `password`, `key`, `token`, `auth`, `connection`) | Covered | Checks `UsageFlags.Output`, `!isSecret(...)`, and all 8 keywords (`secret-prop.ts:1-74`). Note: `secret-prop.test.ts` currently exercises 4 of 8 keywords (`Auth`, `Password`, `Token`, `Secret`). |
| `{key, value}` 2-property key-value pair exemption | Covered | `isKeyValuePairKeyProp` exempts exact `key` in 2-property `{key, value}` models. |
| `"public"` substring exemption | Stricter in TypeSpec linter | Swagger linter exempts any name containing `"public"`; TypeSpec linter exempts only names ending in `PUBLICKEY`. |
| Input-only and unreferenced definitions | Reviewed policy difference | `UsageFlags.Output` prevents false positives on request parameters and dead models (`10 / 11` Swagger-only projects). |
| Derived string scalars, nullable strings (`string \| null`), and `@encodedName` wire names | Deferred / policy boundary | `secret-prop.ts` checks `property.type === tk.builtin.string` and authored `property.name` (TypeSpec-first policy per PR `#5663`/`#5361`); follow-up [Azure/typespec-azure#6442](https://github.com/Azure/typespec-azure/issues/6442) closed as `not planned`. |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `216ccf8e69` (rule identical on `origin/main` `38067df8fc`; core `c2b1bf6297`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`).
- **Counting evidence:** [evidence-details.md](evidence-details.md), [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json), [`runs/batch-20261215/manifest.json`](runs/batch-20261215/manifest.json).
- **Validation:** 490/490 projects assessed with exhaustive pre-suppression reconciliation (`0` unmatched); rule enabled by default in `@azure-tools/typespec-azure-rulesets/resource-manager`.
- **Follow-ups:** [Azure/typespec-azure#6442](https://github.com/Azure/typespec-azure/issues/6442) closed as `not planned`.
