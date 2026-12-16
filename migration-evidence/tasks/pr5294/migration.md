# Consolidated ARM PATCH body migration (4 Swagger rules)

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/no-unsafe-patch-body-properties` is assessed against four Swagger linters:
- [`PatchBodyParametersSchema`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/patch-body-parameters-schema.md) (*production*) — [member report](members/PatchBodyParametersSchema/migration.md)
- [`ConsistentPatchProperties`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/consistent-patch-properties.md) (*production*) — [member report](members/ConsistentPatchProperties/migration.md)
- [`UnSupportedPatchProperties`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/un-supported-patch-properties.md) (*production*) — [member report](members/UnSupportedPatchProperties/migration.md)
- [`PatchPropertiesCorrespondToPutProperties`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/patch-properties-correspond-to-put-properties.md) (*stagingOnly*) — [member report](members/PatchPropertiesCorrespondToPutProperties/migration.md)

Original migration PR: [Azure/typespec-azure#5294](https://github.com/Azure/typespec-azure/pull/5294) (consolidated with `#5481` checks on merged canonical `main`).

## 2. Coverage

### Production ARM baseline (`490 / 490` projects, `swagger-arm-20261117-6eeeaa99`, pre-suppression capture)

| Rule / Scope | Swagger raw (file-indep) | Swagger projects | Covered by TypeSpec | Swagger-only projects |
| --- | ---: | ---: | ---: | ---: |
| `PatchBodyParametersSchema` | 721 | 97 | 94 | 3 (`AzureResilienceManagement`, `ConfidentialLedger`, `SAPDiscoverySites`) |
| `ConsistentPatchProperties` | 154 | 27 | **27 (100%)** | 0 |
| `UnSupportedPatchProperties` | 106 | 44 | 39 | 5 (`DynatraceObservability`, `Elastic`, `Help`, `SecurityConnectorsDevOpsAPI`, `ServiceGroups`) |
| **Combined 3 production rules** | **981** (`431` fi) | **122** | **114** | **8** |
| **TypeSpec (`no-unsafe-patch-body-properties`)** | — | **134** (`1,422` conf + `0` supp = **`1,422`**) | **114** overlap / **20** TS-only | `392 / 490` equal |

### Staging-only supplement (`487 / 487` projects, immutable `swagger-arm-20261026-2cd3c5dd` / `arm-staging-spectral-20261103`)

Because `swagger-arm-20261117-6eeeaa99` has no staging supplement, `PatchPropertiesCorrespondToPutProperties` retains its immutable 487-project staging evaluation (`1,314` raw observations across `335` projects; `111` overlap, `224` staging-only dominated by `1,132` `_.isEqual` whole-schema metadata/readOnly false positives, `148` overlapping with production rules, `29` deferred format/bounds records, and `5` newly absorbed `#5481` structural/type findings). Production and staging totals are kept **separate** to avoid double-counting overlapping observations.

## 3. Why diagnostic counts differ

### Production reconciliation (`490 / 490`, `981` Swagger vs. `1,422` TypeSpec)

| Category | Net (`SW - TS`) | Root cause & disposition |
| --- | ---: | --- |
| **Swagger-higher excess (`8` SW-only + overlapping multi-file/read-create projects)** | **+100** | Primarily Swagger flagging `Read`/`Create`-only effective-input properties excluded by TypeSpec's payload-visibility policy (explaining all `5` `UnSupportedPatchProperties` Swagger-only projects on `properties.provisioningState` and `ConfidentialLedger`'s `location`), plus multi-file Swagger repetition (`981` raw -> `431` fi) and `3` synthetic-discriminator/optionality edge cases. |
| **TypeSpec-higher excess (`20` TS-only + overlapping projects)** | **-541** | Intentional TypeSpec strictness & leaf-level reporting: falsy/array defaults (`= false`, `= 0`, `= ""`) missed by Swagger's truthiness check, generic `@visibility` resource immutability beyond the reserved-field list, recursive references, leaf-level `missing` reporting vs. Swagger parent-level reporting, newly absorbed `#5481` checks (`incompatibleType`, `missingBody`, `nonObjectBody`, `emptyBody`), and unprojected client/version source scope. |

**Exact production reconciliation:** **`981 - 1,422 = +100 - 541 = -441`** (`392 / 490` equal, `0` unresolved residual).

## 4. Function-level coverage

| Behavior | Result | Analysis |
| --- | --- | --- |
| Required/default PATCH input (including falsy/array defaults & inherited `ResourceUpdateAsync`) | Covered | Verified across `490/490` projects and `138 / 138` unit tests. |
| `Read`/`Create`-only effective input exclusion & explicit `Lifecycle.Update` checks | Covered (TypeSpec input policy) | `propertiesOf()` filters non-payload `Read`/`Create`-only properties before checking visibility (`0` `visibility` diagnostics; intentionally differs from Swagger's `x-ms-mutability: ["create"]`). |
| Reserved root immutable fields & generic lifecycle immutability | Covered | Protects `id`, `name`, `type`, `location`, `systemData`, `provisioningState` plus non-`Update` resource properties. |
| Missing properties, ARM-gated body shapes (`missingBody`, `nonObjectBody`, `emptyBody`), and `incompatibleType` | Covered | Preserves RFC 7396 `null` handling and partial plain-object recursion with zero false positives. |
| Nested object fields inside `Record<object>` values, format/bounds constraints, synthesized discriminators | **Accepted bounded scope (`#6445` closed)** | Deliberately bounded in PR `#5294` to avoid false positives; nested `Record<object>` follow-up closed as `not planned` in [Azure/typespec-azure#6445](https://github.com/Azure/typespec-azure/issues/6445) (`~0` corpus gap). |

## NOTES

- **Inputs:** Merged canonical `main` `216ccf8e69` (byte-identical to PR `#5294` head `e8d3f5585b` and `origin/main` `38067df8fc`; core `c2b1bf6297`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, production baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`), plus immutable staging supplement `arm-staging-spectral-20261103` (`e0a2c22b857b`) for `PatchPropertiesCorrespondToPutProperties`.
- **Ruleset status:** Enabled in ARM `all`; currently disabled (`false`) in `@azure-tools/typespec-azure-rulesets/resource-manager`.
- **Receipts:** [evidence-details.md](evidence-details.md), [PatchBodyParametersSchema](members/PatchBodyParametersSchema/migration.md), [ConsistentPatchProperties](members/ConsistentPatchProperties/migration.md), [UnSupportedPatchProperties](members/UnSupportedPatchProperties/migration.md), [PatchPropertiesCorrespondToPutProperties](members/PatchPropertiesCorrespondToPutProperties/migration.md), [`runs/wave1-20261216/manifest.json`](runs/wave1-20261216/manifest.json).
