# Verified recovery examples

## Library-descendant project fallback

**Project/event:** `specification/devcenter/resource-manager/Microsoft.DevCenter/DevCenter` / `@azure-tools/typespec-azure-resource-manager/no-unsafe-patch-body-properties:0`. Seven source judgments use actual semantic library descendants and retained project fallback targets, not equality of names or source positions.

**Pinned source:** https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/devcenter/resource-manager/Microsoft.DevCenter/DevCenter/models.tsp#L1681.

```typespec
@doc("The SKU for Dev Boxes created using this definition.")
  sku?: Azure.ResourceManager.CommonTypes.Sku
```

**Pinned source:** https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/lib/common-types/types.tsp#L99.

```typespec
  name: string
```

**Saved semantic metadata**

```json
{
  "eventTargetTypeId": 1508,
  "actualDescendantPropertyId": 1503,
  "operationTypeId": 1536,
  "formattedPropertyPath": "properties.sku.name",
  "effectiveOptional": false,
  "nodeVisibility": 4,
  "basis": "actual library descendant and retained project ancestor fallback"
}
```

**Explanation and decision:** `sku` is optional at the authored project target, but its actual library `name` descendant is effectively required in the same PATCH payload. The rule reports the project ancestor as its fallback target. Both IDs are retained. Dotted names remain actual property spellings, not guessed path splits. These seven recoveries contain no array-token path; the supplementary formatted-path matcher is not authorized for `items[].key` reuse. Exact retained Swagger instance matching remains separate.

## Receiving-model HTTP metadata exclusion

**Project/event:** `specification/automation/resource-manager/Microsoft.Automation/Automation` / `@azure-tools/typespec-azure-resource-manager/no-unsafe-patch-body-properties:2`. Twelve recovered source judgments use the actual receiving model's policy.

**Pinned source:** https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/automation/resource-manager/Microsoft.Automation/Automation/models.tsp#L2334.

```typespec
  name?: string
```

**Pinned source:** https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/lib/models.tsp#L45.

```typespec
@doc("The name of the {name}", Resource)
  @pattern(NamePattern)
  @defaultResourceKeySegmentName(Resource, KeyName, SegmentName)
  @path
  name: Type
```

**Pinned receiving-model policy:** [TrackedResource source](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/lib/models.tsp#L66-L73) and [exact property/receiving-model/namespace search](https://github.com/microsoft/typespec/blob/c2b1bf62972de761df5aefe4337d611dc5e25c34/packages/http/src/private.decorators.ts#L382-L396).

**Saved semantic metadata**

```json
{
  "eventId": "@azure-tools/typespec-azure-resource-manager/no-unsafe-patch-body-properties:2",
  "actualOwners": [168, 134],
  "counterpartPropertyId": 168,
  "receivingModelDecorator": "@includeInapplicableMetadataInPayload",
  "receivingModelDecoratorNamespace": "TypeSpec.Http.Private",
  "receivingModelDecoratorValue": false,
  "comparison": {
    "kind": "body",
    "typeId": 134,
    "isExplicit": false,
    "basis": "actual associated resource"
  }
}
```

**Explanation and decision:** semantic resource `name` exists, but is `@path` metadata. The concrete receiving model resolves includeInapplicableMetadataInPayload tofalse and the resource comparison body is non-explicit. The pinned payload predicate excludes that counterpart. The actual authored PATCH `name` remains a JSON field, so missing-layout is independently valid. A semantic field's presence is not JSON-payload presence. This resolves twelve source predicates; it does not prove an original emitted-schema pair or approve a source/wire policy difference.

[Exact graph/source records for all new mechanisms](review-examples.json). [Complete two-sided count causes](signed-cause-ledger.md).
