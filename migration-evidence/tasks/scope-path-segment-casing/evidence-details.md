# Evidence Details: `scope-path-segment-casing`

## 1. Per-path vs. per-operation multiplicity

Swagger evaluates `SubscriptionsAndResourceGroupCasing` on `$.paths` keys (1 diagnostic per unique path), while `scope-path-segment-casing` evaluates each TypeSpec `operation` (1 diagnostic per HTTP verb on a violating path). All 7 affected projects match exactly at the project level (`0` Swagger-only, `0` TypeSpec-only).

## 2. Full per-project comparison

| Project | Swagger raw | Swagger file-indep | TypeSpec raw | Diff (S - N) |
| --- | ---: | ---: | ---: | ---: |
| `specification/resources/resource-manager/Microsoft.Resources/resources` | 7 | 7 | 15 | -8 |
| `specification/resources/resource-manager/Microsoft.Resources/deploymentScripts` | 4 | 4 | 7 | -3 |
| `specification/resources/resource-manager/Microsoft.Resources/deployments` | 8 | 8 | 11 | -3 |
| `specification/serialconsole/resource-manager/Microsoft.SerialConsole/SerialConsole` | 3 | 3 | 4 | -1 |
| `specification/maintenance/resource-manager/Microsoft.Maintenance/Maintenance` | 7 | 7 | 7 | +0 |
| `specification/monitor/resource-manager/Microsoft.Insights/Insights/AlertRulesIncidentsApi` | 2 | 2 | 2 | +0 |
| `specification/policyinsights/resource-manager/Microsoft.PolicyInsights/PolicyInsights/PolicyInsightsApi` | 3 | 3 | 3 | +0 |
