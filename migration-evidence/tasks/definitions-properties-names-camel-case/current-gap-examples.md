# Current required-gap source/schema witnesses

## underscore: CassandraKeyspaceGetPropertiesResource._rid

Project: `specification/cosmos-db/resource-manager/Microsoft.DocumentDB/DocumentDB`. Source: `specification/cosmos-db/resource-manager/Microsoft.DocumentDB/DocumentDB/models.tsp`.

```typespec
   * A system generated property. A unique identifier.
   */
  @visibility(Lifecycle.Read)
  _rid?: string;

  /**
```

```json
{
  "type": "string",
  "description": "A system generated property. A unique identifier.",
  "readOnly": true
}
```

**Coverage status:** Confirmed required original wire-name gap; not approved retirement.
**Cause and proposed action:** The captured owner checks the authored identifier and allows its leading-underscore/encoded-name form. Preserve the original requirement; propose the smallest owning-wire check or seek an explicit narrower policy decision, with violating/compliant controls.

## encoded-wire: RaiAcsToolDefinition.security_labels

Project: `specification/cognitiveservices/resource-manager/Microsoft.CognitiveServices/CognitiveServices`. Source: `specification/cognitiveservices/resource-manager/Microsoft.CognitiveServices/CognitiveServices/models.tsp`.

```typespec

  /** Labels describing the sink or capability. */
  @encodedName("application/json", "security_labels")
  securityLabels?: string[];

  /** Maximum sensitivity or host-defined clearance metadata. */
```

```json
{
  "type": "array",
  "description": "Labels describing the sink or capability.",
  "items": {
    "type": "string"
  },
  "x-ms-client-name": "securityLabels"
}
```

**Coverage status:** Confirmed required original wire-name gap; not approved retirement.
**Cause and proposed action:** The captured owner checks the authored identifier and allows its leading-underscore/encoded-name form. Preserve the original requirement; propose the smallest owning-wire check or seek an explicit narrower policy decision, with violating/compliant controls.

## encoded-wire: ApplicationInsightsComponentProperties.AzureMonitorWorkspaceResourceId

Project: `specification/applicationinsights/resource-manager/Microsoft.Insights/ApplicationInsights/Components`. Source: `specification/applicationinsights/resource-manager/Microsoft.Insights/ApplicationInsights/Components/models.tsp`.

```typespec
   * Resource Id of the Azure Monitor workspace which the OpenTelemetry data will be ingested to.
   */
  @added(Versions.v2025_01_23_preview)
  @encodedName("application/json", "AzureMonitorWorkspaceResourceId")
  azureMonitorWorkspaceResourceId?: Azure.Core.armResourceIdentifier;

```

```json
{
  "type": "string",
  "format": "arm-id",
  "description": "Resource Id of the Azure Monitor workspace which the OpenTelemetry data will be ingested to.",
  "x-ms-client-name": "azureMonitorWorkspaceResourceId"
}
```

**Coverage status:** Confirmed required original wire-name gap; not approved retirement.
**Cause and proposed action:** The captured owner checks the authored identifier and allows its leading-underscore/encoded-name form. Preserve the original requirement; propose the smallest owning-wire check or seek an explicit narrower policy decision, with violating/compliant controls.

## encoded-wire: DiskProperties.LastOwnershipUpdateTime

Project: `specification/compute/resource-manager/Microsoft.Compute/Compute/ComputeDisk`. Source: `specification/compute/resource-manager/Microsoft.Compute/Compute/ComputeDisk/models.tsp`.

```typespec
   * The UTC time when the ownership state of the disk was last changed i.e., the time the disk was last attached or detached from a VM or the time when the VM to which the disk was attached was deallocated or started.
   */
  @visibility(Lifecycle.Read)
  @encodedName("application/json", "LastOwnershipUpdateTime")
  lastOwnershipUpdateTime?: utcDateTime;

```

```json
{
  "type": "string",
  "format": "date-time",
  "description": "The UTC time when the ownership state of the disk was last changed i.e., the time the disk was last attached or detached from a VM or the time when the VM to which the disk was attached was deallocated or started.",
  "readOnly": true,
  "x-ms-client-name": "lastOwnershipUpdateTime"
}
```

**Coverage status:** Confirmed required original wire-name gap; not approved retirement.
**Cause and proposed action:** The captured owner checks the authored identifier and allows its leading-underscore/encoded-name form. Preserve the original requirement; propose the smallest owning-wire check or seek an explicit narrower policy decision, with violating/compliant controls.

The [complete473/95 case ledger](numeric-coverage.json) and [actual emission condition](normalization-emission-proof.json) retain all original and source identities.
