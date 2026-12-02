# Native marker correction: exact diagnostic and gap changes

## Assessed scope and result

Production source [`cf422a0013`](https://github.com/Azure/typespec-azure/commit/cf422a0013427e5c0b22832f83d034f00b705278),
core `3afe635c98`, frozen specs `2cd3c5dd6d`.
The final source head [`75f39b404f`](https://github.com/Azure/typespec-azure/commit/75f39b404f5ceb5e2da962a6d7778435087cc255)
adds only the minimized regression test; its production source and injected archives are unchanged.

All **487/487 projects succeeded**. Exact project/code/message/path/line/column comparison retains
all 267 previous findings and adds one configured/default finding, giving **268**. There are no
ambient diagnostic changes. These are fresh results, not projections from the old marker-gap total.
[Exact multiplicity-preserving delta](receipts/markers-20261202-comparison.json).

The four original Swagger members remain frozen at **433 raw observations**. Fresh callbacks
establish **201 corresponding TypeSpec diagnostics**: 184 configured selected-rule diagnostics
plus 17 captured suppressed owning diagnostics. The other 84 configured diagnostics enforce
different canonical, missing-body or source/version policies. Coverage is **209/277 check contexts**,
not equivalent defects. The scoped raw gap decreases from 233 to **232**.
[Exact accounting](diagnostic-count-components.json), [coverage status](gap-assessment.json).

## Real-service gained check: SQL firewall replacement

**Classification:** previous Swagger-only check; now diagnosed by TypeSpec.
**Status:** predicate correction verified; legacy API compatibility remains the service owner's decision.
**Project/API version:** `specification/sql/resource-manager/Microsoft.Sql/SQL` / `2026-08-01-preview`.

The authored [Server.tsp:161](https://github.com/msyyc/azure-rest-api-specs/blob/2cd3c5dd6d00a5f53214fe594afd2aef3f44d3f9/specification/sql/resource-manager/Microsoft.Sql/SQL/Server.tsp#L161)
has a legacy bulk PUT represented as an action associated with `Server`:

```typespec
@put
@action("firewallRules")
replace is ArmResourceActionSync<
  Server,
  FirewallRuleList,
  ArmResponse<FirewallRule> | AcceptedResponse
>;
```

Its response inherits custom-resource declarations without a true option:

```typespec
@Azure.ResourceManager.Legacy.customAzureResource
model ProxyResourceWithWritableName extends ResourceWithWritableName {}

@Azure.ResourceManager.Legacy.customAzureResource
model ResourceWithWritableName {
  // Resource properties omitted from this excerpt.
}
```

These are excerpts, not a complete spec. The public decorator defaults the omitted
`isAzureResource` option to false. Fresh source/selected metadata records that false value
through the response ancestry and confirms resolver exposure of `Servers.replace`.

The sealed Swagger operation `FirewallRules_Replace` returns:

```json
{ "200": { "schema": { "$ref": "#/definitions/FirewallRule" } }, "202": {} }
```

Its resolved chain is `FirewallRule` -> `common.json#/definitions/ProxyResourceWithWritableName`
-> `ResourceWithWritableName`; no member has a truthy `x-ms-azure-resource`.
[Verified sealed wire hierarchy](receipts/markers-20261202-sql-wire.json).
This document exists in the retained dataset/immutable assets; no guessed repository Swagger URL is used.

| Engine                   | Observed result                                                                              |
| ------------------------ | -------------------------------------------------------------------------------------------- |
| Swagger linter           | One retained `XmsResourceInPutResponse` finding on the bulk PUT.                             |
| Previous TypeSpec linter | No finding; custom-declaration presence incorrectly qualified the payload.                   |
| Current TypeSpec linter  | One `ARM PUT success responses must return a resource model.` finding at `Server.tsp:161:3`. |

**Cause and decision:** native marker metadata is distinct from association with a resolved resource.
Require resource-base metadata or a true custom option across ancestry, without reading extensions.
Keep provider/associated-operation scope, canonical comparisons and duplicate-warning behavior.
Do not silently rewrite the service model or add a source suppression in this linter fix.

## Why the other eight marker contexts are still missing

The former nine-context marker-policy bucket is now **one diagnosed SQL bulk PUT and eight
resolver omissions**. The eight were not fixed or retired: their payloads fail the corrected
predicate, but their annotated operations appear in neither resolver resource operations nor
`providerOperations`. They comprise two Compute, four GuestConfiguration and two other SQL PUTs.
[Every changed classification](receipts/markers-20261202-classifications.json).

Together with the ten existing Network contexts, the resolver-gap bucket is now **18 contexts /
116 Swagger observations**, with no corresponding diagnostic. This reclassification exposes
previously hidden missing coverage; it is not eight newly removed TypeSpec findings.
[All exact targets and causes](gap-analysis.md#resolver-operation-gap).

The chosen resolver-only boundary remains: no `getArmResource` discovery, direct HTTP scan or
path-based fallback. Review API/modeling prerequisites under [#5995](https://github.com/Azure/typespec-azure/issues/5995);
the distinct LIST/PATCH-only omission remains [#5994](https://github.com/Azure/typespec-azure/issues/5994).
Remaining gaps prevent full Swagger equivalence.

## Controls and historical safeguards

- Initial canonical suite: three expected failures against unchanged production source, then 64/64 passing
  after the marker correction and lifecycle refactor.
- Final canonical suite: **65/65 passing**, including a public-API minimization of the real SQL
  default-disabled ancestry/action case with the exact authored operation target. This is a legacy
  compatibility scenario, not guidance to author new PUT actions.
- True custom markers inherited through false children remain valid; false-only custom ancestry,
  unmarked virtual resources and resolved-but-unmarked matching responses warn.
- Existing multi-scope, every-registration, legacy-collision, LIST item and deduplication cases remain.
- **43 injected selected controls**, six metadata controls, two versioned metadata controls and
  **37 portable controls** pass. Six portable fixtures requiring an unrelated migration are explicitly
  non-applicable, not passes.
- Fresh inspection covers **69 projects** in the Swagger/current/previous affected union; every
  configured diagnostic exactly matches its saved full-run receipt. It captures real callbacks before
  authored suppression, not an exhaustive whole-corpus suppression count.

All prior implementations and the resolver decision were consulted before editing. The October
lifecycle shape is not restored wholesale; current per-occurrence resolver associations and array
entries are retained. The old extension-reading rule is not restored.
[Validation and production/test revision separation](validation.json).

## Companion boundary

The [public proposal](https://github.com/Azure/azure-rest-api-specs/pull/48087) and
[private proposal](https://github.com/Azure/azure-rest-api-specs-pr/pull/31526) retain their historical
CI attribution. The public proposal is closed; the private companion remains a draft.
Neither is reopened or regenerated by this source-fix cycle. A frozen SQL finding is not
proof that the current consumer branches need the same annotation; fresh consumer evidence and
explicit refresh authorization would govern a branch rebuild.
