# Evidence Details: `lro-missing-polling-metadata`

## 1. Cross-validator overlap

- `specification/advisor/resource-manager/Microsoft.Advisor/Advisor`: `POST /subscriptions/{subscriptionId}/providers/Microsoft.Advisor/generateRecommendations` triggers both `LroExtension` and `XMSLongRunningOperationProperty` (`2` Swagger diagnostics -> `1` TypeSpec diagnostic).

## 2. `LroExtension` findings outside `lro-missing-polling-metadata`

27 raw Swagger occurrences across 14 projects (PUT `7`, DELETE `6`, POST `14`) are outside `lro-missing-polling-metadata`'s contract (registered resource operations owned by ARM response-code rules or legacy handwritten routes).

## 3. Native-only finding in `HorizonDb`

- `specification/horizondb/resource-manager/Microsoft.HorizonDb/HorizonDb`: `1` TypeSpec diagnostic (`0` Swagger). Cluster PUT uses legacy extension metadata rather than native `getLroMetadata` polling semantics.

## 4. Full per-project comparison

| Project | Swagger raw | Swagger file-indep | TypeSpec raw | Diff (S - N) |
| --- | ---: | ---: | ---: | ---: |
| `specification/recoveryservicesbackup/resource-manager/Microsoft.RecoveryServices/RecoveryServicesBackup` | 10 | 10 | 0 | +10 |
| `specification/web/resource-manager/Microsoft.Web/AppService` | 12 | 12 | 9 | +3 |
| `specification/cognitiveservices/resource-manager/Microsoft.CognitiveServices/CognitiveServices` | 2 | 2 | 0 | +2 |
| `specification/security/resource-manager/Microsoft.Security/Security/SecuritySolutionsAPI` | 2 | 2 | 0 | +2 |
| `specification/advisor/resource-manager/Microsoft.Advisor/Advisor` | 2 | 2 | 1 | +1 |
| `specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement` | 1 | 1 | 0 | +1 |
| `specification/applicationinsights/resource-manager/Microsoft.Insights/ApplicationInsights/Components` | 1 | 1 | 0 | +1 |
| `specification/attestation/resource-manager/Microsoft.Attestation/Attestation` | 1 | 1 | 0 | +1 |
| `specification/domainregistration/resource-manager/Microsoft.DomainRegistration/DomainRegistration` | 2 | 2 | 1 | +1 |
| `specification/eventhub/resource-manager/Microsoft.EventHub/Eventhub` | 3 | 3 | 2 | +1 |
| `specification/horizondb/resource-manager/Microsoft.HorizonDb/HorizonDb` | 0 | 0 | 1 | -1 |
| `specification/newrelic/resource-manager/NewRelic.Observability/NewRelicObservability` | 1 | 1 | 0 | +1 |
| `specification/operationalinsights/resource-manager/Microsoft.OperationalInsights/OperationalInsights` | 1 | 1 | 0 | +1 |
| `specification/relay/resource-manager/Microsoft.Relay/Relay` | 1 | 1 | 0 | +1 |
| `specification/servicebus/resource-manager/Microsoft.ServiceBus/ServiceBus` | 2 | 2 | 1 | +1 |
| `specification/sql/resource-manager/Microsoft.Sql/SQL` | 1 | 1 | 0 | +1 |
| `specification/help/resource-manager/Microsoft.Help/Help` | 3 | 3 | 3 | +0 |
| `specification/keyvault/resource-manager/Microsoft.KeyVault/KeyVault` | 2 | 2 | 2 | +0 |
