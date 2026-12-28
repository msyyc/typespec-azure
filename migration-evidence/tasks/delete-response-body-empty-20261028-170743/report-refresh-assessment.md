# DELETE body: PR6489 assessment

## Differing-project summary

Only two projects differ in the **actual DELETE 200/204 slice**.

| Project | Swagger raw / valid groups | TypeSpec raw / valid targets | Cause, coverage status and proposed action                                                                                                          |
| ------- | -------------------------: | ---------------------------: | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| Policy  |                      1 / 1 |                        2 / 2 | Primary operation matches; one SDK-scoped deleteById has no retained wire counterpart. Preserve source scope and suppression.                       |
| Search  |                      1 / 1 |                        2 / 2 | Primary operation matches; one client override has a different route and no selected-service/wire counterpart. Preserve exact route/owner identity. |

All other 488 project raw counts agree. Full [490-project CSV](runs/refresh-20261228-pr6489/project-accounting.csv) and [operation/status ledger](runs/refresh-20261228-pr6489/accounting.json) retain the population, all 45 matches and both directions. Signed raw difference is −2; no unexplained residual remains.

## Independent validity and exact correspondence

The original [selector](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/packages/rulesets/src/spectral/az-arm.ts#L287-L297) selects DELETE 200/204 schema nodes in both `paths` and `x-ms-paths`, then applies falsy. Every captured original schema is truthy, including empty objects. All 45 actual source/selected response bodies are present at the same project/route/DELETE/status.

The actual event operation comes from the sealed metadata, not a guessed message or shared node. The TypeSpec predicate checks body existence for that exact numeric status. A pair requires source/selected route, verb, status and body agreement plus the same retained wire response. All 45 original contexts pair; the two extras do not.

One operation may violate both 200 and 204. Those are different checks, even if both diagnostics use one source location. [This head's 26 tests and six controlled compilations](runs/refresh-20261228-pr6489/validation.json) remain independently scoped; other reports' controls are not reused.

## Policy deleteById

Project: `Microsoft.Authorization/policy`; source `client.tsp:94`.

```typespec
@scope("java,csharp,go,python")
@clientLocation(PolicyAssignments)
@delete
@route("/{+policyAssignmentId}")
op deleteById(...PolicyAssignmentIdParameter, ...Azure.Core.Foundations.ApiVersionParameter):
  | PolicyAssignment
  | ArmDeletedNoContentResponse
  | ErrorResponse;
```

Actual source 200 has a body; the captured shouldBeEmpty200 event is suppressed by the authored compatibility directive. The selected HTTP snapshot includes a candidate at `/{policyAssignmentId}`, but retained AutoRest Swagger does not. The primary `PolicyAssignments_Delete` service operation remains a separate matched case.

| Target                            | Swagger | TypeSpec | Disposition                                              |
| --------------------------------- | ------: | -------: | -------------------------------------------------------- |
| Primary service DELETE/status200  |       1 |        1 | Exact source/selected/wire match.                        |
| SDK-scoped `deleteById`/status200 |       0 |        1 | Valid source-policy finding, outside emitted comparison. |

**Gap analysis and decision:** keep one valid SDK source finding, not another emitted match or a false positive. Selected HTTP membership and a similar resource name do not establish emitted identity. API/SDK owners retain suppression/model decisions; no report-only code change or policy retirement is authorized.

## Search client override

Source `client.tsp:499` has an explicit client-only override and the existing compatibility suppression. Its relevant actual source shape is:

```typespec
@autoRoute
@delete
op privateEndpointConnectionsDeleteCustomization(
  ...ApiVersionParameter,
  ...SubscriptionIdParameter,
  ...CommonTypes.ResourceGroupNameParameter,
  ...Azure.ResourceManager.Legacy.Provider,

  @path
  @segment("searchServices")
  @key
  searchServiceName: string,

  @path privateEndpointConnectionName: string,
  params?: `search-management-request-options`,
): ArmResponse<Microsoft.Search.PrivateEndpointConnection> | NotFoundResponse | CloudError;
```

This shortened excerpt omits documentation/constraints, not semantic arguments. Actual source route is `.../searchServices/{searchServiceName}/{privateEndpointConnectionName}`. The emitted primary route includes the **`privateEndpointConnections` literal segment**. The override has zero selected-service candidates and no retained wire operation at its actual route; no fuzzy segment normalization is used.

| Target                                              | Swagger | TypeSpec | Disposition                                                        |
| --------------------------------------------------- | ------: | -------: | ------------------------------------------------------------------ |
| Primary privateEndpointConnections DELETE/status200 |       1 |        1 | Exact corresponding body check.                                    |
| Client override DELETE/status200                    |       0 |        1 | Different source route/owner, outside selected-service comparison. |

**Gap analysis and decision:** preserve the second valid source-policy target, complete raw event and actual route. Do not delete it as noise or claim that the primary warning covers both source declarations. SDK/API owners retain compatibility choices.

## Empty schema and suppression examples

SecurityInsights `AutomationRule` DELETE has body-bearing 200/204 responses using explicit `@body body: unknown`; saved `"schema": {}` on each is still truthy. The current actual event/status checks match both, including captured suppressed events. AppService's five primary DELETE operations similarly produce separate 200/204 checks. Suppression is not compliance or missing owning behavior.

**Gap analysis and decision:** no required current DELETE-body gap is demonstrated. Keep compatibility suppressions visible and service-owned; do not modify the linter merely to remove their warnings.

## Correct mixed-rule scope

PR6489 captures exactly 379 owner events:

| Family           | Raw events | DELETE report disposition                                     |
| ---------------- | ---------: | ------------------------------------------------------------- |
| shouldBeEmpty200 |         41 | All actual DELETE200 events included.                         |
| shouldBeEmpty204 |         12 | Six DELETE204 included; five GET204 and one POST204 excluded. |
| shouldBeEmpty202 |        260 | Different status/check, excluded.                             |
| default          |         66 | Required-body family, excluded.                               |

Thus the mapped DELETE slice is **47**, not the old 53. The old AppService “five client DELETE204” events were actual GETs; SecurityInsights' additional 204 was POST. These six are not fixed DELETE defects or equivalence evidence. Exact method/status/owner data, not family name, establishes exclusion.

The required-body family also has 21 current first-404 false positives, outside this DELETE forbidden-body comparison. They remain visible in the separate PUT-success report's supporting evidence; no duplicate diagnosis or broad owner success claim is made.

## Source/control and publication boundary

Source4782bf/coreb2a/compiler1.19 differs from historical source/core/closure. Equal unfiltered 379 totals are not per-case or code-effect proof. Current source guards preserve actual aliases/inherited endpoints, while HEAD and first-response/POST200 rules retain their own limits.

All 490 programs succeeded; 26 tests, six canonical/instrumented compilations, all 15 archive payloads and full baseline integrity passed at this head. Every indexed packet file is included unchanged under `runs/refresh-20261228-pr6489`. Actual compiler input union 4,342 differs from project snapshots 4,338. Public replay, PR-wide CI, default activation and acceptance remain unassessed. The observed 45/45 original correspondence is not blanket functional equivalence.
