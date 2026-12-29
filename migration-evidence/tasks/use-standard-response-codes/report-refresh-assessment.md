# Response codes: frozen count and correspondence audit

> **Historical pre-backfill assessment.** The earlier218/full398 observations and
> unresolved source/package/profile binding below remain historical evidence.
> The [complete current-source assessment](full-case-assessment.md) supersedes the
> missing-event and unavailable-filtered-count conclusions with220 scoped checks,
> 178 exclusions and exact member-scoped signed ledgers. No previously rejected
> named-cache observation is admitted or relabeled by that completed capture.

## Difference-group summary

The [retained project table](evidence-details.md#3-full-per-project-scoped-comparison-noerrorcoderesponses--getresponsecodes) records the non-PATCH 251/218 scope and its positive/negative project differences. The later manifest records the full 251/398 rule. Neither provides full per-event TypeSpec targets; they must not be silently conflated.

| Mechanism                                    | Swagger count evidence                                                          | TypeSpec count evidence                                                                    | Status and proposed action                                                                                                        |
| -------------------------------------------- | ------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------- |
| Shared original checks at one wire operation | 71 operations carry both GET-set and explicit-code original findings            | Compound GET policy can cover related checks; exact captured TypeSpec target edges missing | Preserve each original check, not a deduplicated 178-operation baseline denominator.                                              |
| Multiple disallowed codes at one operation   | Two AppService PUT/PATCH operations each have 400 and 404                       | Operation-level policy can consolidate codes; exact raw warning events missing             | This explains two actual wire multi-code groups, not the old blanket +24 attribution.                                             |
| PATCH scope                                  | Three original code occurrences at two operations in BillingBenefits/AppService | 180 full-owner PATCH findings; old 12/168 split lacks same-check event proof               | Retain relevant PATCH evidence and exclude only demonstrably unrelated predicates; do not infer eleven emitted AppService checks. |
| Source-only Search/deploymentStacks          | Old summary attributes 6/11 occurrences and net −5                              | Exact source/selected-version warning attribution missing                                  | Preserve as historical cause hypothesis, not five established valid grouped improvements.                                         |

## Missing correspondence

The frozen evidence tree contains `runs/run-1/coverage.json`, `coverage.md` and the later `manifest.json`; no per-event full-owner TypeSpec warning/source/check ledger or package-bound callback archive is linked. The immutable Swagger archive was recovered, hash-verified and independently recounted. Its two original shards provide **251 valid original member/check keys**: 96 GET sets + 155 code checks. NoErrorCodeResponses uses 153 operations because two operations each have two invalid codes.

The original members share 71 wire operations (AppService 55, DataFactory 7, Solutions 4, ContainerApps 2, Advisor 2, SerialConsole 1). Distinct original requirements remain separate even on one operation. The 178-operation union is not 178 original checks or proof of a TypeSpec bijection.

The missing artifact is exact TypeSpec operation/source target + message/predicate family + configured/suppressed event identity. Source correctness, an equal GET subtotal, a project intersection and a source location key cannot replace that artifact. No new corpus or metadata probe is authorized in this report-only refresh.

The subsequent bounded coordinator-named cache check found candidate raw files. Their preparation manifests record `configured`/`running`, whereas the published reader manifests describe completed `target-only` captures. Original completed driver/worker-option receipts and full source-to-package payload binding were not retained in the allowed named metadata. Entrypoint hashes alone do not prove every rule JS payload. These events are not imported or relabeled. The remaining question is compatibility/provenance, not simply whether raw files exist.

## AppService multi-code source/schema example

Project/version: AppService / `2026-09-01`. Exact `VnetRoute.tsp:81-102` source:

```typespec
createOrUpdateVnetRoute is ArmResourceCreateOrReplaceSync<
  VnetRoute,
  Response =
    | ArmResourceUpdatedResponse<VnetRoute>
    | ArmBadRequestResponse
    | ArmNotFoundResponse,
  Error = DefaultErrorResponse
>;

@patch(#{ implicitOptionality: false })
updateVnetRoute is ArmCustomPatchSync<
  VnetRoute,
  PatchModel = VnetRoute,
  Response =
    | ArmResourceUpdatedResponse<VnetRoute>
    | ArmBadRequestResponse
    | ArmNotFoundResponse,
  Error = DefaultErrorResponse
>;
```

Both emitted operations at `.../Microsoft.Web/serverfarms/{name}/virtualNetworkConnections/{vnetName}/routes/{routeName}` include 400 and 404, besides success/default. Swagger emits **two code checks per operation**, four in total. The source rule's default explicit-code branch and PATCH set branch have different diagnostic units. The TypeSpec per-event records for these targets are missing; no four-to-two captured correspondence is invented. [Exact source](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/web/resource-manager/Microsoft.Web/AppService/VnetRoute.tsp#L77-L103).

**Gap analysis and decision:** the original invalid code checks are independently valid. The source implementation can consolidate a compound status-set warning, but complete observed correspondence is pending. Repair the comparison ledger, not production code to equalize raw totals.

## PATCH accounting counterexample

The frozen NoErrorCodeResponses shard contains exactly:

- BillingBenefits `PATCH /providers/Microsoft.BillingBenefits/savingsPlanOrders/{savingsPlanOrderId}/savingsPlans/{savingsPlanId}` / `404`: one original check.
- AppService `PATCH .../virtualNetworkConnections/{vnetName}/routes/{routeName}` / `400` and `404`: two original checks at one operation.

The old report credits eleven AppService PATCH warnings plus one BillingBenefits warning as twelve direct original overlaps. Eleven source warnings could include other versions, owners or predicates; the shard proves only two emitted AppService PATCH code checks. Do not silently replace that missing attribution with either twelve matches or zero.

**Gap analysis and decision:** preserve BillingBenefits' documented relevant-warning claim, all three independently valid original PATCH code findings and the full configured 180-warning PATCH slice. The specific TypeSpec event is not independently retained; do not turn the source violation into an observed warning. Only actual same-target/predicate evidence can define the scoped raw total. The old predicted `398 - 168 = 230` is not an independently verified final comparison.

## Signed reconciliation

Independently summed non-PATCH project accounting is 251 − 218 = +33, with Swagger-higher excess 38 and TypeSpec-higher excess 5. The later full-owner scope is 251 − 398 = −147, with the source report's recorded +24/−171 project excesses and 426 equal projects. Those full-owner directions cannot be replayed from the narrower project ledger; the scopes differ by 180 PATCH warnings.

The older cause equation `(0 - 168) + (194 - 170) + (6 - 11) + (51 - 49) = -147` is algebraically correct but not a verified cause partition: its +24 multi-code explanation conflicts with the newly recovered two multi-code operation keys and 71 cross-member operation overlaps. Retain the historical numbers; do not promote the equation to complete same-check accounting.

## Function and control scope

Actual source `use-standard-response-codes.ts` has:

- GET required 200, optional 202, default ignored.
- ARM PATCH sync required 200, LRO required 200/202, plus forbidden 202 body.
- An explicit-code loop outside a method policy, permitting only 200/201/202/204/default.
- Template guards and source LRO resolution; no artificial original-rule labels.

[Source](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/use-standard-response-codes.ts) and [tests](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/test/rules/use-standard-response-codes.test.ts) were inspected. Recorded exhaustive suppression reconciliation remains at its documented 490-project scope. These are not freshly executed controls or full semantic acceptance.

## Gap analysis and decision

Original predicates are source-aligned and the Swagger baseline's valid keys are now recoverable. No confirmed production predicate defect follows from the available counts. Preserve the TypeSpec valid-group bound and the independently valid BillingBenefits source/Swagger violation without crediting an unrecovered TypeSpec event. Recover a per-event TypeSpec ledger before exact overlap/recall or filtered raw totals. Explicit PATCH policy is not approval to retire the original code check. Reviewers retain migration and policy decisions.
