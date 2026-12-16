# Member Report: PatchBodyParametersSchema

Part of umbrella report [Consolidated ARM PATCH body migration](../../migration.md).

- **Profile:** Production (`490 / 490`, baseline `swagger-arm-20261117-6eeeaa99`).
- **Coverage:** `721` Swagger observations across `97` projects; **94 / 97 (96.9%)** projects covered by `no-unsafe-patch-body-properties` (`3` Swagger-only: `AzureResilienceManagement`, `ConfidentialLedger`, `SAPDiscoverySites`, driven by `Read`/`Create`-only effective-input exclusion and optionality edge cases).
- **TypeSpec strictness:** Also flags falsy (`= false`, `= 0`, `= ""`) and array defaults missed by Swagger's truthiness check, including inherited `ResourceUpdateAsync` interfaces.
