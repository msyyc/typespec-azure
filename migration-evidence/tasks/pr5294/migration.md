# Consolidated ARM PATCH body migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/no-unsafe-patch-body-properties` is assessed against Swagger linters [`PatchBodyParametersSchema`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/patch-body-parameters-schema.md), [`ConsistentPatchProperties`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/consistent-patch-properties.md), [`UnSupportedPatchProperties`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/un-supported-patch-properties.md), and [`PatchPropertiesCorrespondToPutProperties`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/patch-properties-correspond-to-put-properties.md). Original migration linter PR: [Azure/typespec-azure#5294](https://github.com/Azure/typespec-azure/pull/5294).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed with zero compilation failures or exclusions against pinned shared production Swagger baseline `swagger-arm-20261117-6eeeaa99`. Reported diagnostics in the table below cover the **3 production Swagger linters** (`721` `PatchBodyParametersSchema` + `154` `ConsistentPatchProperties` + `106` `UnSupportedPatchProperties` = `981`; `431` file-independent) versus `no-unsafe-patch-body-properties` (`1,422` configured + `0` suppressed = `1,422`; exhaustive pre-suppression capture across all 490 programs with `0` unmatched configured findings). The 4th `stagingOnly` Swagger linter (`PatchPropertiesCorrespondToPutProperties`) is evaluated separately on the immutable `487`-project staging supplement (`arm-staging-spectral-20261103`: `1,314` staging observations across `335` projects; `111` overlap; `1,132` `_.isEqual` whole-schema false positives) because `swagger-arm-20261117-6eeeaa99` has no staging supplement; keeping production and staging separate avoids double-counting overlapping observations.

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |            981 |           1,422 |

**Assessed coverage:** Across the 3 production rules on `490 / 490` projects, project overlap is **114 / 122 (93.4%)** (`8` Swagger-only projects; `20` TypeSpec-only projects; `392 / 490` equal): `ConsistentPatchProperties` **27 / 27 (100.0%)**, `PatchBodyParametersSchema` **94 / 97 (96.9%)**, and `UnSupportedPatchProperties` **39 / 44 (88.6%)**. Per-member assessments are preserved in [PatchBodyParametersSchema](members/PatchBodyParametersSchema/migration.md), [ConsistentPatchProperties](members/ConsistentPatchProperties/migration.md), [UnSupportedPatchProperties](members/UnSupportedPatchProperties/migration.md), and [PatchPropertiesCorrespondToPutProperties](members/PatchPropertiesCorrespondToPutProperties/migration.md). Exact cross-rule comparable-defect counts remain unassessed.

**Analysis:** All `5` `UnSupportedPatchProperties` Swagger-only projects reflect TypeSpec's intentional `Read`/`Create`-only effective-input policy, while the TypeSpec linter catches falsy/array defaults, generic lifecycle immutability, leaf-level missing properties, and consolidated `#5481` body-shape/`incompatibleType` defects. Nested object fields inside `Record<object>` values remain intentionally bounded (closed as `not planned` in [Azure/typespec-azure#6445](https://github.com/Azure/typespec-azure/issues/6445)). See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Both columns use the section 2 production 3-rule scope (`981` Swagger vs. `1,422` TypeSpec) and exhaustive pre-suppression policy. Grouped Swagger counts show **file-independent JSONPaths** (`raw / file-independent`).

| Difference (with evidence) | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [Swagger-higher projects (`8` Swagger-only + overlapping multi-file / `Read`-`Create` projects)](evidence-details.md) | 220 / 95 | 120 | Net `+100`: primarily Swagger flagging `Read`/`Create`-only effective-input properties excluded by TypeSpec's payload-visibility policy (explaining all `5` `UnSupportedPatchProperties` Swagger-only projects on `properties.provisioningState` and `ConfidentialLedger` `location`), plus multi-file Swagger duplication (`981` raw -> `431` file-independent) and `3` synthetic-discriminator/optionality edge cases. **Coverage status:** intentional TypeSpec input policy + multi-file duplication. **Proposed action:** retain current input policy. |
| [TypeSpec-higher projects (`20` TypeSpec-only + overlapping stricter-check projects)](evidence-details.md) | 761 / 336 | 1,302 | Net `-541`: intentional TypeSpec strictness and leaf-level reporting — falsy/array defaults (`= false`, `= 0`, `= ""`), generic `@visibility` resource immutability beyond the reserved-field list, recursive references, leaf-level `missing` reporting vs. Swagger parent-level reporting, newly absorbed `#5481` checks (`incompatibleType`, `missingBody`, `nonObjectBody`, `emptyBody`), inherited `ResourceUpdateAsync` traversal, and unprojected client/version source scope. **Coverage status:** stricter TypeSpec checks / source scope. **Proposed action:** retain current checks. |

**Raw-count reconciliation:** **`981 - 1,422 = (220 - 120) + (761 - 1,302) = +100 - 541 = -441`** (Swagger-higher excess `+100`; TypeSpec-higher excess `541`; `392 / 490` equal; `0` unresolved residual; staging-only `PatchPropertiesCorrespondToPutProperties` reconciled separately in [its member report](members/PatchPropertiesCorrespondToPutProperties/migration.md)).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Required/default PATCH input (including falsy/array defaults & inherited `ResourceUpdateAsync`) | Covered | Verified across `490 / 490` projects and `138 / 138` unit tests ([PatchBodyParametersSchema](members/PatchBodyParametersSchema/migration.md)). |
| `Read`/`Create`-only effective input exclusion & explicit `Lifecycle.Update` visibility | Reviewed policy difference | `propertiesOf()` excludes non-payload `Read`/`Create`-only properties before checking visibility (`0` `visibility` diagnostics; intentionally differs from Swagger `x-ms-mutability: ["create"]`; [UnSupportedPatchProperties](members/UnSupportedPatchProperties/migration.md)). |
| Reserved root immutable fields & generic lifecycle immutability | Covered | Protects `id`, `name`, `type`, `location`, `systemData`, `provisioningState` plus non-`Update` resource properties. |
| Missing properties, ARM-gated body shapes (`missingBody`, `nonObjectBody`, `emptyBody`), and `incompatibleType` | Covered | Leaf-level reporting with RFC 7396 `null` handling and partial plain-object recursion ([ConsistentPatchProperties](members/ConsistentPatchProperties/migration.md)). |
| Nested object fields inside `Record<object>`, format/bounds constraints, synthesized discriminators | Deferred / bounded scope | Deliberately bounded in PR `#5294` to avoid false positives; nested `Record<object>` follow-up [Azure/typespec-azure#6445](https://github.com/Azure/typespec-azure/issues/6445) closed as `not planned` ([PatchPropertiesCorrespondToPutProperties](members/PatchPropertiesCorrespondToPutProperties/migration.md)). |

## NOTES

- **Inputs:** Merged candidate `Azure/typespec-azure` `216ccf8e69` (byte-identical to PR `#5294` head `e8d3f5585b` and `origin/main` `38067df8fc`; core `c2b1bf6297`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, production baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`), and immutable staging supplement `arm-staging-spectral-20261103` (`e0a2c22b857b`) for `PatchPropertiesCorrespondToPutProperties`.
- **Counting evidence:** [evidence-details.md](evidence-details.md), [PatchBodyParametersSchema](members/PatchBodyParametersSchema/migration.md), [ConsistentPatchProperties](members/ConsistentPatchProperties/migration.md), [UnSupportedPatchProperties](members/UnSupportedPatchProperties/migration.md), [PatchPropertiesCorrespondToPutProperties](members/PatchPropertiesCorrespondToPutProperties/migration.md), [`runs/wave1-20261216/manifest.json`](runs/wave1-20261216/manifest.json).
- **Validation:** 490/490 production projects assessed with exhaustive pre-suppression reconciliation (`0` unmatched); `138 / 138` unit tests passing; rule enabled in ARM `all` and disabled (`false`) in `@azure-tools/typespec-azure-rulesets/resource-manager`.
- **Follow-ups:** [Azure/typespec-azure#6445](https://github.com/Azure/typespec-azure/issues/6445) closed as `not planned`.
