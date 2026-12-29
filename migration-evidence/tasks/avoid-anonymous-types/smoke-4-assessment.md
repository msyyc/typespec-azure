# Completed smoke-4 response evidence

> Historical assessment boundary: current selected-Core numerical correspondence is completed in [numeric-correspondence.md](numeric-correspondence.md). Earlier unknown-matching and subset limits below retain their historical scope and are superseded for the current five response pairs. Related owner, audience, policy and acceptance limits are not waived.

## Historical subset context

This completed two-project subset is retained for exact examples. Whole-population validity, capture/recovery gates and current limits are now stated in [complete-assessment.md](complete-assessment.md). Former full-capture-pending language below is historical, not a current blocker.

This supplement uses only completed Advisor and Network packets at source
`216ccf8e69c96faa956791399edc4fe648bd70d9`, core
`c2b1bf62972de761df5aefe4337d611dc5e25c34`, and frozen specs `6eeeaa99`.
It is not a new 490-project result. [Exact cases](smoke-4-cases.json) retain
semantic targets, callback owners, configured/suppressed channels and selected
operation relationships.

| Project | TypeSpec raw selected findings | Independently valid source groups | Exact Swagger equivalent groups |
| ------- | -----------------------------: | --------------------------------: | ------------------------------- |
| Advisor |                              0 |                                 0 | Not assessed                    |
| Network |                              2 |                                 2 | Not assessed                    |

The Network callbacks belong to actual operation types **14943** and **14962**:
`Microsoft.Network.BgpConnections.listLearnedRoutes` and `listAdvertisedRoutes`.
Both use actual concrete response model **14957**,
`Record<Microsoft.Network.PeerRoute[]>`, without a friendly name. Its concrete
template argument and array-valued indexer are retained. One model reused by
two operations does not merge the two operation-targeted warnings.

The retained source for `listLearnedRoutes` includes:

```typespec
@action("learnedRoutes")
listLearnedRoutes is VirtualHubBgpConnectionOps.ActionAsync<
  BgpConnection,
  void,
  void,
  Response =
    | Record<PeerRoute[]>
    | ArmAcceptedLroResponse<LroHeaders = ArmLroLocationHeader<FinalResult = PeerRouteList> &
        Azure.Core.Foundations.RetryAfterHeader>,
  OverrideErrorType = CloudError
>
```

Actual selected operation types **38550** and **38568** retain their mutator
relationship to those source operations. The complete 19-document Network
Swagger inventory locates both POST/200 schema nodes in `virtualWan.json`, not
the repeatedly reported `applicationGateway.json` input. Each retained node is:

```json
{
  "type": "object",
  "additionalProperties": { "items": { "$ref": "#/definitions/PeerRoute" }, "type": "array" }
}
```

Those twenty raw Swagger occurrences remain twenty observations of two
file-independent response paths. Recovering the actual document does not delete
input repetition or independently prove a source/emitter instance bijection.
The separate `AzureFirewallPropertiesFormat.additionalProperties` anonymous
dictionary key is not another response-body match.

## Historical subset conclusion

The source/schema examples above were measured in two completed smoke projects. Their former full-capture-pending limitation is obsolete. The [current complete assessment](complete-assessment.md) and [bounded two-sided signed causes](signed-cause-ledger.md) state the final full-population counts, public recovery gates and explicit remaining policy/instance limits. These examples are not a separate whole-population denominator or migration acceptance.
