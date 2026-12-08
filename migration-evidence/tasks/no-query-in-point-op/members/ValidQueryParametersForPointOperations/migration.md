# ValidQueryParametersForPointOperations member report

- **Group report:** [migration.md](../../migration.md)
- **Swagger linter:** [`ValidQueryParametersForPointOperations`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/valid-query-parameters-for-point-operations.md) (`stagingOnly: true`)
- **TypeSpec linter:** `@azure-tools/typespec-azure-resource-manager/no-query-in-point-op` (`put`/`patch`/`delete` diagnostics)
- **Swagger findings (`swagger-arm-20261117-6eeeaa99`):** **Not evaluated** in production ARM baseline (`stagingOnly: true`; `0` in production is unassessed, not compliant).
- **TypeSpec non-GET findings:** `459` diagnostics (`delete`: `372`, `put`: `68`, `patch`: `19`) across the 490 ARM projects; unit-tested in `no-query-in-point-op.test.ts`.
