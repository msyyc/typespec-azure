# LroExtension member report

- **Group report:** [migration.md](../../migration.md)
- **Swagger linter:** [`LroExtension`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/lro-extension.md)
- **TypeSpec linter:** `@azure-tools/typespec-azure-resource-manager/lro-missing-polling-metadata`
- **Swagger findings (`swagger-arm-20261117-6eeeaa99`):** `41` raw diagnostics across `15` projects (`POST`: 15, `PATCH`: 13, `PUT`: 7, `DELETE`: 6).
- **Assessment:** Partial coverage by design. All `14` in-contract findings (`13` PATCH + `1` provider POST in `Advisor`) are covered; the remaining `27` occurrences are registered resource PUT/DELETE/POST operations owned by `arm-put/delete/post-operation-response-codes` or legacy handwritten operations.
