# PatchPropertiesCorrespondToPutProperties migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/no-unsafe-patch-body-properties` (`missing`, `incompatibleType`, `missingBody`, `nonObjectBody`, `emptyBody`) is assessed against staging-only Swagger linter [`PatchPropertiesCorrespondToPutProperties`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/patch-properties-correspond-to-put-properties.md). Member of [Consolidated ARM PATCH body migration](../../migration.md).

## 2. Coverage

Assessed on the immutable `487 / 487` staging supplement (`arm-staging-spectral-20261103` on `swagger-arm-20261026-2cd3c5dd`) because production baseline `swagger-arm-20261117-6eeeaa99` has no staging supplement. Reported diagnostics are raw staging Swagger observations (`1,314`) versus the `487`-project consolidated TypeSpec run (`1,429` configured; `0` failures).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |          1,314 |           1,429 |

**Assessed coverage:** **111 / 335** staging project overlap (`224` staging-only projects dominated by `1,132` Swagger `_.isEqual` whole-schema metadata/readOnly false positives). Exact equivalent-defect percentage remains unassessed because staging observations overlap heavily with production `ConsistentPatchProperties` and `UnSupportedPatchProperties`.

**Analysis:** Consolidated `#5481` checks capture all genuine structural and type-incompatibility findings (`MachineLearningServices`, `ProviderHub`, `Quota`, `OffAzure`, `NetApp`) without porting `1,132` `_.isEqual` false positives; nested object fields inside `Record<object>` remain intentionally bounded ([Azure/typespec-azure#6445](https://github.com/Azure/typespec-azure/issues/6445) closed as `not planned`). See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [Swagger `_.isEqual` whole-schema metadata / readOnly overchecks (`224` staging-only projects)](../../runs/20261204-consolidated-4-rules/coverage.md) | 1,132 | 0 | Swagger compares whole leaf JSON schemas with `_.isEqual` and fires on description-only or benign partial-schema differences (including `110` `awsconnector` projects). **Coverage status:** confirmed Swagger linter false positive. **Proposed action:** do not port. |
| [Deferred JSON Schema format/bounds constraints](../../runs/20261204-consolidated-4-rules/coverage.md) | 29 | 0 | Format/bounds constraint solver remains intentionally out of scope. **Coverage status:** deferred boundary. **Proposed action:** retain bounded scope. |
| [Matched structural/type findings (`#5481` checks) + overlapping production checks & stricter TypeSpec findings](../../runs/20261204-consolidated-4-rules/differences.md) | 153 | 1,429 | Covers `5` real staging structural/type hits (`incompatibleType` / `missingBody`) plus `3` extra TypeSpec catches (`nonObjectBody` / `emptyBody`), `148` overlapping membership checks, and the full consolidated production TypeSpec diagnostics. **Coverage status:** covered for core structural/type defects. **Proposed action:** retain current checks. |

**Raw-count reconciliation:** **`1,314 - 1,429 = (1,132 - 0) + (29 - 0) + (153 - 1,429) = +1,132 + 29 - 1,276 = -115`** (`0` unresolved residual; [differences.md](../../runs/20261204-consolidated-4-rules/differences.md)).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| ARM PATCH body shape (`missingBody`, `nonObjectBody`, `emptyBody`) and `incompatibleType` | Covered | Catches `void`, `Record<unknown>`/scalar/array, empty `{}`, and incompatible map value types (`MachineLearningServices`, `ProviderHub`, `Quota`, `OffAzure`, `NetApp`) with zero false positives. |
| Whole-schema `_.isEqual` metadata diffs, format/bounds constraints, nested `Record<object>` fields | Deferred / not ported | `1,132` `_.isEqual` diffs are Swagger false positives; format/bounds (`29`) and nested `Record<object>` ([Azure/typespec-azure#6445](https://github.com/Azure/typespec-azure/issues/6445), closed `not planned`) remain intentionally bounded. |

## NOTES

- **Inputs:** Immutable staging supplement `arm-staging-spectral-20261103` (`e0a2c22b857b`) on `2cd3c5dd` (`487` projects), consolidated PR `#5294` head `e8d3f5585b` (byte-identical to canonical `main` `216ccf8e69` and `38067df8fc`).
- **Counting evidence:** [coverage.md](../../runs/20261204-consolidated-4-rules/coverage.md), [differences.md](../../runs/20261204-consolidated-4-rules/differences.md), [umbrella report](../../migration.md).
