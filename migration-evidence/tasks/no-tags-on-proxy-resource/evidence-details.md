# Evidence Details: `no-tags-on-proxy-resource`

## Execution profile

- `TagsAreNotAllowedForProxyResources` is registered in `@microsoft.azure/openapi-validator-rulesets` (`azARM`) with `stagingOnly: true` and is not executed in production baseline `swagger-arm-20261117-6eeeaa99`.
- TypeSpec linter `@azure-tools/typespec-azure-resource-manager/no-tags-on-proxy-resource` ran across all 490 ARM projects with pre-suppression capture: `61` configured + `0` suppressed = `61` diagnostics across `12` projects.

## Firing projects

| Project | Swagger raw | Swagger file-indep | TypeSpec configured | TypeSpec suppressed | TypeSpec total | Diff (S - T) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `specification/billing/resource-manager/Microsoft.Billing/Billing` | 0 | 0 | 28 | 0 | 28 | -28 |
| `specification/cognitiveservices/resource-manager/Microsoft.CognitiveServices/CognitiveServices` | 0 | 0 | 13 | 0 | 13 | -13 |
| `specification/batch/resource-manager/Microsoft.Batch/Batch` | 0 | 0 | 7 | 0 | 7 | -7 |
| `specification/consumption/resource-manager/Microsoft.Consumption/Consumption` | 0 | 0 | 2 | 0 | 2 | -2 |
| `specification/dataprotection/resource-manager/Microsoft.DataProtection/DataProtection` | 0 | 0 | 2 | 0 | 2 | -2 |
| `specification/operationalinsights/resource-manager/Microsoft.OperationalInsights/OperationalInsights` | 0 | 0 | 2 | 0 | 2 | -2 |
| `specification/security/resource-manager/Microsoft.Security/Security/IoTSecurityAPI` | 0 | 0 | 2 | 0 | 2 | -2 |
| `specification/devcenter/resource-manager/Microsoft.DevCenter/DevCenter` | 0 | 0 | 1 | 0 | 1 | -1 |
| `specification/hdinsight/resource-manager/Microsoft.HDInsight/HDInsight` | 0 | 0 | 1 | 0 | 1 | -1 |
| `specification/keyvault/resource-manager/Microsoft.KeyVault/KeyVault` | 0 | 0 | 1 | 0 | 1 | -1 |
| `specification/management/resource-manager/Microsoft.Management/ServiceGroups` | 0 | 0 | 1 | 0 | 1 | -1 |
| `specification/resources/resource-manager/Microsoft.Resources/resources` | 0 | 0 | 1 | 0 | 1 | -1 |
