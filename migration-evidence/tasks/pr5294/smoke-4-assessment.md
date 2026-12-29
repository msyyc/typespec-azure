# Completed smoke-4 PATCH source checks

## Historical subset context

This completed two-project subset is retained for exact examples. Whole-population validity, capture/recovery gates and current limits are now stated in [complete-assessment.md](complete-assessment.md). Former full-capture-pending language below is historical, not a current blocker.

All four PATCH members remain one assessment. This supplement uses completed
Advisor/Network packets only; [the source cases](smoke-4-cases.json) do not
replace production or historical staging population counts.

| Project | Original reserved-path source warnings | Valid source groups | Same-check Swagger correspondence |
| ------- | -------------------------------------: | ------------------: | --------------------------------- |
| Advisor |                                      0 |                   0 | Not assessed                      |
| Network |                                      2 |                   2 | Not assessed                      |

The actual callback owner is project interface **4179**, not a guessed
operation from a source position. Its one relevant PATCH operation is **4213**:

`/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Network/firewallPolicies/{firewallPolicyName}/signatureOverrides/default`.

The exact request DAG reaches properties **4195** and **4196**, the writable
root `id` and `type` fields. Both are valid under the dedicated reserved-root
predicate. The same `WritableResource` declaration can serve other endpoints;
those other uses are not inferred as additional PATCH findings.

Verified source excerpts:

```typespec
id?: string
```

```typespec
type?: string
```

The retained Swagger rule reports `id`, `name` and `type` at that same PATCH
parameter, three distinct checks at one reported JSON location. Its body refers
to `SignaturesOverrides` in `firewallPolicy.json`. The additional `name` finding
still needs its effective-input/reference/annotation policy interpretation.
Neither three reported fields nor two source fields can be normalized solely
by that shared location.

## Historical subset conclusion

The source/schema examples above were measured in two completed smoke projects. Their former full-capture-pending limitation is obsolete. The [current complete assessment](complete-assessment.md) and [bounded two-sided signed causes](signed-cause-ledger.md) state the final full-population counts, public recovery gates and explicit remaining policy/instance limits. These examples are not a separate whole-population denominator or migration acceptance.
