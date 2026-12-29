# Completed smoke-4 collection checks

**Current assessment:**[562/562 = 100.00% exact original recall](numeric-coverage.md). Original attribution and validity are complete;0 required original gaps remain. The original raw/suppression tables below keep their own channel/input scopes, not the current scoped source denominator. [Current source/schema examples](current-recovery-examples.md) and [current signed causes](signed-cause-ledger.md) supersede earlier unresolved-attribution conclusions.

## Historical subset context

This completed two-project subset is retained for exact examples. Whole-population validity, capture/recovery gates and current limits are now stated in [complete-assessment.md](complete-assessment.md). Former full-capture-pending language below is historical, not a current blocker.

The [exact case ledger](smoke-4-cases.json) uses completed Advisor and Network
packets only, at source `216ccf8e69c96faa956791399edc4fe648bd70d9` and core
`c2b1bf62972de761df5aefe4337d611dc5e25c34`. Frozen Swagger is unchanged.

| Project | missingList | invalidEnvelope | pagingMetadata | Valid source check groups |
| ------- | ----------: | --------------: | -------------: | ------------------------: |
| Advisor |           0 |               1 |              1 |                         2 |
| Network |          19 |              13 |              0 |                        32 |
| Total   |          19 |              14 |              1 |                        34 |

Each group retains the actual callback operation and target type. Named
operations sharing a response model do not collapse into one source-position
group. The Read/explicit payload DAG supplies actual visible fields, union
branches and indexer boundaries.

Advisor operation **345**, `AdvisorScoreEntities.list`, has `@list` metadata,
but the actual 200 response model **356** contains only array `value`. The
paging metadata has page items and no next link. One `invalidEnvelope` and one
`pagingMetadata` warning therefore describe distinct source checks.

Network operation **1249**, `ExpressRouteProviderPorts.list`, is an actual
collection GET and has no `@list`. It still has discovered page-items/next-link
property metadata. Its `missingList` finding is valid under source policy;
discovered paging data must not be confused with declared list intent or
automatic proof of emitted `x-ms-pageable`.

Source template excerpt:

```typespec
list is Legacy.ArmListSinglePageByParent<
  ExpressRouteProviderPort,
  BaseParameters = Azure.ResourceManager.Foundations.SubscriptionBaseParameters,
  Parameters = {
    @query("$filter")
    $filter?: string;
  },
  Response = ExpressRouteProviderPortListResult,
  Error = CloudError
>
```

The retained original rules observe 138 envelope and 204 pageability occurrences
across these projects. Their input repetition and member identities remain
separate. This supplement does not equate raw totals or source message families
to per-member recall.

## Historical subset conclusion

The source/schema examples above were measured in two completed smoke projects. Their former full-capture-pending limitation is obsolete. The [current complete assessment](complete-assessment.md) and [bounded two-sided signed causes](signed-cause-ledger.md) state the final full-population counts, public recovery gates and explicit remaining policy/instance limits. These examples are not a separate whole-population denominator or migration acceptance.
