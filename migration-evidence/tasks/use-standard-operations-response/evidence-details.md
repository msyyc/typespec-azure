# Standard operations response — supporting evidence

## Differing groups and raw reports

| Cause                                               |                   Groups | Swagger raw | TypeSpec raw | Disposition                                            |
| --------------------------------------------------- | -----------------------: | ----------: | -----------: | ------------------------------------------------------ |
| Both original members report one tenant custom body |                       36 |          72 |           36 | Same body with two original checks; one source warning |
| Scoped suffix matches                               |                        2 |           4 |            0 | Swagger false positives                                |
| Reference-only tenant body controls                 |                       50 |          50 |           50 | Matching controls, not difference groups               |
| Full raw totals                                     | 88 Swagger / 86 TypeSpec |         126 |           86 | Difference 40; no raw report discarded                 |

The first two rows explain every raw differing project; the last matching
control row is retained separately. All individual projects and directional
differences remain in [the ledger](full-2-case-ledger.json).

## Gap example: overlapping shape/reference reports

- **Classification:** count-only.
- **Status:** explained under the observed named-body scope.
- **Project/API version:** Advisor / `2026-10-01`.
- **Exact endpoint:** GET `/providers/Microsoft.Advisor/operations`.

Actual source at `main.tsp:72`:

```typespec
interface Operations
  extends Azure.ResourceManager.Legacy.Operations<
      ArmResponse<OperationEntityListResult>,
      ArmDefaultErrorResponse
    > {}
```

Actual source at `models.tsp:1546`:

```typespec
model OperationEntityListResult is Azure.Core.Page<OperationEntity>;
```

`OperationEntity` has `name` and `display`, not `isDataAction`. The actual
selected body and hash-verified retained schema lack the same direct field.
The retained 200 body is:

```json
{ "$ref": "#/definitions/OperationEntityListResult" }
```

| Engine          | Observed result                                                |
| --------------- | -------------------------------------------------------------- |
| Swagger linter  | One shape report and one invalid common-types reference report |
| TypeSpec linter | One configured warning on project interface `main.tsp:72:11`   |

**Explanation:** the inherited library operation has an actual project interface
target. Its source operation type 2 maps to selected operation type 1; source
body 13 and selected body 26 remain distinct semantic IDs. Actual body-property
binding, source/item declarations, selected 200 body, direct named reference and
missing-field check establish the relation. No location/name-only join is used.

**Coverage status:** the two original checks are evidenced at this body; the
shared warning is counted once.

**Analysis:** preserve the source rule and raw member multiplicity. No code fix
is justified by the `2 / 1` report count.

Network supplies the same mechanism at GET
`/providers/Microsoft.Network/operations`, version `2026-03-01`.
Its project warning is at `main.tsp:203:11`; the body is
`Microsoft.Network.OperationListResult`, not the same-named canonical library
model. It also lacks direct `isDataAction`. The ledger retains complete source
spans and both body/operation IDs.

## Gap example: scoped suffix endpoints

- **Classification:** Swagger-linter-only.
- **Status:** confirmed Swagger false positives in the tenant requirement.
- **Project:** SiteRecovery and KubernetesConfiguration.

SiteRecovery's retained path is:

```text
/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.RecoveryServices/operations
```

The original regex matches the operations suffix without a beginning anchor.
The TypeSpec predicate is `^/providers/[^/]+/operations$` and excludes the scope.
KubernetesConfiguration's cluster-extension path has the same suffix mechanism,
while its independent tenant endpoint remains included.

| Engine          | Observed result                                                     |
| --------------- | ------------------------------------------------------------------- |
| Swagger linter  | Both original members report each scoped endpoint: four raw reports |
| TypeSpec linter | No corresponding warning at either scoped endpoint                  |

**Coverage status:** two invalid Swagger endpoint groups, not four valid misses.

**Analysis:** keep the anchored tenant scope. Do not exclude a whole project or
create a production rule merely to reproduce these suffix false positives.

## Code-backed exact naming bridge

ResourceConnector's source model is `ApplianceOperationsList`; its retained
reference is `#/definitions/applianceOperationsList`.
The actual model has the common annotation
`@clientName("applianceOperationsList")`. The pinned producer uses that common
name when assigning the named definition. The matcher accepts only this exact
annotation and actual body/type binding; it never lowercases model names.

This is a matching control, not a new difference category. All 50 shape-valid
custom bodies are also retained as reference-only controls. They are excluded
from the shape member's check slice, not treated as shape false positives.

## Producer and identity contracts

The frozen Swagger producer is source
`42a033215c7512522f4117a71b02dc60b8aff060`; the new rule source is
`d38fce3a4eba573615eaa2e78bb739c588a8f1f7`.

The following source files are byte-identical:

- `lib/legacy-types/interfaces.tsp`: `Operations<Response>` returns `Response | Error`.
- `lib/responses.tsp`: `ArmResponse<ResponseBody>` has `@bodyRoot body: ResponseBody`.
- `typespec-autorest/src/openapi.ts`: external/common references precede local
  named-schema processing; actual common client-name overrides assign definitions.

The two TSP hashes also match the sealed producer package members. The source
reference-code pin is retained separately from coordinator-owned package/source
audit; no newly emitted Swagger is substituted.

Actual Model kind/name/full namespace, actual canonical library origin and
pointer equality are separate facts. The production predicate uses the first
three, not pointer equality. The reference bridge requires an actual named body,
body-property/direct-return type identity, unique source/selected operation,
no applicable ref/common-definition override, exact naming and retained
check fingerprints before relating the literal.

## Gap analysis and decision

The observed 86 named-body requirements are accounted for. The shape contribution
is 36 and the reference contribution 86, overlapping in 36 captured warnings.
Valid grouped difference is zero; raw difference is 40.

No observed functional mismatch requires a production edit. Nevertheless,
literal-reference syntax is not independently enforced by the kind/name/namespace
predicate. `useRef`/external-ref overrides and transformed-common emission can
decouple the accepted type from the reference. Focused controls and owning-library/
emitter policy review remain required before full syntax equivalence or retirement.
No positive corpus count is invented for those unobserved branches.

Full-2 is a new source/target-only capture over all 490 frozen projects. It does
not recover run2's missing original ledger or certify defaults, whole-PR CI,
package availability, enablement or migration acceptance. Keep existing
[Azure/typespec-azure#6207](https://github.com/Azure/typespec-azure/issues/6207).
