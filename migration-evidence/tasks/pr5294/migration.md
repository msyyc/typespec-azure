# ARM PATCH property migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/no-unsafe-patch-body-properties`
is assessed against all four ARM PATCH Swagger linters:

- [`PatchBodyParametersSchema`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/patch-body-parameters-schema.md)
- [`ConsistentPatchProperties`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/consistent-patch-properties.md)
- [`UnSupportedPatchProperties`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/un-supported-patch-properties.md)
- [`PatchPropertiesCorrespondToPutProperties`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/patch-properties-correspond-to-put-properties.md) (explicit ARM Spectral staging rule, absorbed from [Azure/typespec-azure#5481](https://github.com/Azure/typespec-azure/pull/5481))

Consolidated migration PR: [Azure/typespec-azure#5294](https://github.com/Azure/typespec-azure/pull/5294).
The existing `@azure-tools/typespec-azure-resource-manager/arm-resource-patch` rule remains
unchanged on `main` (and `no-unsafe-patch-body-properties` remains disabled by default in the
shared `resource-manager` ruleset).

## 2. Coverage

The consolidated 4-rule corpus run assessed all **487 / 487** frozen ARM projects (`2cd3c5dd6d00`)
successfully (`0` failed, `0` unassessed). Swagger reuses the unchanged sealed production baseline
(`aceebb4ebf1a`) plus the immutable `arm-staging-spectral` staging supplement (`e0a2c22b857b`)
with no Swagger regeneration. TypeSpec runs `no-unsafe-patch-body-properties` in `target-only` mode
on the unprojected source program. [Raw coverage summary](runs/20261204-consolidated-4-rules/coverage.md);
[structured receipt](runs/20261204-consolidated-4-rules/summary.json).

| Measure | Swagger linters (4 rules) | TypeSpec linter |
| --- | ---: | ---: |
| Projects with findings (overlap / native-only) | 361 | 133 (133 overlap / 0 native-only) |
| Raw reported diagnostics | 2,289 | 1,429 |
| Unique paths / unique source targets | 1,171 | 1,020 |

### Per-member Swagger observations (487 projects)

| Swagger validator | Profile | Raw observations | Projects | Covered by TypeSpec (projects) | Validator-only projects |
| --- | --- | ---: | ---: | ---: | ---: |
| `PatchBodyParametersSchema` | production | 715 | 97 | 95 | 2 |
| `ConsistentPatchProperties` | production | 150 | 26 | 26 | 0 |
| `UnSupportedPatchProperties` | production | 110 | 45 | 40 | 5 |
| `PatchPropertiesCorrespondToPutProperties` | staging | 1,314 | 335 | 111 | 224 |
| **Combined (all 4 rules, unnormalized)** | **prod + staging** | **2,289** | **361** | **133** | **228** |

### TypeSpec diagnostics by check kind

| Check kind | Raw diagnostics | Unique source+message | Projects |
| --- | ---: | ---: | ---: |
| `required` | 478 | 398 | 78 |
| `default` | 443 | 390 | 71 |
| `missing` | 361 | 230 | 33 |
| `immutable` | 138 | 130 | 42 |
| `incompatibleType` *(new from #5481)* | 4 | 1 | 1 |
| `missingBody` *(new from #5481)* | 2 | 2 | 2 |
| `nonObjectBody` *(new from #5481)* | 2 | 2 | 2 |
| `emptyBody` *(new from #5481)* | 1 | 1 | 1 |
| `visibility` | 0 | 0 | 0 |
| **Total** | **1,429** | **1,020** | **133** |

**Analysis:** Consolidating #5481 into `no-unsafe-patch-body-properties` added **+16 raw diagnostics**
over the prior 3-rule PR #5294 run (`1,413 -> 1,429`, `131 -> 133` projects, `0` dropped projects,
`0` native-only projects). Every one of the 16 additions is a verified true positive:

- **4 `incompatibleType`** (`1` unique source target): `MachineLearningServices` `models.tsp:5735`
  (`PartialManagedServiceIdentity.userAssignedIdentities: Record<unknown>` vs resource
  `Record<UserAssignedIdentity>`, shared by 4 resources).
- **2 `missingBody`**: `ProviderHub` (`ProviderMonitorSetting.tsp:42`, `PatchModel = void`) and
  `Quota` (`GroupQuotaSubscriptionId.tsp:98`, `PatchModel = void`).
- **2 `nonObjectBody`**: `MachineLearningServices` (`InferenceEndpoint.tsp:143`, `PatchModel = Record<unknown>`)
  and `OffAzure` (`TomcatWebApplications.tsp:40`, `PatchModel = Record<unknown>`).
- **1 `emptyBody`**: `NetApp` (`Snapshot.tsp:116`, `model SnapshotPatch {}`).
- **7 `default`** *(bonus fix from inherited interface traversal)*: `OracleDatabase` (`models/common.tsp`,
  `vmcluster.tsp`, `networkAnchor.tsp` — 7 falsy boolean defaults `= false` on resources whose PATCH
  operation is inherited via `interface ... extends ResourceUpdateAsync<T, TProperties>`).

Compared against standalone PR #5481's final corpus run, the consolidated rule catches every genuine
correspondence/body/type finding while eliminating **61 false positives** from PR #5481's earlier
type-compatibility draft (45 `armResourceIdentifier` vs `string` same-wire-base mismatches, 12
partial update models inside `Array`/`Record`, and 4 RFC 7396 nullable `Record<T | null>` tag/identity
maps), preserving leaf-level `missing` reporting, and keeping `arm-resource-patch`'s 23 `tags` checks
completely separate. [Full delta and project table](runs/20261204-consolidated-4-rules/differences.md).

## 3. Why diagnostic counts differ

Swagger's 2,289 raw observations span two disjoint rule groups: **975** production observations
(`PatchBodyParametersSchema`, `ConsistentPatchProperties`, `UnSupportedPatchProperties`) and
**1,314** staging observations (`PatchPropertiesCorrespondToPutProperties`, which overlaps heavily
with `ConsistentPatchProperties`/`UnSupportedPatchProperties` and compares whole schemas via `_.isEqual`).
Because raw cross-validator counts are not normalized for overlap across the four Swagger rules,
the table below reconciles the production and staging gaps cleanly by root cause:

| Category | Swagger (4 rules) | TypeSpec | Root cause & disposition |
| --- | ---: | ---: | --- |
| **Swagger false positives: `PatchPropertiesCorrespondToPutProperties` metadata / `_.isEqual` overchecks** | 1,132 | 0 | **Do not port.** Swagger compares whole leaf JSON schemas with `_.isEqual` and fires on description-only, readOnly-in-PUT, or benign partial-schema differences across 224 validator-only staging projects (including 110 `awsconnector` projects). [Staging evidence](runs/20261204-consolidated-4-rules/coverage.md). |
| **Swagger false positives: Read/Create-only effective input** | 138 | 0 | **Intentional TypeSpec input policy.** TypeSpec excludes `@visibility(Lifecycle.Read)` / `@visibility(Lifecycle.Create)` properties from effective PATCH payloads (explaining all 5 `UnSupportedPatchProperties` validator-only projects on `properties.provisioningState` and `ConfidentialLedger`'s `location`). [Attribution](scoped-assessment.md#reported-diagnostic-attribution). |
| **Known deferred gaps: format/bounds constraints & synthetic discriminators** | 32 | 0 | **Deferred / boundary.** 29 staging `PatchPropertiesCorrespondToPutProperties` value/format/bounds records (no full JSON Schema constraint solver) + 3 production synthetic-discriminator/optionality reports (plus 1 mixed report). |
| **Newly absorbed #5481 checks (`incompatibleType`, `missingBody`, `nonObjectBody`, `emptyBody`)** | 5 | 9 | **Covered (exact match + 3 real gaps Swagger missed).** 3 Swagger identity-map occurrences -> 4 raw / 1 unique `incompatibleType` (`MachineLearningServices`); 2 Swagger missing bodies -> 2 `missingBody` (`ProviderHub`, `Quota`); plus 2 `nonObjectBody` (`MachineLearningServices`, `OffAzure`) and 1 `emptyBody` (`NetApp`). |
| **Parent-vs-leaf granularity, cross-rule overlap, and Spectral reporting multiplicity** | 1,034 | 1,008 | **Matched core defects with different reporting granularity.** Encompasses 834 shared production key checks (781 Swagger reports + 52 Spectral multiplicity + 1 mixed report), 52 missing-parent Swagger reports vs 175 TypeSpec leaf diagnostics, and 148 staging membership observations overlapping with `ConsistentPatchProperties`/`UnSupportedPatchProperties`. |
| **Intentional TypeSpec strictness & broader source scope** | 0 | 412 | **Retained by design / source scope.** 192 falsy/array defaults Swagger's truthiness check misses (185 prior + 7 newly caught in `OracleDatabase` via inherited `ResourceUpdateAsync`), 76 generic resource-lifecycle immutability findings outside the reserved-field list, 24 recursive-reference descendants Swagger cannot walk, 91 client-only/other-version source declarations (version projection deferred to [#5875](https://github.com/Azure/typespec-azure/issues/5875)), 21 representation-policy findings, and 7 route/version scope findings. |

*(Note: Individual rows group diagnostics by root-cause family; Swagger's 148 staging membership
observations overlap with production `ConsistentPatchProperties`/`UnSupportedPatchProperties`
checks, so raw totals `975 + 1,314 = 2,289` vs `1,429` are not a 1:1 defect ratio. The exact
production-only raw reconciliation `975 - 1,246 = -271` from the prior 3-rule ledger remains preserved
in [runs/20261124-qualified/accepted-assessment.json](runs/20261124-qualified/accepted-assessment.json).)*

## 4. Function-level coverage

| Behavior | Result | Analysis |
| --- | --- | --- |
| Required/default PATCH input and optional default-free controls | Covered | Covers authored input including falsy defaults (`= false`, `= 0`, `= ""`) and array defaults; inherited `ResourceUpdateAsync` interfaces are now traversed (`+7` findings in `OracleDatabase`). |
| Read/Create-only input and explicit visibility overrides | Covered under TypeSpec input policy | Excludes Read/Create-only input from effective PATCH payloads while checking authored `Lifecycle.Update` visibility. |
| Reserved root immutable fields & generic resource lifecycle immutability | Covered | Retains reserved ARM root field safeguards (`id`, `name`, `type`, `location`, `systemData`, `provisioningState`) plus generic `@visibility`-based resource immutability checks. |
| Partial encoded layout, inheritance, and nested models/arrays/records | Covered | Walks named properties, arrays, and records recursively; validates named PATCH keys against resource `Record<T>` value types without crashing or false-positiving on partial models inside collections. |
| Resource-property type compatibility (`incompatibleType`) | Narrowly covered | Uses `@typespec/compiler/typekit` (`compatibleType`) with standard scalar base alignment, RFC 7396 `null` allowed on properties and `Record` values (rejected in `Array`), and partial plain-object recursion; catches `Record<unknown>` vs `Record<UserAssignedIdentity>` with zero false positives. Format/bounds constraints remain intentionally out of scope. |
| ARM PATCH body shape (`missingBody`, `nonObjectBody`, `emptyBody`) | Covered (ARM-gated) | Strictly gated on ARM resource PATCH operations so non-ARM/multipart/custom-action PATCH operations are unaffected. Catches `void`, `Record<unknown>`/scalar/array, and empty `{}` PATCH models. |
| Synthesized emitted discriminators, non-trivial unions, and version projection | Partial / deferred | Synthesized emitted-only discriminator fields and multi-version projection remain deferred ([#5875](https://github.com/Azure/typespec-azure/issues/5875)). |
| Existing `arm-resource-patch` `tags` requirement | Preserved separately | Kept untouched in `arm-resource-patch` (23 findings) with zero overlap with `no-unsafe-patch-body-properties`. |

## NOTES

- **Inputs:** Published PR #5294 head [`e8d3f5585b`](https://github.com/Azure/typespec-azure/commit/e8d3f5585b94d6ae05f0c16f0a7a8b2d0f3a3ce8)
  (consolidation commit [`7dbbd95555`](https://github.com/Azure/typespec-azure/commit/7dbbd9555574809160add98fb8fb43bf0e6d1c58)),
  core `d27e499be722`, specs `2cd3c5dd6d00`, pinned Swagger baseline `aceebb4ebf1a`,
  and immutable staging supplement `e0a2c22b857b` (`arm-staging-spectral`).
- **Artifacts:** [Consolidated 4-rule summary](runs/20261204-consolidated-4-rules/summary.json),
  [487-project coverage report](runs/20261204-consolidated-4-rules/coverage.md),
  [project/delta differences](runs/20261204-consolidated-4-rules/differences.md), and preserved prior
  3-rule ledger [runs/20261124-qualified/accepted-assessment.json](runs/20261124-qualified/accepted-assessment.json).
- **Local validation:** **138 / 138** unit tests passing (`test/rules/no-unsafe-patch-body-properties.test.ts`
  and `test/rules/patch-operations.test.ts`), ARM build passing, root `pnpm format` and `pnpm lint`
  passing with zero warnings.
- **Companion suppression proposals (historical references from #5481):** public
  [Azure/azure-rest-api-specs#48325](https://github.com/Azure/azure-rest-api-specs/pull/48325)
  and private [Azure/azure-rest-api-specs-pr#31523](https://github.com/Azure/azure-rest-api-specs-pr/pull/31523)
  (access required). Because `no-unsafe-patch-body-properties` remains disabled by default in
  `resource-manager.ts`, enabling it repo-wide is a separate follow-up.

