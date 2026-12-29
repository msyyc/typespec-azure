# Current exact recovery and required-gap examples

Each excerpt is verified against pinned specs6eeeaa99 and the retained original Swagger. All examples use the actual concrete declaring source property, not the first same-name subtype. [Full identity witnesses](current-recovery-examples.json) preserve annotation state, selected/source roots and branch edges.

## `specification/resourceconnector/resource-manager/Microsoft.ResourceConnector/ResourceConnector` / `definitions.SSHKey.properties.privateKey`

- **Classification:** count-only matched original check.
- **Status:** detected exact same check.
- **Project/API version:** `specification/resourceconnector/resource-manager/Microsoft.ResourceConnector/ResourceConnector` / `2025-03-01-preview`.
- **Source:** `specification/resourceconnector/resource-manager/Microsoft.ResourceConnector/ResourceConnector/models.tsp:601`; concrete property`472`, model`230`, @secret=`false`.

**TypeSpec source**

```typespec
   */
  #suppress "@azure-tools/typespec-azure-resource-manager/secret-prop" "FIXME: Mark this property as @secret if it should be kept private."
  @visibility(Lifecycle.Read)
  privateKey?: string;

```

**Emitted OpenAPI or Swagger linter behavior**

```json
{
  "type": "string",
  "description": "Private Key.",
  "readOnly": true
}
```

| Engine          | Observed result                                                       |
| --------------- | --------------------------------------------------------------------- |
| Swagger linter  | Original warning at this exact independently valid response property. |
| TypeSpec linter | Captured suppressed same-property warning.                            |

**Explanation:** Resolved original declaring schema`SSHKey` reaches source property`472` and selected property`999` through source operation`151` / selected operation`613`, status`200`. Both properties and receiving models have the same actual AST/file identity. Other advertised branches cannot supply this check.

**Coverage status:** Exact measured original coverage; repeated raw invocations remain separate.

**analysis:** Retain the tested concrete identity and original multiplicity; no production change needed for this match.

## `specification/sql/resource-manager/Microsoft.Sql/SQL` / `definitions.SecurityAlertsPolicyProperties.properties.storageAccountAccessKey`

- **Classification:** count-only matched original check.
- **Status:** detected exact same check.
- **Project/API version:** `specification/sql/resource-manager/Microsoft.Sql/SQL` / `2026-08-01-preview`.
- **Source:** `specification/sql/resource-manager/Microsoft.Sql/SQL/models.tsp:6729`; concrete property`2397`, model`31235`, @secret=`false`.

**TypeSpec source**

```typespec
   * Specifies the identifier key of the Threat Detection audit storage account.
   */
  #suppress "@azure-tools/typespec-azure-resource-manager/secret-prop" "FIXME: Update justification, follow aka.ms/tsp/conversion-fix for details"
  storageAccountAccessKey?: string;

```

**Emitted OpenAPI or Swagger linter behavior**

```json
{
  "type": "string",
  "description": "Specifies the identifier key of the Threat Detection audit storage account."
}
```

| Engine          | Observed result                                                       |
| --------------- | --------------------------------------------------------------------- |
| Swagger linter  | Original warning at this exact independently valid response property. |
| TypeSpec linter | Captured suppressed same-property warning.                            |

**Explanation:** Resolved original declaring schema`SecurityAlertsPolicyProperties` reaches source property`2397` and selected property`19017` through source operation`2425` / selected operation`19044`, status`200`. Both properties and receiving models have the same actual AST/file identity. Other advertised branches cannot supply this check.

**Coverage status:** Exact measured original coverage; repeated raw invocations remain separate.

**analysis:** Retain the tested concrete identity and original multiplicity; no production change needed for this match.

## `specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement` / `definitions.AuthorizationServerContractBaseProperties.properties.resourceOwnerPassword`

- **Classification:** Swagger-linter-only required gap.
- **Status:** deferred required behavior; no retirement approved.
- **Project/API version:** `specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement` / `2025-09-01-preview`.
- **Source:** `specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement/models.tsp:4571`; concrete property`5907`, model`40116`, @secret=`false`.

**TypeSpec source**

```typespec
  /**
   * Can be optionally specified when resource owner password grant type is supported by this authorization server. Default resource owner password.
   */
  resourceOwnerPassword?: string;
}
```

**Emitted OpenAPI or Swagger linter behavior**

```json
{
  "type": "string",
  "description": "Can be optionally specified when resource owner password grant type is supported by this authorization server. Default resource owner password."
}
```

| Engine          | Observed result                                                                               |
| --------------- | --------------------------------------------------------------------------------------------- |
| Swagger linter  | Original warning at this exact independently valid response property.                         |
| TypeSpec linter | No same-property warning: Read-exposed property skipped by exact declaring-model Output gate. |

**Explanation:** Resolved original declaring schema`AuthorizationServerContractBaseProperties` reaches source property`5907` and selected property`23175` through source operation`5998` / selected operation`23262`, status`200`. Both properties and receiving models have the same actual AST/file identity. Other advertised branches cannot supply this check.

**Coverage status:** Confirmed required original gap; related secret fields or sibling annotations do not cover it.

**analysis:** A separately authorized owning-rule change needs this concrete violating case and compliant/Read-visibility controls. Nullable/scalar and declaring-model Output gaps remain required; issue6442 closure does not approve retirement.

## `specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement` / `definitions.CertificateConfiguration.properties.certificatePassword`

- **Classification:** Swagger-linter-only required gap.
- **Status:** deferred required behavior; no retirement approved.
- **Project/API version:** `specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement` / `2025-09-01-preview`.
- **Source:** `specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement/models.tsp:6348`; concrete property`43495`, model`42740`, @secret=`false`.

**TypeSpec source**

```typespec
  /**
   * Certificate Password.
   */
  certificatePassword?: string;

```

**Emitted OpenAPI or Swagger linter behavior**

```json
{
  "type": "string",
  "description": "Certificate Password."
}
```

| Engine          | Observed result                                                                               |
| --------------- | --------------------------------------------------------------------------------------------- |
| Swagger linter  | Original warning at this exact independently valid response property.                         |
| TypeSpec linter | No same-property warning: Read-exposed property skipped by exact declaring-model Output gate. |

**Explanation:** Resolved original declaring schema`CertificateConfiguration` reaches source property`43495` and selected property`43694` through source operation`735` / selected operation`18241`, status`200`. Both properties and receiving models have the same actual AST/file identity. Other advertised branches cannot supply this check.

**Coverage status:** Confirmed required original gap; related secret fields or sibling annotations do not cover it.

**analysis:** A separately authorized owning-rule change needs this concrete violating case and compliant/Read-visibility controls. Nullable/scalar and declaring-model Output gaps remain required; issue6442 closure does not approve retirement.

## `specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement` / `definitions.HostnameConfiguration.properties.certificatePassword`

- **Classification:** Swagger-linter-only required gap.
- **Status:** deferred required behavior; no retirement approved.
- **Project/API version:** `specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement` / `2025-09-01-preview`.
- **Source:** `specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement/models.tsp:6165`; concrete property`43479`, model`42734`, @secret=`false`.

**TypeSpec source**

```typespec
  /**
   * Certificate Password.
   */
  certificatePassword?: string;

```

**Emitted OpenAPI or Swagger linter behavior**

```json
{
  "type": "string",
  "description": "Certificate Password."
}
```

| Engine          | Observed result                                                                               |
| --------------- | --------------------------------------------------------------------------------------------- |
| Swagger linter  | Original warning at this exact independently valid response property.                         |
| TypeSpec linter | No same-property warning: Read-exposed property skipped by exact declaring-model Output gate. |

**Explanation:** Resolved original declaring schema`HostnameConfiguration` reaches source property`43479` and selected property`43669` through source operation`735` / selected operation`18241`, status`200`. Both properties and receiving models have the same actual AST/file identity. Other advertised branches cannot supply this check.

**Coverage status:** Confirmed required original gap; related secret fields or sibling annotations do not cover it.

**analysis:** A separately authorized owning-rule change needs this concrete violating case and compliant/Read-visibility controls. Nullable/scalar and declaring-model Output gaps remain required; issue6442 closure does not approve retirement.

## `specification/awsconnector/CodeBuildProject.Management` / `definitions.Webhook.properties.lastModifiedSecret`

- **Classification:** Swagger-linter-only required gap.
- **Status:** deferred required behavior; no retirement approved.
- **Project/API version:** `specification/awsconnector/CodeBuildProject.Management` / `2024-12-01`.
- **Source:** `specification/awsconnector/CodeBuildProject.Management/main.tsp:755`; concrete property`124`, model`793`, @secret=`false`.

**TypeSpec source**

```typespec
  filterGroups?: FilterGroup[];

  @doc("<p>A timestamp that indicates the last time a repository's secret token was modified. </p>")
  lastModifiedSecret?: utcDateTime;

```

**Emitted OpenAPI or Swagger linter behavior**

```json
{
  "type": "string",
  "format": "date-time",
  "description": "<p>A timestamp that indicates the last time a repository's secret token was modified. </p>"
}
```

| Engine          | Observed result                                                                                  |
| --------------- | ------------------------------------------------------------------------------------------------ |
| Swagger linter  | Original warning at this exact independently valid response property.                            |
| TypeSpec linter | No same-property warning: serialized-string scalar skipped by builtin-string identity predicate. |

**Explanation:** Resolved original declaring schema`Webhook` reaches source property`124` and selected property`524` through source operation`229` / selected operation`625`, status`200`. Both properties and receiving models have the same actual AST/file identity. Other advertised branches cannot supply this check.

**Coverage status:** Confirmed required original gap; related secret fields or sibling annotations do not cover it.

**analysis:** A separately authorized owning-rule change needs this concrete violating case and compliant/Read-visibility controls. Nullable/scalar and declaring-model Output gaps remain required; issue6442 closure does not approve retirement.

## `specification/botservice/resource-manager/Microsoft.BotService/BotService` / `definitions.TelephonyChannel.properties.properties.properties.cognitiveServiceSubscriptionKey`

- **Classification:** Swagger-linter-only required gap.
- **Status:** deferred required behavior; no retirement approved.
- **Project/API version:** `specification/botservice/resource-manager/Microsoft.BotService/BotService` / `2023-09-15-preview`.
- **Source:** `specification/botservice/resource-manager/Microsoft.BotService/BotService/models.tsp:2419`; concrete property`2769`, model`2556`, @secret=`false`.

**TypeSpec source**

```typespec
   * The extensionKey1
   */
  #suppress "@azure-tools/typespec-azure-core/no-nullable" "FIXME: Update justification, follow aka.ms/tsp/conversion-fix for details"
  cognitiveServiceSubscriptionKey?: string | null;

```

**Emitted OpenAPI or Swagger linter behavior**

```json
{
  "type": "string",
  "description": "The extensionKey1",
  "x-nullable": true
}
```

| Engine          | Observed result                                                                             |
| --------------- | ------------------------------------------------------------------------------------------- |
| Swagger linter  | Original warning at this exact independently valid response property.                       |
| TypeSpec linter | No same-property warning: nullable-string unsupported by builtin-string identity predicate. |

**Explanation:** Resolved original declaring schema`TelephonyChannelProperties` reaches source property`2769` and selected property`2913` through source operation`261` / selected operation`1414`, status`200`. Both properties and receiving models have the same actual AST/file identity. Other advertised branches cannot supply this check.

**Coverage status:** Confirmed required original gap; related secret fields or sibling annotations do not cover it.

**analysis:** A separately authorized owning-rule change needs this concrete violating case and compliant/Read-visibility controls. Nullable/scalar and declaring-model Output gaps remain required; issue6442 closure does not approve retirement.

## `specification/botservice/resource-manager/Microsoft.BotService/BotService` / `definitions.TelephonyChannelProperties.properties.cognitiveServiceSubscriptionKey`

- **Classification:** Swagger-linter-only required gap.
- **Status:** deferred required behavior; no retirement approved.
- **Project/API version:** `specification/botservice/resource-manager/Microsoft.BotService/BotService` / `2023-09-15-preview`.
- **Source:** `specification/botservice/resource-manager/Microsoft.BotService/BotService/models.tsp:2419`; concrete property`2769`, model`2556`, @secret=`false`.

**TypeSpec source**

```typespec
   * The extensionKey1
   */
  #suppress "@azure-tools/typespec-azure-core/no-nullable" "FIXME: Update justification, follow aka.ms/tsp/conversion-fix for details"
  cognitiveServiceSubscriptionKey?: string | null;

```

**Emitted OpenAPI or Swagger linter behavior**

```json
{
  "type": "string",
  "description": "The extensionKey1",
  "x-nullable": true
}
```

| Engine          | Observed result                                                                             |
| --------------- | ------------------------------------------------------------------------------------------- |
| Swagger linter  | Original warning at this exact independently valid response property.                       |
| TypeSpec linter | No same-property warning: nullable-string unsupported by builtin-string identity predicate. |

**Explanation:** Resolved original declaring schema`TelephonyChannelProperties` reaches source property`2769` and selected property`2913` through source operation`261` / selected operation`1414`, status`200`. Both properties and receiving models have the same actual AST/file identity. Other advertised branches cannot supply this check.

**Coverage status:** Confirmed required original gap; related secret fields or sibling annotations do not cover it.

**analysis:** A separately authorized owning-rule change needs this concrete violating case and compliant/Read-visibility controls. Nullable/scalar and declaring-model Output gaps remain required; issue6442 closure does not approve retirement.

## `specification/botservice/resource-manager/Microsoft.BotService/BotService` / `definitions.TelephonyChannelResourceApiConfiguration.properties.cognitiveServiceSubscriptionKey`

- **Classification:** Swagger-linter-only required gap.
- **Status:** deferred required behavior; no retirement approved.
- **Project/API version:** `specification/botservice/resource-manager/Microsoft.BotService/BotService` / `2023-09-15-preview`.
- **Source:** `specification/botservice/resource-manager/Microsoft.BotService/BotService/models.tsp:2528`; concrete property`3061`, model`2977`, @secret=`false`.

**TypeSpec source**

```typespec
   * The cognitive service subscription key.
   */
  #suppress "@azure-tools/typespec-azure-core/no-nullable" "FIXME: Update justification, follow aka.ms/tsp/conversion-fix for details"
  cognitiveServiceSubscriptionKey?: string | null;

```

**Emitted OpenAPI or Swagger linter behavior**

```json
{
  "type": "string",
  "description": "The cognitive service subscription key.",
  "x-nullable": true
}
```

| Engine          | Observed result                                                                             |
| --------------- | ------------------------------------------------------------------------------------------- |
| Swagger linter  | Original warning at this exact independently valid response property.                       |
| TypeSpec linter | No same-property warning: nullable-string unsupported by builtin-string identity predicate. |

**Explanation:** Resolved original declaring schema`TelephonyChannelResourceApiConfiguration` reaches source property`3061` and selected property`3115` through source operation`261` / selected operation`1414`, status`200`. Both properties and receiving models have the same actual AST/file identity. Other advertised branches cannot supply this check.

**Coverage status:** Confirmed required original gap; related secret fields or sibling annotations do not cover it.

**analysis:** A separately authorized owning-rule change needs this concrete violating case and compliant/Read-visibility controls. Nullable/scalar and declaring-model Output gaps remain required; issue6442 closure does not approve retirement.

## `specification/botservice/resource-manager/Microsoft.BotService/BotService` / `definitions.TelephonyPhoneNumbers.properties.acsSecret`

- **Classification:** Swagger-linter-only required gap.
- **Status:** deferred required behavior; no retirement approved.
- **Project/API version:** `specification/botservice/resource-manager/Microsoft.BotService/BotService` / `2023-09-15-preview`.
- **Source:** `specification/botservice/resource-manager/Microsoft.BotService/BotService/models.tsp:2470`; concrete property`3044`, model`2976`, @secret=`false`.

**TypeSpec source**

```typespec
   * The secret of ACS.
   */
  #suppress "@azure-tools/typespec-azure-core/no-nullable" "FIXME: Update justification, follow aka.ms/tsp/conversion-fix for details"
  acsSecret?: string | null;

```

**Emitted OpenAPI or Swagger linter behavior**

```json
{
  "type": "string",
  "description": "The secret of ACS.",
  "x-nullable": true
}
```

| Engine          | Observed result                                                                             |
| --------------- | ------------------------------------------------------------------------------------------- |
| Swagger linter  | Original warning at this exact independently valid response property.                       |
| TypeSpec linter | No same-property warning: nullable-string unsupported by builtin-string identity predicate. |

**Explanation:** Resolved original declaring schema`TelephonyPhoneNumbers` reaches source property`3044` and selected property`3098` through source operation`261` / selected operation`1414`, status`200`. Both properties and receiving models have the same actual AST/file identity. Other advertised branches cannot supply this check.

**Coverage status:** Confirmed required original gap; related secret fields or sibling annotations do not cover it.

**analysis:** A separately authorized owning-rule change needs this concrete violating case and compliant/Read-visibility controls. Nullable/scalar and declaring-model Output gaps remain required; issue6442 closure does not approve retirement.

## `specification/botservice/resource-manager/Microsoft.BotService/BotService` / `definitions.TelephonyPhoneNumbers.properties.cognitiveServiceSubscriptionKey`

- **Classification:** Swagger-linter-only required gap.
- **Status:** deferred required behavior; no retirement approved.
- **Project/API version:** `specification/botservice/resource-manager/Microsoft.BotService/BotService` / `2023-09-15-preview`.
- **Source:** `specification/botservice/resource-manager/Microsoft.BotService/BotService/models.tsp:2482`; concrete property`3048`, model`2976`, @secret=`false`.

**TypeSpec source**

```typespec
   * The subscription key of cognitive service.
   */
  #suppress "@azure-tools/typespec-azure-core/no-nullable" "FIXME: Update justification, follow aka.ms/tsp/conversion-fix for details"
  cognitiveServiceSubscriptionKey?: string | null;

```

**Emitted OpenAPI or Swagger linter behavior**

```json
{
  "type": "string",
  "description": "The subscription key of cognitive service.",
  "x-nullable": true
}
```

| Engine          | Observed result                                                                             |
| --------------- | ------------------------------------------------------------------------------------------- |
| Swagger linter  | Original warning at this exact independently valid response property.                       |
| TypeSpec linter | No same-property warning: nullable-string unsupported by builtin-string identity predicate. |

**Explanation:** Resolved original declaring schema`TelephonyPhoneNumbers` reaches source property`3048` and selected property`3102` through source operation`261` / selected operation`1414`, status`200`. Both properties and receiving models have the same actual AST/file identity. Other advertised branches cannot supply this check.

**Coverage status:** Confirmed required original gap; related secret fields or sibling annotations do not cover it.

**analysis:** A separately authorized owning-rule change needs this concrete violating case and compliant/Read-visibility controls. Nullable/scalar and declaring-model Output gaps remain required; issue6442 closure does not approve retirement.

## `specification/cosmos-db/resource-manager/Microsoft.DocumentDB/DocumentDB` / `definitions.ClientEncryptionKeyResource.properties.wrappedDataEncryptionKey`

- **Classification:** Swagger-linter-only required gap.
- **Status:** deferred required behavior; no retirement approved.
- **Project/API version:** `specification/cosmos-db/resource-manager/Microsoft.DocumentDB/DocumentDB` / `2026-07-15`.
- **Source:** `specification/cosmos-db/resource-manager/Microsoft.DocumentDB/DocumentDB/models.tsp:3948`; concrete property`2171`, model`16335`, @secret=`false`.

**TypeSpec source**

```typespec
  /**
   * Wrapped (encrypted) form of the key represented as a byte array.
   */
  wrappedDataEncryptionKey?: bytes;

```

**Emitted OpenAPI or Swagger linter behavior**

```json
{
  "type": "string",
  "format": "byte",
  "description": "Wrapped (encrypted) form of the key represented as a byte array."
}
```

| Engine          | Observed result                                                                               |
| --------------- | --------------------------------------------------------------------------------------------- |
| Swagger linter  | Original warning at this exact independently valid response property.                         |
| TypeSpec linter | No same-property warning: Read-exposed property skipped by exact declaring-model Output gate. |

**Explanation:** Resolved original declaring schema`ClientEncryptionKeyResource` reaches source property`2171` and selected property`11060` through source operation`2208` / selected operation`11096`, status`200`. Both properties and receiving models have the same actual AST/file identity. Other advertised branches cannot supply this check.

**Coverage status:** Confirmed required original gap; related secret fields or sibling annotations do not cover it.

**analysis:** A separately authorized owning-rule change needs this concrete violating case and compliant/Read-visibility controls. Nullable/scalar and declaring-model Output gaps remain required; issue6442 closure does not approve retirement.

## `specification/kubernetesconfiguration/resource-manager/Microsoft.KubernetesConfiguration/fluxConfigurations` / `definitions.BucketDefinition.properties.accessKey`

- **Classification:** Swagger-linter-only required gap.
- **Status:** deferred required behavior; no retirement approved.
- **Project/API version:** `specification/kubernetesconfiguration/resource-manager/Microsoft.KubernetesConfiguration/fluxConfigurations` / `2025-04-01`.
- **Source:** `specification/kubernetesconfiguration/resource-manager/Microsoft.KubernetesConfiguration/fluxConfigurations/models.tsp:467`; concrete property`47`, model`799`, @secret=`false`.

**TypeSpec source**

```typespec
   * Plaintext access key used to securely access the S3 bucket
   */
  #suppress "@azure-tools/typespec-azure-core/no-nullable" "FIXME: Update justification, follow aka.ms/tsp/conversion-fix for details"
  accessKey?: string | null;

```

**Emitted OpenAPI or Swagger linter behavior**

```json
{
  "type": "string",
  "description": "Plaintext access key used to securely access the S3 bucket",
  "x-nullable": true
}
```

| Engine          | Observed result                                                                             |
| --------------- | ------------------------------------------------------------------------------------------- |
| Swagger linter  | Original warning at this exact independently valid response property.                       |
| TypeSpec linter | No same-property warning: nullable-string unsupported by builtin-string identity predicate. |

**Explanation:** Resolved original declaring schema`BucketDefinition` reaches source property`47` and selected property`504` through source operation`262` / selected operation`715`, status`200`. Both properties and receiving models have the same actual AST/file identity. Other advertised branches cannot supply this check.

**Coverage status:** Confirmed required original gap; related secret fields or sibling annotations do not cover it.

**analysis:** A separately authorized owning-rule change needs this concrete violating case and compliant/Read-visibility controls. Nullable/scalar and declaring-model Output gaps remain required; issue6442 closure does not approve retirement.

## `specification/machinelearningservices/resource-manager/Microsoft.MachineLearningServices/MachineLearningServices` / `definitions.SasDatastoreSecrets.properties.sasToken`

- **Classification:** Swagger-linter-only required gap.
- **Status:** deferred required behavior; no retirement approved.
- **Project/API version:** `specification/machinelearningservices/resource-manager/Microsoft.MachineLearningServices/MachineLearningServices` / `2026-09-15-preview`.
- **Source:** `specification/machinelearningservices/resource-manager/Microsoft.MachineLearningServices/MachineLearningServices/models.tsp:15709`; concrete property`21665`, model`20959`, @secret=`false`.

**TypeSpec source**

```typespec
   * Storage container SAS token.
   */
  #suppress "@azure-tools/typespec-azure-core/no-nullable" "Existing API contract allows null values"
  sasToken?: string | null;

```

**Emitted OpenAPI or Swagger linter behavior**

```json
{
  "type": "string",
  "description": "Storage container SAS token.",
  "x-nullable": true
}
```

| Engine          | Observed result                                                                             |
| --------------- | ------------------------------------------------------------------------------------------- |
| Swagger linter  | Original warning at this exact independently valid response property.                       |
| TypeSpec linter | No same-property warning: nullable-string unsupported by builtin-string identity predicate. |

**Explanation:** Resolved original declaring schema`SasDatastoreSecrets` reaches source property`21665` and selected property`21966` through source operation`3286` / selected operation`12098`, status`200`. Both properties and receiving models have the same actual AST/file identity. Other advertised branches cannot supply this check.

**Coverage status:** Confirmed required original gap; related secret fields or sibling annotations do not cover it.

**analysis:** A separately authorized owning-rule change needs this concrete violating case and compliant/Read-visibility controls. Nullable/scalar and declaring-model Output gaps remain required; issue6442 closure does not approve retirement.

## `specification/machinelearningservices/resource-manager/Microsoft.MachineLearningServices/MachineLearningServices` / `definitions.ServicePrincipalDatastoreSecrets.properties.clientSecret`

- **Classification:** Swagger-linter-only required gap.
- **Status:** deferred required behavior; no retirement approved.
- **Project/API version:** `specification/machinelearningservices/resource-manager/Microsoft.MachineLearningServices/MachineLearningServices` / `2026-09-15-preview`.
- **Source:** `specification/machinelearningservices/resource-manager/Microsoft.MachineLearningServices/MachineLearningServices/models.tsp:15768`; concrete property`21668`, model`20960`, @secret=`false`.

**TypeSpec source**

```typespec
   * Service principal secret.
   */
  #suppress "@azure-tools/typespec-azure-core/no-nullable" "Existing API contract allows null values"
  clientSecret?: string | null;

```

**Emitted OpenAPI or Swagger linter behavior**

```json
{
  "type": "string",
  "description": "Service principal secret.",
  "x-nullable": true
}
```

| Engine          | Observed result                                                                             |
| --------------- | ------------------------------------------------------------------------------------------- |
| Swagger linter  | Original warning at this exact independently valid response property.                       |
| TypeSpec linter | No same-property warning: nullable-string unsupported by builtin-string identity predicate. |

**Explanation:** Resolved original declaring schema`ServicePrincipalDatastoreSecrets` reaches source property`21668` and selected property`21969` through source operation`3286` / selected operation`12098`, status`200`. Both properties and receiving models have the same actual AST/file identity. Other advertised branches cannot supply this check.

**Coverage status:** Confirmed required original gap; related secret fields or sibling annotations do not cover it.

**analysis:** A separately authorized owning-rule change needs this concrete violating case and compliant/Read-visibility controls. Nullable/scalar and declaring-model Output gaps remain required; issue6442 closure does not approve retirement.

## `specification/network/resource-manager/Microsoft.Network/Network/Network` / `definitions.AuthenticationProviderProperties.properties.clientSecret`

- **Classification:** Swagger-linter-only required gap.
- **Status:** deferred required behavior; no retirement approved.
- **Project/API version:** `specification/network/resource-manager/Microsoft.Network/Network/Network` / `2026-03-01`.
- **Source:** `specification/network/resource-manager/Microsoft.Network/Network/Network/AuthenticationPolicy.tsp:127`; concrete property`665`, model`44362`, @secret=`false`.

**TypeSpec source**

```typespec

  /** The absolute HTTPS Key Vault secret URL identifying the client secret used for authentication. This property is required for user sign-in policies. It holds only the Key Vault reference; the secret value itself is never accepted or returned by this API and is read from Key Vault at runtime using the resource's user-assigned identity. The secret value stored in Key Vault can contain up to 4096 characters. Example: https://myvault.vault.azure.net/secrets/mysecret */
  @pattern("^[Hh][Tt][Tt][Pp][Ss]://")
  clientSecret?: url;

```

**Emitted OpenAPI or Swagger linter behavior**

```json
{
  "type": "string",
  "format": "uri",
  "description": "The absolute HTTPS Key Vault secret URL identifying the client secret used for authentication. This property is required for user sign-in policies. It holds only the Key Vault reference; the secret value itself is never accepted or returned by this API and is read from Key Vault at runtime using the resource's user-assigned identity. The secret value stored in Key Vault can contain up to 4096 characters. Example: https://myvault.vault.azure.net/secrets/mysecret",
  "pattern": "^[Hh][Tt][Tt][Pp][Ss]://"
}
```

| Engine          | Observed result                                                                                  |
| --------------- | ------------------------------------------------------------------------------------------------ |
| Swagger linter  | Original warning at this exact independently valid response property.                            |
| TypeSpec linter | No same-property warning: serialized-string scalar skipped by builtin-string identity predicate. |

**Explanation:** Resolved original declaring schema`AuthenticationProviderProperties` reaches source property`665` and selected property`25002` through source operation`746` / selected operation`25079`, status`200`. Both properties and receiving models have the same actual AST/file identity. Other advertised branches cannot supply this check.

**Coverage status:** Confirmed required original gap; related secret fields or sibling annotations do not cover it.

**analysis:** A separately authorized owning-rule change needs this concrete violating case and compliant/Read-visibility controls. Nullable/scalar and declaring-model Output gaps remain required; issue6442 closure does not approve retirement.
