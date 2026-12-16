# DefinitionsPropertiesNamesCamelCase — Property-Scope Evidence Details

All counts below isolate `ModelProperty` diagnostics (`The names of Property types must use camelCase`, **3,192** pre-suppression across **169** projects) from the **1,808** non-property `casing-style` diagnostics (`Model`, `Operation`, `Interface`, `Enum`, `Namespace`) emitted in `runs/batch-20261215/coverage.json` (`5,000` unfiltered total).

## Property-Scope Swagger-Higher Projects (All 3, Sum = `+75`)

| Project | Swagger Raw | Swagger File-Indep | TypeSpec (`Property`) | Net (`SW - TS`) | Root Cause & Witnesses |
| --- | ---: | ---: | ---: | ---: | --- |
| `Microsoft.DocumentDB/DocumentDB` | 73 | 73 | 30 | +43 | `62` leading-underscore properties (`_etag`, `_rid`, `_ts`, `_count` across Cosmos DB resource models) allowed by `isCamelCaseNoAcronyms` (`^[^a-zA-Z0-9]?`) but flagged by Swagger `camelCaseReg`; offset by `19` TS-only acronym findings. |
| `Microsoft.CognitiveServices/CognitiveServices` | 26 | 26 | 0 | +26 | All `26` use camelCase TypeSpec identifiers with `@encodedName("application/json", "snake_case")` (`models.tsp:846-851`, e.g., `policy_target`, `harm_config_id`). Intentional TypeSpec-first policy (`casing-style.test.ts:288`). |
| `Microsoft.Insights/ApplicationInsights/Components` | 30 | 30 | 24 | +6 | All `6` unmatched properties (`models.tsp:317-357`: `azureMonitorWorkspaceResourceId`, `azureMonitorWorkspaceIngestionMode`, `dataCollectionRuleResourceId`, `otlpMetricsEndpoint`, `otlpLogsEndpoint`, `otlpTracesEndpoint`) use camelCase identifiers with `@encodedName("application/json", "PascalCase")`. |

## Top Property-Scope TypeSpec-Higher Projects (153 Projects Total, Sum = `-2,653`)

| Project | Swagger Raw | TypeSpec (`Property`) | Net (`SW - TS`) | Primary Cause & Witnesses |
| --- | ---: | ---: | ---: | --- |
| `Microsoft.ApiManagement/ApiManagement` | 1 | 437 | -436 | Stricter acronym check (`models.tsp:6017,6024,6079`: `publicIPAddresses`, `privateIPAddresses`, `outboundPublicIPAddresses`). |
| `Microsoft.PolicyInsights/PolicyInsights/PolicyInsightsApi` | 0 | 315 | -315 | `@`-prefixed properties (`models.tsp:23,442,449,456`: `` `@odata.count` ``, `` `@odata.context` ``, `` `@odata.nextLink` ``) skipped by Swagger's `/^[^@].+$/` selector. |
| `Microsoft.Network/Network/Network` | 50 | 176 | -126 | Acronym strictness + unemitted/other-version source scope (Swagger file-independent count is `4`). |
| `Microsoft.RecoveryServices/SiteRecovery` | 0 | 114 | -114 | Stricter acronym check on TypeSpec identifiers. |
| `Microsoft.ContainerService/aks` | 23 | 133 | -110 | Stricter acronym check on TypeSpec identifiers. |
| `Microsoft.Compute/Compute/Compute` | 5 | 114 | -109 | Stricter acronym check + source-only declarations. |
| `Microsoft.DataFactory/DataFactory` | 2 | 92 | -90 | Stricter acronym check on TypeSpec identifiers. |
| `Microsoft.MachineLearningServices/MachineLearningServices` | 1 | 67 | -66 | Stricter acronym check on TypeSpec identifiers. |
| `Microsoft.RecoveryServices/RecoveryServicesBackup` | 0 | 62 | -62 | Stricter acronym check on TypeSpec identifiers. |
| `Microsoft.AzureStackHCI/StackHCIVM` | 1 | 59 | -58 | Stricter acronym check on TypeSpec identifiers. |
