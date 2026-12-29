# Retained PATCH layout validity

## Summary

All **154** retained `ConsistentPatchProperties` occurrences reproduce the exact
missing field against their actual body/response schema pair. Each has a distinct
`(member, project, PATCH route, missing property path)` key. There are **154**
independently valid Swagger grouped findings, **0** false-positive groups and
**0** unresolved schema/reference reads in this bounded extraction.

The [complete ledger](layout-recovery.json) retains every occurrence, field,
comparison-schema path and the SHA256 of every read document. It does not infer
current TypeSpec counts, corresponding warnings or migration acceptance.

| Diagnostic group                    | Swagger raw | Swagger valid groups | TypeSpec original-check groups | Cause and remaining limit                                                                                                |
| ----------------------------------- | ----------: | -------------------: | ------------------------------ | ------------------------------------------------------------------------------------------------------------------------ |
| Exact retained missing-field groups |         154 |                  154 | Not assessed                   | Each field is absent from the selected readable schema. Current TypeSpec owner/property/operation events remain unbound. |

The original helper selects a PATCH 200 schema, then PATCH 201, then same-route
GET 200/201. `getProperties` follows `allOf`, with the local property overriding
an inherited property. `diffSchema` reports an absent parent, not every leaf
below that absent parent. Different missing paths remain distinct findings.
No field is paired to a TypeSpec diagnostic by name or position.

The extraction follows actual retained `$ref` targets only. It does not traverse
arbitrary derived models or re-emit Swagger. A shape-affecting `$ref` sibling or
recursive matched-schema ambiguity would remain unresolved; none occurred in
these selected comparison pairs. Metadata-only `$ref` siblings do not create
property names for this layout predicate.

## Gap example: missing parent in the selected response

- **Classification:** count/validity recovery; exact current one-sided status is unassessed.
- **Status:** Swagger validity resolved; TypeSpec correspondence unresolved.
- **Project/API version:** `specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement` / `2025-09-01-preview`.
- **Selected operation:** `QuotaByCounterKeys_Update`.
- **Route:** `/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.ApiManagement/service/{serviceName}/quotas/{quotaCounterKey}`.
- **Retained source:** `models.tsp:9328-9333` and `models.tsp:9254-9269` under the frozen `6eeeaa99` project snapshot.

**TypeSpec source**

```typespec
model QuotaCounterValueUpdateContract {
  /**
   * Quota counter value details.
   */
  properties?: QuotaCounterValueContractProperties;
}
```

The separate `QuotaCounterCollection` source declaration has `value`, `count`
and `nextLink`. These excerpts are retained authoring witnesses, not a new
producer/source-to-emission relation or attribution to a captured TypeSpec event.

**Retained Swagger schemas**

```json
{
  "QuotaCounterValueUpdateContract": {
    "type": "object",
    "properties": {
      "properties": {
        "$ref": "#/definitions/QuotaCounterValueContractProperties",
        "description": "Quota counter value details.",
        "x-ms-client-flatten": true
      }
    }
  },
  "QuotaCounterCollection": {
    "type": "object",
    "properties": {
      "value": {
        "type": "array",
        "description": "Quota counter values.",
        "items": { "$ref": "#/definitions/QuotaCounterContract" },
        "x-ms-identifiers": ["counterKey", "periodKey"]
      },
      "count": {
        "type": "integer",
        "format": "int64",
        "description": "Total record count number across all pages."
      },
      "nextLink": {
        "type": "string",
        "description": "Next page link if any."
      }
    }
  }
}
```

The retained PATCH body parameter references `QuotaCounterValueUpdateContract`.
Its 200 response references `QuotaCounterCollection`. The excerpt omits only
the definition descriptions; every displayed property is from the retained
document, not reconstructed emission.

| Engine          | Observed result                                                                                                                                                                           |
| --------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Swagger linter  | One actual diagnostic: `The property 'properties' in the request body either not apppear in the resource model or has the wrong level.` The selected response has no `properties` member. |
| TypeSpec linter | Current original-check warning/owner pairing is unassessed. The shared rule total does not establish a counterpart.                                                                       |

**Explanation:** The original missing-layout predicate compares the PATCH input
with its selected readable response, and reports the missing parent `properties`.
It does not report each descendant of that parent. A TypeSpec missing-leaf
warning can differ in cardinality without making the Swagger witness invalid.

**Coverage status:** The Swagger member's independently valid total is now
complete. Current TypeSpec validity and same-check correspondence remain
incomplete; no missing TypeSpec behavior is inferred from this witness alone.

## Gap analysis and decision

- **Coverage status:** Preserve 154 independent Swagger layout groups. The
  production group lower bound becomes `623 + 60 + 154 = 837`, with the existing
  conservative upper bound 981. Required/default/visibility/immutable/layout
  predicates remain distinct at a shared route or field.
- **Cause and evidence:** The earlier unknown cell reflected a recoverable
  retained-schema inventory gap. All exact diagnostic messages and schema pairs
  were already present. Missing current TypeSpec owner events are a separate
  evidence limit, not missing Swagger validity.
- **Analysis and proposed action:** Adopt the independently recovered Swagger
  numbers and retain pending TypeSpec member attribution. Collect actual source
  operation/property IDs, effective request visibility and the chosen resource/
  response comparator during the coordinator's compatible analysis-only capture.
  Do not fix production code, infer a same-location match or assign all shared
  rule warnings to this member.

## Provenance and validation

The hash-verified retained archive is `swagger-arm-20261117-6eeeaa99.tar.gz`,
SHA256 `0331b41caeb28ef10ff3a2d023c96eed14561b357e4179b4fb537969469af20c`.
The extraction reads only the retained `ConsistentPatchProperties` diagnostic
shard and the 34 documents needed by its actual comparisons. The selected
population remains the 490-project production baseline; no new Swagger or
TypeSpec execution occurred.

The inspected installed original `consistent-patch-properties`, `getProperties`,
`diffSchema` and `getGetOperationSchema` predicates agree with the pinned
[original source](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/packages/rulesets/src/spectral/functions/consistent-patch-properties.ts).
Installation alone is not asserted to prove the historical producer's complete
package closure.

Four deterministic analysis checks passed: empty schema objects remain truthy,
nested missing leaves retain exact paths, inherited properties remain visible,
and an empty 200 schema takes precedence over a 201 schema. All 154 actual
occurrences reproduce their reported field. These checks validate the extraction,
not current TypeSpec behavior, PR-wide CI or migration acceptance.
