# Member Report: NoErrorCodeResponses

Part of umbrella report [NoErrorCodeResponses + GetResponseCodes migration](../../migration.md).

- **Profile:** Production (`490 / 490`, baseline `swagger-arm-20261117-6eeeaa99`).
- **Coverage:** **155** Swagger observations (`155` file-independent); **100.0% project overlap** under the full `use-standard-response-codes` rule (`31 / 31` combined, `0` Swagger-only).
- **Important accounting note:** `BillingBenefits` (`PATCH .../savingsPlans/{savingsPlanId}` returning `404`) and `11` `AppService` PATCH findings are caught by `use-standard-response-codes`'s PATCH policy (`syncPatch`/`lroPatch`); excluding PATCH-policy messages makes `BillingBenefits` appear Swagger-only even though the rule catches it. Multi-code operations (`AppService`, `DataFactory`, `Solutions`, `Advisor`, `ContainerApps`) emit `1` operation-level policy diagnostic instead of `N` per-code diagnostics.
