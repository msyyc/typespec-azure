# Separately scoped Core PR6486 assessment

Return to the [primary ARM report](migration.md). This evidence describes
[Azure/typespec-azure#6486](https://github.com/Azure/typespec-azure/pull/6486) at
`3d9ae7c2415615c9e7bf568088bc3d9bec42d906`, not the ARM repair candidate.

## Source and controls

The exact Core source requires a version map for the operation, then searches
raw source parameter properties for authored name `apiVersion`, Scalar kind
and scalar type name `string`. The new guards exclude template
declarations/instances and operations on generic interface declarations.
Concrete aliases and inherited endpoints remain checked in the eight focused
tests and six compiled canonical/instrumented controls.

The predicate does **not** require query placement, wire name `api-version`,
requiredness or scalar namespace identity. A plain `@header("api-version")
apiVersion: string` therefore passes the source name/type predicate in a
versioned operation; this is source-inspected, not an executed new header probe.
Unversioned operations bypass this owner. A derived scalar named differently
from `string` is not accepted merely because it is assignable to string.

The [positive control](runs/refresh-20261228-pr6486/controls/positive.tsp) is a
versioned generic operation alias without an API-version parameter. It produces
one selected Core warning in each worker, not a generic-declaration duplicate.
The [common-parameter control](runs/refresh-20261228-pr6486/controls/compliant.tsp)
has zero selected Core warnings, and the
[suppressed control](runs/refresh-20261228-pr6486/controls/suppressed.tsp) has zero
configured plus one suppressed. Other selected-owner contributions are not added
to those primary control counts.

## Captured corpus slice

| Metric                    | Core owner at Core head | ARM companion at Core head |
| ------------------------- | ----------------------: | -------------------------: |
| Configured                |                       0 |                          0 |
| Suppressed raw            |                       1 |                         31 |
| Source operation groups   |                       1 |                         31 |
| Observed Swagger findings |                       0 |                          0 |
| Corpus recall             |          Not applicable |             Not applicable |

The Core warning is KeyVault's `VaultsOperationGroup.list`, at
`/subscriptions/{subscriptionId}/resources`. The actual API has a required string
query named `api-version`; its source property is named `` `api-version` `` and
has literal type `"2015-11-01"`, with `@apiVersion(false)` and
`x-ms-api-version: false`. It fails the implemented authored-name/Scalar-name
predicate, not an actual missing-query check.

This one case's **independent desired-policy validity is pending**: the owner must
decide the fixed foreign Resources API contract and source naming/string-type
boundary. It is not credited as a confirmed original Swagger violation or
automatically classified as false positive. There is no positive Swagger recall
denominator.

Both owners warn on the same KeyVault operation. The packet's total 32 is not
32 unique operations, and it does not prove the ARM guard repair was applied in
this head. Conversely the ARM-head packet includes the unchanged Core companion;
neither packet is a synthetic candidate containing both repairs.

## Provenance and decisions

The [Core manifest](runs/refresh-20261228-pr6486/manifest.json),
[validation](runs/refresh-20261228-pr6486/validation.json) and
[exact event/parameter ledger](runs/refresh-20261228-pr6486/analysis.json) retain
the separately sealed source, core/compiler/15-payload binding and all 490
successful programs. Its ARM companion data can be compared explicitly to the
other head, but matching counts do not join their candidates.

Retain the guard repair, source controls and existing
[Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438).
Do not change the fixed API contract merely to remove the warning. Query/wire-name,
literal/builtin-string naming and source-only scope decisions remain explicit;
this report does not authorize another production predicate or approve retirement
of the original requirement. Public replay, default activation, PR-wide CI and
migration acceptance are pending/not assessed.
