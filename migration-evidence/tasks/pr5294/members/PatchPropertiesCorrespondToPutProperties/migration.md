# Member Report: PatchPropertiesCorrespondToPutProperties

Part of umbrella report [Consolidated ARM PATCH body migration](../../migration.md).

- **Profile:** `stagingOnly` (`487 / 487`, immutable staging supplement `arm-staging-spectral-20261103` on `2cd3c5dd`, since `swagger-arm-20261117-6eeeaa99` has no staging supplement).
- **Coverage:** `1,314` raw staging observations across `335` projects (`111` overlap, `224` staging-only).
- **Disposition:**
  - `1,132` are Swagger `_.isEqual` whole-schema metadata/description/readOnly false positives (**do not port**).
  - `148` overlap with production `ConsistentPatchProperties` / `UnSupportedPatchProperties`.
  - `5` real structural/type findings (`MachineLearningServices`, `ProviderHub`, `Quota`) plus `3` extra TypeSpec catches (`nonObjectBody`/`emptyBody`) are covered by the consolidated `#5481` checks.
  - `29` format/bounds records and nested `Record<object>` field checks remain intentionally bounded (closed as `not planned` in [Azure/typespec-azure#6445](https://github.com/Azure/typespec-azure/issues/6445)).
