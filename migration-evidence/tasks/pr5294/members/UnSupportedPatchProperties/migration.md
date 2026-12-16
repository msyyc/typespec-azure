# Member Report: UnSupportedPatchProperties

Part of umbrella report [Consolidated ARM PATCH body migration](../../migration.md).

- **Profile:** Production (`490 / 490`, baseline `swagger-arm-20261117-6eeeaa99`).
- **Coverage:** `106` Swagger observations across `44` projects; **39 / 44 (88.6%)** covered (`5` Swagger-only: `DynatraceObservability`, `Elastic`, `Help`, `SecurityConnectorsDevOpsAPI`, `ServiceGroups` — all `5` are `Read`/`Create`-only `properties.provisioningState` or `location` excluded from effective PATCH input by TypeSpec's payload-visibility policy).
