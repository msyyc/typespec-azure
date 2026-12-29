# Polling metadata: retained ownership and case audit

> **Historical pre-backfill assessment.** This file preserves the earlier recorded
> profile, counts and named-cache investigation. Its missing-event/package-binding
> conclusions are superseded by the [complete current-source assessment](full-case-assessment.md).
> The completed full-3 ledger establishes20 matched original keys/19 warnings,
> eight uncovered cases and19 distinct status-policy decisions. Old cache data is
> not relabeled as this completed capture; genuine policy and behavior gaps remain.

## Difference-group summary

| Group                              | Swagger raw | Selected TypeSpec raw | Coverage status, exact cause and proposed action                                                                                                                                                      |
| ---------------------------------- | ----------: | --------------------: | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Advisor generateRecommendations    |           2 |                     1 | Both original marker/header checks are valid at the same POST; one source warning covers the selected polling predicate. Retain distinct member checks and one warning.                               |
| PUT/DELETE/non-collection POST 202 |          27 |                     0 | These are recorded selected-rule-only observations, not 27 proved combined-owner gaps. Components purge is confirmed missing; remaining delegated correspondence needs the exact target/check ledger. |
| HorizonDb cluster PUT              |           0 |                     1 | Valid stronger source-metadata finding despite an emitted legacy flag. Retain source policy without adding Swagger recall.                                                                            |

The remaining 18 reported matched occurrences contribute equally to the raw subtotal but lack a preserved per-event same-check ledger. Full recorded arithmetic is `47 - 20 = 1 + 27 - 1 = 27`; the [18-project table](evidence-details.md#4-full-per-project-comparison) preserves positive 28 and negative 1 differences. Accounting closure is not semantic closure.

## Owner matrix and attribution

All links pin assessed source `216ccf8e69c96faa956791399edc4fe648bd70d9`.

| Original check                                              | Owner/predicate                                                                                                                                                                                                   | Traversal and evidence                                                                                                                                                                                                                                                                                                                                   | Assessment boundary                                                                                                    |
| ----------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| PATCH 202 or collection-action POST 202                     | [lro-missing-polling-metadata](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/lro-missing-polling-metadata.ts#L53-L65)  | Concrete project service operation, then undefined `getLroMetadata`; [tests](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/test/rules/lro-missing-polling-metadata.test.ts) include semantic/plain headers, source templates, overlapping services and callback effects | Recorded 14 direct LroExtension hits; only exact retained source/check cases receive correspondence credit.            |
| Qualifying headers on PUT/PATCH/POST/DELETE 200/201/202/204 | Same selected owner                                                                                                                                                                                               | Header names compared case-insensitively; source metadata, not literal wire flag, determines compliance                                                                                                                                                                                                                                                  | Recorded six original hits plus HorizonDb; complete target/event attribution is missing.                               |
| PUT status policy                                           | [arm-put-operation-response-codes](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/arm-put-response-codes.ts)            | `getArmResources(program)` resource lifecycle operations and approved status policies, not a literal-marker traversal over every service route                                                                                                                                                                                                           | Project hits cannot prove the original missing-marker check.                                                           |
| DELETE status policy                                        | [arm-delete-operation-response-codes](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/arm-delete-response-codes.ts)      | Registered resource lifecycle deletes                                                                                                                                                                                                                                                                                                                    | Same-operation numeric status mismatch and original absent marker must be proved separately.                           |
| POST status/body policy                                     | [arm-post-operation-response-codes](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/arm-post-response-codes.ts#L82-L107) | Registered create/update/actions; source `getLroMetadata` selects sync/async sets, with return-type body targets                                                                                                                                                                                                                                         | Compound body/set warnings are not automatically original marker checks; library target retention/suppressions matter. |

The old 14/15 project and 211-warning probe totals are retained historical observations. The selected-rule manifest does not retain those per-target callbacks or suppression-inclusive delegated receipts. No new control is run or claimed. Frozen membership must remain explicit: LroExtension's proposed 1:many owners and the header member's selected 1:1 owner do not authorize a general two-member/four-owner equivalence graph.

The bounded named-cache check found candidate selected-rule raw files, but only `configured`/`running` preparation metadata. It does not bind the completed driver/worker options, target-only policy and full source/package payload to the reader report's declared capture. These unknown-profile events are not imported. Delegated per-target/check attribution remains separately missing even if the selected-rule binding is later closed.

## Advisor same-check subtotal

Project/version: Advisor / `2026-10-01`. Actual frozen source `routes.tsp:115-127`:

```typespec
@action("generateRecommendations")
generate is ArmProviderActionSync<
  Scope = SubscriptionActionScope,
  Parameters = {},
  Response = ArmAcceptedResponse & {
    @header("Location")
    Location: string;
  },
  Error = ArmDefaultErrorResponse
>;
```

The saved `Recommendations_Generate` POST has 202 with `Location`/`Retry-After` headers and no true LRO flag. One original LroExtension check and one XMSLongRunningOperationProperty check both fire; the recorded selected source warning is one. [Pinned source](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/advisor/resource-manager/Microsoft.Advisor/Advisor/routes.tsp#L106-L128).

**Gap analysis and decision:** two valid original member checks have genuine same-endpoint/predicate correspondence to one source warning. This is a confirmed subtotal, not proof for the remaining reported 18 member matches.

## Custom Components purge

Project/version: ApplicationInsights Components / `2025-01-23-preview`. The exact authored `ApplicationInsightsComponent.tsp:110-118` source is:

```typespec
purge is ArmResourceActionSync<
  ApplicationInsightsComponent,
  ComponentPurgeBody,
  AcceptedResponse & {
    @bodyRoot
    _: ComponentPurgeResponse;
  },
  Error = ErrorResponseComponents
>;
```

The saved `Components_Purge` POST at `.../Microsoft.Insights/components/{resourceName}/purge` has:

```json
{
  "responses": {
    "202": {
      "description": "Azure operation completed successfully.",
      "schema": { "$ref": "#/definitions/ComponentPurgeResponse" }
    }
  }
}
```

There is no true LRO flag or qualifying response header. Swagger reports one LroExtension finding. The recorded cross-check reports zero at this route across all four owners; the selected source requires PATCH or marked collection action/header, while delegated owners traverse `getArmResources`, not every custom route. [Exact source](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/applicationinsights/resource-manager/Microsoft.Insights/ApplicationInsights/Components/ApplicationInsightsComponent.tsp#L102-L118).

**Gap analysis and decision:** one confirmed original required check remains missing in current TypeSpec ownership. Retain [Azure/typespec-azure#6395](https://github.com/Azure/typespec-azure/issues/6395), related with [Azure/typespec-azure#6444](https://github.com/Azure/typespec-azure/issues/6444). A prospective owning traversal change needs this concrete custom POST 202 control, a standard async-resource compliant control and target/suppression retention checks. Report-only work does not approve a code change or policy retirement.

ApiManagement `BackendContracts.reconnect` likewise uses `BackendContractOps.ActionSync<..., AcceptedResponse>` at `BackendContract.tsp:191`; it also carries an authored `arm-post-operation-response-codes` suppression. The old zero-hit project/route assertion without retained delegated callbacks cannot distinguish skipped traversal from a hidden warning. Keep it **pending**, not another automatically proved gap.

## HorizonDb source policy

Project: HorizonDb cluster PUT. Source `routes.tsp:23-32` declares:

```typespec
@Azure.ClientGenerator.Core.Legacy.markAsLro
@autoRoute
@armResourceCreateOrUpdate(Cluster)
@put
createOrReplace is Azure.ResourceManager.Foundations.ArmCreateOperation<
  ResourceInstanceParameters<Cluster>,
  Cluster,
  ClusterReplaceAcceptedResponse | ClusterCreateAcceptedResponse,
  ErrorResponse
>;
```

The actual source supplies a legacy SDK mark but lacks semantic polling decorators. Its qualifying headers trigger the selected rule and `getLroMetadata` is undefined; the recorded source warning is one. The true emitted legacy flag satisfies the original wire-marker requirement, so Swagger is zero. [Exact source](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/horizondb/resource-manager/Microsoft.HorizonDb/HorizonDb/routes.tsp#L20-L32); [discriminating output-only flag test](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/test/rules/lro-missing-polling-metadata.test.ts#L401-L423).

**Gap analysis and decision:** a valid additional TypeSpec source-policy finding, not a missing Swagger literal-marker predicate. Preserve the requirement without inventing another original match.

## Assessment boundary

All 47 original wire checks are independently replayed against retained documents; selected source grouping and the two representative valid targets are explicit. Required combined coverage remains incomplete: 26 candidate gaps, 18 additional claimed direct member matches and delegated per-event ownership need the missing target/check receipts. No blanket equivalence, acceptance or approved retirement is asserted.
