# NoErrorCodeResponses member report

- **Group report:** [migration.md](../../migration.md)
- **Swagger linter:** [`NoErrorCodeResponses`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/no-error-code-responses.md)
- **TypeSpec linter:** `@azure-tools/typespec-azure-resource-manager/use-standard-response-codes` (`defines disallowed response status` + consolidated GET/PATCH checks)
- **Swagger findings (`swagger-arm-20261117-6eeeaa99`):** `155` raw (`153` file-independent) across `22` projects.
- **TypeSpec findings:** `122` disallowed-status diagnostics; all `22 / 22` Swagger projects are covered (`+2` multi-file duplicates, `+36` consolidated under GET/PATCH checks, `-5` additional native detections).
