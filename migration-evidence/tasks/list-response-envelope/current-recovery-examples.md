# Current exact recovery and required-gap examples

All excerpts below come from the pinned actual specs and retained Swagger. Complete root/property/schema witnesses remain in [JSON](current-recovery-examples.json).

## `specification/app/resource-manager/Microsoft.App/ContainerApps` / `["paths", "/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.App/containerApps/{containerAppName}/detectorProperties/rootApi/", "get", "responses", "200", "schema", "properties"]`

- **Status:**detected exact original check; not an assumed name/location match.
- **Original version/document:**`2026-07-01` / `projects/specification/app/resource-manager/Microsoft.App/ContainerApps/swagger/stable/2026-07-01/openapi.json`.
- **Actual TypeSpec source:**`specification/app/resource-manager/Microsoft.App/ContainerApps/ContainerApp.tsp:16`.

```typespec
 * Container App.
 */
model ContainerApp
  is Azure.ResourceManager.TrackedResource<ContainerAppProperties> {
  ...ResourceNameParameter<
    Resource = ContainerApp,
```

**Actual retained Swagger/predicate witness**

```json
{
  "check": "invalidEnvelope",
  "selectedOperationId": 8616,
  "sourceOperationId": 4051,
  "route": "/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.App/containerApps/{containerAppName}/detectorProperties/rootApi/",
  "method": "get",
  "status": 200,
  "sourceModelId": 507,
  "originalResponseProperties": [
    "extendedLocation",
    "id",
    "identity",
    "kind",
    "location",
    "managedBy",
    "name",
    "properties",
    "systemData",
    "tags",
    "type"
  ],
  "sourceResponseProperties": [
    "properties",
    "extendedLocation",
    "identity",
    "managedBy",
    "kind",
    "tags",
    "location",
    "id",
    "type",
    "systemData"
  ],
  "commonMissingRequiredProperties": ["value", "nextLink"],
  "commonUnexpectedProperties": [
    "extendedLocation",
    "id",
    "identity",
    "kind",
    "location",
    "managedBy",
    "properties",
    "systemData",
    "tags",
    "type"
  ],
  "sourcePayloadProperties": [
    {
      "propertyId": 606,
      "jsonName": "properties",
      "typeId": 9675
    },
    {
      "propertyId": 610,
      "jsonName": "extendedLocation",
      "typeId": 10606
    },
    {
      "propertyId": 611,
      "jsonName": "identity",
      "typeId": 10575
    },
    {
      "propertyId": 612,
      "jsonName": "managedBy",
      "typeId": 4
    },
    {
      "propertyId": 613,
      "jsonName": "kind",
      "typeId": 10607
    },
    {
      "propertyId": 91,
      "jsonName": "tags",
      "typeId": 10303
    },
    {
      "propertyId": 92,
      "jsonName": "location",
      "typeId": 4133
    },
    {
      "propertyId": 93,
      "jsonName": "id",
      "typeId": 9960
    },
    {
      "propertyId": 94,
      "jsonName": "type",
      "typeId": 10579
    },
    {
      "propertyId": 101,
      "jsonName": "systemData",
      "typeId": 10580
    }
  ],
  "retainedEventTargetId": 507
}
```

**Explanation:**The original and captured warning share the exact selected/source operation/property and the same violated predicate. Receiving names, array/indexer tokens and foreign owning programs are preserved.

## `specification/compute/resource-manager/Microsoft.Compute/Compute/Compute` / `["x-ms-paths", "/subscriptions/{subscriptionId}/providers/Microsoft.Compute/locations/{location}/publishers/{publisherName}/artifacttypes/vmimage/offers/{offer}/skus/{skus}/versions?$expand=Properties", "get"]`

- **Status:**detected exact original check; not an assumed name/location match.
- **Original version/document:**`2026-04-01` / `projects/specification/compute/resource-manager/Microsoft.Compute/Compute/Compute/swagger/stable/2026-04-01/ComputeRP.json`.
- **Actual TypeSpec source:**`specification/compute/resource-manager/Microsoft.Compute/Compute/Compute/routes.tsp:471`.

```typespec
  @route("/subscriptions/{subscriptionId}/providers/Microsoft.Compute/locations/{location}/publishers/{publisherName}/artifacttypes/vmimage/offers/{offer}/skus/{skus}/versions?$expand=Properties")
  @get
  listWithProperties(
    ...Azure.ResourceManager.Foundations.DefaultBaseParameters<SubscriptionActionScope>,
    ...LocationResourceParameter,

```

**Actual retained Swagger/predicate witness**

```json
{
  "check": "missingList",
  "selectedOperationId": 10910,
  "sourceOperationId": 4293,
  "route": "/subscriptions/{subscriptionId}/providers/Microsoft.Compute/locations/{location}/publishers/{publisherName}/artifacttypes/vmimage/offers/{offer}/skus/{skus}/versions?$expand=Properties",
  "method": "get",
  "originalPathContainer": "x-ms-paths",
  "fixedQueryPreserved": true
}
```

**Explanation:**The original and captured warning share the exact selected/source operation/property and the same violated predicate. Receiving names, array/indexer tokens and foreign owning programs are preserved.

## `specification/advisor/resource-manager/Microsoft.Advisor/Advisor` / `["paths", "/subscriptions/{subscriptionId}/providers/Microsoft.Advisor/advisorScore", "get"]`

- **Status:**detected exact original check; not an assumed name/location match.
- **Original version/document:**`2026-10-01` / `projects/specification/advisor/resource-manager/Microsoft.Advisor/Advisor/swagger/stable/2026-10-01/openapi.json`.
- **Actual TypeSpec source:**`specification/advisor/resource-manager/Microsoft.Advisor/Advisor/AdvisorScoreEntity.tsp:43`.

```typespec
   */
  #suppress "@azure-tools/typespec-azure-core/response-schema-problem" "FIXME: Update justification, follow aka.ms/tsp/conversion-fix for details"
  list is ArmResourceListByParent<
    AdvisorScoreEntity,
    BaseParameters = Azure.ResourceManager.Foundations.SubscriptionBaseParameters,
    Response = ArmResponse<AdvisorScoreResponse>,
```

**Actual retained Swagger/predicate witness**

```json
{
  "check": "missingList",
  "actualSourceCheck": "pagingMetadata",
  "sourceOwnerProject": "specification/advisor/resource-manager/Microsoft.Advisor/Advisor",
  "apiVersion": "2026-10-01",
  "selectedOperationId": 1435,
  "sourceOperationId": 345,
  "route": "/subscriptions/{subscriptionId}/providers/Microsoft.Advisor/advisorScore",
  "method": "get",
  "status": 200,
  "originalMissingLiteralExtension": true,
  "sourceList": true,
  "sourcePagingMetadata": {
    "pageItems": {
      "propertyId": 347,
      "path": [
        {
          "typeId": 348
        },
        {
          "typeId": 347
        }
      ]
    },
    "nextLink": null
  },
  "sourceResponseModels": [
    {
      "typeId": 356,
      "payloadNodeId": 14,
      "properties": [
        {
          "propertyId": 347,
          "jsonName": "value",
          "typeId": 2033
        }
      ],
      "indexer": false
    }
  ],
  "sourcePredicate": "list && collection && !paging.output.nextLink",
  "emissionPredicate": "resolveXmsPageable returns undefined when paging.output.nextLink is absent",
  "emitterSource": "typespec-autorest/src/openapi.ts:528-544,668-672",
  "ruleSource": "typespec-azure-resource-manager/src/rules/list-response-envelope.ts:73-75"
}
```

**Explanation:**The original and captured warning share the exact selected/source operation/property and the same violated predicate. Receiving names, array/indexer tokens and foreign owning programs are preserved.

## `specification/mysql/resource-manager/Microsoft.DBforMySQL/FlexibleServers` / `["paths", "/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.DBforMySQL/flexibleServers/{serverName}/privateLinkResources", "get"]`

- **Status:**detected exact original check; not an assumed name/location match.
- **Original version/document:**`2025-12-01-preview` / `projects/specification/mysql/resource-manager/Microsoft.DBforMySQL/FlexibleServers/swagger/preview/2025-12-01-preview/openapi.json`.
- **Actual TypeSpec source:**`specification/mysql/resource-manager/Microsoft.DBforMySQL/FlexibleServers/PrivateLinkResource.tsp:42`.

```typespec
   */
  #suppress "deprecated" "Fixme: Update justification, follow aka.ms/tsp/conversion-fix for details"
  listByServer is ArmResourceListByParent<
    PrivateLinkResource,
    Response = ArmResponse<Azure.ResourceManager.CommonTypes.PrivateLinkResourceListResultV5>
  >;
```

**Actual retained Swagger/predicate witness**

```json
{
  "check": "missingList",
  "actualSourceCheck": "pagingMetadata",
  "sourceOwnerProject": "specification/mysql/resource-manager/Microsoft.DBforMySQL/FlexibleServers",
  "apiVersion": "2025-12-01-preview",
  "selectedOperationId": 3420,
  "sourceOperationId": 1234,
  "route": "/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.DBforMySQL/flexibleServers/{serverName}/privateLinkResources",
  "method": "get",
  "status": 200,
  "originalMissingLiteralExtension": true,
  "sourceList": true,
  "sourcePagingMetadata": {
    "pageItems": {
      "propertyId": 1236,
      "path": [
        {
          "typeId": 1237
        },
        {
          "typeId": 1236
        }
      ]
    },
    "nextLink": null
  },
  "sourceResponseModels": [
    {
      "typeId": 1249,
      "payloadNodeId": 50,
      "properties": [
        {
          "propertyId": 1236,
          "jsonName": "value",
          "typeId": 4473
        }
      ],
      "indexer": false
    }
  ],
  "sourcePredicate": "list && collection && !paging.output.nextLink",
  "emissionPredicate": "resolveXmsPageable returns undefined when paging.output.nextLink is absent",
  "emitterSource": "typespec-autorest/src/openapi.ts:528-544,668-672",
  "ruleSource": "typespec-azure-resource-manager/src/rules/list-response-envelope.ts:73-75"
}
```

**Explanation:**The original and captured warning share the exact selected/source operation/property and the same violated predicate. Receiving names, array/indexer tokens and foreign owning programs are preserved.

## `specification/security/resource-manager/Microsoft.Security/Security/SecurityOperatorsAPI` / `["paths", "/subscriptions/{subscriptionId}/providers/Microsoft.Security/pricings/{pricingName}/securityOperators", "get"]`

- **Status:**detected exact original check; not an assumed name/location match.
- **Original version/document:**`2023-01-01-preview` / `projects/specification/security/resource-manager/Microsoft.Security/Security/SecurityOperatorsAPI/swagger/preview/2023-01-01-preview/securityOperators.json`.
- **Actual TypeSpec source:**`specification/security/resource-manager/Microsoft.Security/Security/SecurityOperatorsAPI/SecurityOperator.tsp:92`.

```typespec
   * Lists Microsoft Defender for Cloud securityOperators in the subscription.
   */
  list is SecurityOperatorOps.List<
    SecurityOperator,
    Response = ArmResponse<SecurityOperatorList>,
    OverrideErrorType = CloudError
```

**Actual retained Swagger/predicate witness**

```json
{
  "check": "missingList",
  "actualSourceCheck": "pagingMetadata",
  "sourceOwnerProject": "specification/security/resource-manager/Microsoft.Security/Security/SecurityOperatorsAPI",
  "apiVersion": "2023-01-01-preview",
  "selectedOperationId": 274,
  "sourceOperationId": 72,
  "route": "/subscriptions/{subscriptionId}/providers/Microsoft.Security/pricings/{pricingName}/securityOperators",
  "method": "get",
  "status": 200,
  "originalMissingLiteralExtension": true,
  "sourceList": true,
  "sourcePagingMetadata": {
    "pageItems": {
      "propertyId": 74,
      "path": [
        {
          "typeId": 75
        },
        {
          "typeId": 74
        }
      ]
    },
    "nextLink": null
  },
  "sourceResponseModels": [
    {
      "typeId": 85,
      "payloadNodeId": 3,
      "properties": [
        {
          "propertyId": 74,
          "jsonName": "value",
          "typeId": 319
        }
      ],
      "indexer": false
    }
  ],
  "sourcePredicate": "list && collection && !paging.output.nextLink",
  "emissionPredicate": "resolveXmsPageable returns undefined when paging.output.nextLink is absent",
  "emitterSource": "typespec-autorest/src/openapi.ts:528-544,668-672",
  "ruleSource": "typespec-azure-resource-manager/src/rules/list-response-envelope.ts:73-75"
}
```

**Explanation:**The original and captured warning share the exact selected/source operation/property and the same violated predicate. Receiving names, array/indexer tokens and foreign owning programs are preserved.

## `specification/security/resource-manager/Microsoft.Security/Security/BatchPricingsAPI` / `["paths", "/{scopeId}/providers/Microsoft.Security/pricings", "get", "responses", "200", "schema", "properties"]`

- **Status:**detected exact original check; not an assumed name/location match.
- **Original version/document:**`2026-07-01` / `projects/specification/security/resource-manager/Microsoft.Security/Security/BatchPricingsAPI/swagger/stable/2026-07-01/batchPricings.json`.
- **Actual TypeSpec source:**`specification/security/resource-manager/Microsoft.Security/Security/PricingsAPI/models.tsp:247`.

```typespec
 * List of pricing configurations response.
 */
model PricingList {
  /**
   * List of pricing configurations
   */
```

**Actual retained Swagger/predicate witness**

```json
{
  "check": "invalidEnvelope",
  "sourceOwnerProject": "specification/security/resource-manager/Microsoft.Security/Security/PricingsAPI",
  "originalInputProject": "specification/security/resource-manager/Microsoft.Security/Security/BatchPricingsAPI",
  "ownershipNormalization": "explicit sibling @useRef file, measured declaring service",
  "foreignSwaggerFile": "projects/specification/security/resource-manager/Microsoft.Security/Security/BatchPricingsAPI/swagger/stable/2026-07-01/pricings.json",
  "ownerSwaggerFile": "projects/specification/security/resource-manager/Microsoft.Security/Security/PricingsAPI/swagger/stable/2026-07-01/pricings.json",
  "route": "/{scopeId}/providers/Microsoft.Security/pricings",
  "method": "get",
  "status": 200,
  "apiVersion": "2026-07-01",
  "sourceOperationId": 77,
  "selectedOperationId": 285,
  "sourceResponseModels": [
    {
      "typeId": 90,
      "payloadNodeId": 3,
      "properties": [
        {
          "propertyId": 79,
          "jsonName": "value",
          "typeId": 338
        }
      ],
      "indexer": false
    }
  ],
  "originalResponse": {
    "description": "Azure operation completed successfully.",
    "schema": {
      "$ref": "#/definitions/PricingList"
    }
  },
  "originalResponseModel": {
    "type": "object",
    "description": "List of pricing configurations response.",
    "properties": {
      "value": {
        "type": "array",
        "description": "List of pricing configurations",
        "items": {
          "$ref": "#/definitions/Pricing"
        }
      }
    },
    "required": ["value"]
  },
  "sourceList": false,
  "commonMissingRequiredProperties": ["nextLink"],
  "explicitForeignReference": "./pricings.json#/definitions/PricingProperties",
  "owningSource": "specification/security/resource-manager/Microsoft.Security/Security/PricingsAPI/Pricing.tsp:72-88",
  "foreignReferenceSource": "specification/security/resource-manager/Microsoft.Security/Security/BatchPricingsAPI/models.tsp:14-19",
  "scopeLimit": "Only the measured owning service's same-version GET/200 envelope and missing-pageability checks; no foreign-program diagnostic is invented.",
  "documentDifferences": "API-version parameter and ProxyResource/CloudError references have different physical relative depths. Response-200 PricingList and PricingProperties are byte-value-identical; full-document equality is not claimed."
}
```

**Explanation:**The original and captured warning share the exact selected/source operation/property and the same violated predicate. Receiving names, array/indexer tokens and foreign owning programs are preserved.
