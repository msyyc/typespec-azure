# Member Report: GetResponseCodes

Part of umbrella report [NoErrorCodeResponses + GetResponseCodes migration](../../migration.md).

- **Profile:** Production (`490 / 490`, baseline `swagger-arm-20261117-6eeeaa99`).
- **Coverage:** **96** Swagger observations; **96 / 96 (100.0%)** covered by `use-standard-response-codes` (`servicePolicies.get`), enforcing `200` presence and restricting GET response codes to `{200, 202, default}`.
