# API-version source/check evidence

Reader-facing [primary ARM report](migration.md), [separate Core head](core-assessment.md)
and [head-slice receipt](head-slices.json) retain distinct candidates and counts.

## Retained API common-origin checks

Fourteen primary ARM warnings have an actual retained API operation and matching
API-version parameter metadata: ten generic/specific Resources operations and
four KeyVault operations. Every retained API already has a required query
`api-version` with emitted `type: "string"`. Their source parameter lacks the
exact standard common origin expected by `use-api-version`; these are stronger
source checks, not missing Swagger queries.

The five SpecificResources source operations use path parameter `subscriptionId`
of `Azure.Core.uuid`, while selected HTTP metadata uses `string`. That unrelated
path-type change is not a reason to discard an otherwise identical API-version
check. Recount matches the relevant API-version parameter, actual project/version,
full path/method and emitted operation. It does not promote arbitrary AST pairs.

The [primary ledger](runs/refresh-20261228-pr6488/analysis.json) keeps each operation,
actual query, source target/range, selected candidate and retained Swagger document
hash. Fourteen is not obtained from project overlap or choosing a minimum.

## Source-only operations

Seventeen primary source groups have no exact path/method in any retained Swagger:

| Source family                                   | Groups | Source/selected evidence                                       | Disposition                     |
| ----------------------------------------------- | -----: | -------------------------------------------------------------- | ------------------------------- |
| CostManagement customized operations            |      2 | Parameter-only inferred source paths; no emitted counterpart   | Applicability pending           |
| KeyVault customized deleted-resource operations |      4 | Back-compatible source declarations, no emitted counterpart    | Applicability pending           |
| Policy-by-ID operations                         |      4 | Selected HTTP candidates exist, but no retained emitted path   | Applicability/selection pending |
| SignalR customized operations                   |      6 | Client source declarations with inferred parameter-only routes | Applicability pending           |
| Storage customized deleted-account operation    |      1 | No API-version query; no selected/emitted operation            | Applicability pending           |

Thirty of the 31 primary source groups have an actual query named `api-version`.
For example, a customized CostManagement declaration has:

```typespec
@query("api-version")
apiVersion: string,
```

The source property is directly authored, not inherited from the standard
common-types parameter model, so the origin check warns. Its inferred
`/{extensionProvider}/{operationId}/{scope}` route is not a retained API operation.
A source finding cannot become a confirmed API defect merely because this
parameter or operation name resembles an emitted one.

Storage's one customized operation has no API-version query, but is also absent
from selected/emitted API operations. It is not one recovered Swagger false
negative. All source-only observations and suppressions remain in the unfiltered
31 ARM/one Core packet events; they are not discarded as zero.

## KeyVault fixed foreign API-version boundary

The actual source LIST operation at `/subscriptions/{subscriptionId}/resources`
contains:

```typespec
@apiVersion(false)
@query("api-version")
@OpenAPI.extension("x-ms-api-version", false)
`api-version`: "2015-11-01",
```

The emitted API query is present, required and string-typed. ARM's warning concerns
standard parameter origin; Core's warning concerns the authored name and literal
type. One operation has two distinct owner diagnostics, not two missing-query
violations. The exact source range and captured warning are in both per-head
ledgers; the desired Core/fixed-foreign-version exception is pending owner review.

## Header and template controls

The primary [ARM positive control](runs/refresh-20261228-pr6488/controls/positive.tsp)
inherits a concrete endpoint from a generic interface:

```typespec
interface Reads<T> {
  @get read(@path name: string, @header("api-version") apiVersion: string): T;
}
@route("/providers/Microsoft.Refresh/widgets/{name}")
interface Widgets extends Reads<string> {}
```

It warns because the plain header lacks common parameter origin. The
[compliant control](runs/refresh-20261228-pr6488/controls/compliant.tsp) spreads
`ApiVersionParameter`, and the
[suppressed control](runs/refresh-20261228-pr6488/controls/suppressed.tsp) has zero
configured plus one suppressed ARM diagnostic. Both worker variants agree.

This is not proof of an independent header/query-name predicate. The current ARM
code checks scalar/source-property/model namespace ancestry and exactly-one count;
it does not explicitly test transport kind or query ordering. Core's independent
head checks authored name/Scalar name only after versioning eligibility. Source
inspection and executed controls must not be merged into blanket equivalence.

## Gap analysis and decision

Zero original Swagger corpus violations mean no observed recall denominator.
The primary ARM slice has 14 confirmed actual-API common-origin findings and 17
source-only applicability-pending groups. Core's one actual-query-present case has
a separately pending source-contract decision. Keep source scope, query presence,
common origin, builtin-string naming and namespace eligibility distinct.

Both original heads passed 490 programs and their own test/control/payload/integrity
gates. They remain separately sourced; 32 plus 32 is never a combined coverage
total. No new corpus or production change is justified by this report alone.
Keep existing authored suppressions and refer policy exceptions to the ARM/Core/
SDK owners. Public asset replay, PR-wide CI, normal default activation and
migration acceptance remain pending/not assessed.
