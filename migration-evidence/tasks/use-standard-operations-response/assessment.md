# Standard operations response assessment

The [main report](migration.md) and both members use the completed new full-2
assessment. Historical configured run2 remains separate: its original individual
ledger was not recovered, and new events are not relabeled as that run.

## Member and warning matrix

| Actual category                                            | Swagger endpoint groups | Original raw reports | Attributed shared TypeSpec warnings |
| ---------------------------------------------------------- | ----------------------: | -------------------: | ----------------------------------: |
| Tenant custom body, shape passes and local reference fails |                      50 |                   50 |                                  50 |
| Tenant custom body, shape and local reference fail         |                      36 |                   72 |                                  36 |
| Scoped suffix endpoint reported by both originals          |                       2 |                    4 |                                   0 |
| Total observed                                             |                      88 |                  126 |                                  86 |

This matrix follows actual body/check evidence, not project overlap or equal
totals. The shape slice has 36 warnings; the reference slice has 86. They overlap
in the same 36 captured warnings, so the group remains 86, not 122.
The other 50 source warnings are unrelated identity-only checks in the shape
slice and are retained in the reference/group evidence.

## Independent validity

- **Swagger:** 86 tenant endpoint groups independently violate at least one
  original predicate. The two scoped suffix groups are false positives under
  the already assessed tenant requirement.
- **TypeSpec:** all 86 captured warnings have actual eligible single 200 custom
  bodies. The source kind/name/namespace predicate fails, the project operation
  or interface target is retained, and exact configured/suppressed callback
  multisets reconcile. Canonical-library origin is verified separately.
- **Source policy versus pointer:** production checks names and namespace, not
  pointer equality. Analysis does not call a same-named user model canonical
  merely because its name matches.

## Deterministic relationships

Every admitted relation requires:

1. Actual semantic operation identity and source/selected mutator mapping.
2. Exact project, selected version, GET path and unique 200 body.
3. Separate source and selected Type IDs, with non-template named body/item
   declaration witnesses and no ambiguous dispatch.
4. Actual body/bodyRoot property type binding or direct response-model identity.
5. The unchanged Swagger-producer/TypeSpec-source `Operations<Response>` return and
   `ArmResponse<ResponseBody>` body templates. Their bytes also match sealed
   producer package members.
6. The pinned named-reference producer contract, no source ref/common-definition
   override, and exact emitted name. ResourceConnector uses its actual common
   `@clientName("applianceOperationsList")`.
7. Hash-verified retained schema/reference and matching material source,
   selected and schema check fingerprints.

The literal is never used as a canonical Type ID. Body owner, type binding and
producer branch are established first. The [complete ledger](full-2-case-ledger.json)
retains every raw observation, actual edge, input hash, body witness and guard.

## Scoped Swagger groups

SiteRecovery reports
`/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.RecoveryServices/operations`.
KubernetesConfiguration reports a second provider below a cluster resource.
Both original suffix patterns admit these paths. The TypeSpec anchored tenant
pattern excludes them. Each endpoint supplies two raw reports; no entire
KubernetesConfiguration project is excluded.

## Execution and count reconciliation

Full-2 completed 490 TypeSpec and 490 metadata results, with no failures,
86 configured and zero suppressed warnings, in 1,921.279 seconds under 3,600.
The original frozen Swagger observations remain 38 shape plus 88 reference.
Raw `126 - 86 = 40 = 36 + 4`; 452 projects have equal raw counts, Swagger-higher
excess is 40 and TypeSpec-higher excess is zero.
The actual spec-owned compiler-input union is 4,342, not the 4,338 project
snapshot inventory.

## Gap analysis and decision

**Observed coverage:** all 86 valid named result-body groups are related;
36 also have a confirmed material shape violation. No observed group remains
unclassified or demonstrates a required-check mismatch in this declared scope.

**Cause:** one source body warning replaces overlapping original member reports,
while two scoped suffix groups are excluded. Matching follows actual nominal
body ownership and source/selected/schema checks, not literal-name coincidence.

**Analysis and proposed action:** retain the observed source rule; no production
change is justified to equalize raw reports. Source namespace/name policy does
not independently enforce every literal-reference override or transformed-common
emission branch. Focused authorability/control and owning-library/emitter review
remain required before broad original-syntax equivalence or policy retirement.
The code-backed limitation remains visible even though no corpus case exposes it.

Keep [Azure/typespec-azure#6207](https://github.com/Azure/typespec-azure/issues/6207),
package availability, enablement, large-packet audit, whole-PR CI and acceptance
separate. The coordinator owns packet publication and its pending audit.
