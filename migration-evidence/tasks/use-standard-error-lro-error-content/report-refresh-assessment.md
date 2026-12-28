# Re-scoped frozen LRO assessment

The authoritative capture is the repaired standard-error group's source `c162e34ba4f2f9550a4c0c9dbd213bd96194b264`, not the old standalone source. The [full frozen member note](https://github.com/msyyc/typespec-azure/blob/abf74590dc1c136a847994c0874c1c169310f7a9/migration-evidence/tasks/default-error-response-schema/members/LroErrorContent/migration.md), [predicate/source examples](https://github.com/msyyc/typespec-azure/blob/abf74590dc1c136a847994c0874c1c169310f7a9/migration-evidence/tasks/default-error-response-schema/evidence-details.md), [exact raw asset hashes](https://github.com/msyyc/typespec-azure/blob/abf74590dc1c136a847994c0874c1c169310f7a9/migration-evidence/tasks/default-error-response-schema/runs/issue-6446-20261221/assets.json) and [complete differing-project ledger](https://github.com/msyyc/typespec-azure/blob/abf74590dc1c136a847994c0874c1c169310f7a9/migration-evidence/tasks/default-error-response-schema/runs/issue-6446-20261221/difference-groups.md) retain immutable evidence. No raw archive is republished here.

## Difference-group summary

| Group                                        | Swagger raw / contexts | TypeSpec raw | Coverage status and cause                                                                 | Analysis and proposed action                                                                           |
| -------------------------------------------- | ---------------------: | -----------: | ----------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------ |
| Repeated matched LRO-reference contexts      |             4169 / 990 |          991 | Same affected marked payloads; 3,179 repeated observations and one extra authored warning | Preserve exact context/member/warning endpoints; no count-driven code change.                          |
| Unmarked explicit 400/404 payloads           |                  9 / 9 |            0 | Missing marked-error scope                                                                | Keep nine required-check gaps visible; guideline owners decide expansion, with compatibility controls. |
| Removed-version source declarations          |                  0 / 0 |           19 | Latest-emitted population boundary                                                        | Preserve source checks, not new baseline matches.                                                      |
| SDK-only source declarations                 |                  0 / 0 |            4 | Source/HTTP-emission population boundary                                                  | Do not infer Swagger coverage from SDK metadata.                                                       |
| Marked bodyless errors                       |                  0 / 0 |            2 | TypeSpec requires standard body; Swagger reference selector does not visit these          | Retain existing requirement, not another overlapping owner.                                            |
| Source LRO metadata versus emitted true flag |                  0 / 0 |            4 | Runtime/profile boundary                                                                  | Preserve exact recorded flags and source facts; no emission-equivalence claim.                         |

Signed sum: `4169 - 991 + 9 - 19 - 4 - 2 - 4 = 3158`. Complete per-project ledger preserves positive 3,184 and negative 26 differences.

## Unmarked explicit payloads

The exact [nine captured source/response records](https://github.com/msyyc/typespec-azure/blob/abf74590dc1c136a847994c0874c1c169310f7a9/migration-evidence/tasks/default-error-response-schema/runs/issue-6446-20261221/unmarked-explicit-gaps.json) contain eight validation-result 400 contexts and one IoTHub 404 wrapper. A standard marked default on the same operation is not the same check.

Representative deploymentStacks source supplies:

```typespec
Error =
  | ErrorResponse
  | ValidationBadRequestResponse<DeploymentStackValidateResult>
```

The actual `ValidationBadRequestResponse<TBody>` spreads `BadRequestResponse` and uses `@bodyRoot`, with no `@error`. Its emitted 400 refers to `#/definitions/DeploymentStackValidateResult`. Swagger reports three such 400 occurrences in deploymentStacks; TypeSpec emits no selected warning there. [Full verified excerpt and schema context](https://github.com/msyyc/typespec-azure/blob/abf74590dc1c136a847994c0874c1c169310f7a9/migration-evidence/tasks/default-error-response-schema/evidence-details.md#unmarked-explicit-payloads).

**Gap analysis and decision:** coverage is missing for this original unmarked branch. The cause is the owning rule's marked-variant filter, not the inherited target repair. A prospective change belongs in `use-standard-error.ts` and needs a violating unmarked explicit 400/404 control plus a compliant marked standard payload and compatibility test for SDK error behavior. No change or policy retirement is authorized by this report.

## Bodyless errors

BillingBenefits authors:

```typespec
@error
model ArmNotFoundResponse {
  ...Response<404>;
}
```

The emitted 404 has no `schema.$ref`; Swagger therefore does not select it. TypeSpec has a real marked bodyless-error warning. ContainerApps has the analogous 400 case. [Verified original example](https://github.com/msyyc/typespec-azure/blob/abf74590dc1c136a847994c0874c1c169310f7a9/migration-evidence/tasks/default-error-response-schema/evidence-details.md#bodyless-errors-and-lro-metadata).

**Gap analysis and decision:** these are two valid additional TypeSpec body-policy findings, not false positives or Swagger recall gains. Retain existing ownership.

## Remaining semantic limits

The inherited-provider target repair has actual retained multiset evidence and discriminating controls; [the exact example](https://github.com/msyyc/typespec-azure/blob/abf74590dc1c136a847994c0874c1c169310f7a9/migration-evidence/tasks/default-error-response-schema/evidence-details.md#inherited-provider-repair) explains the historical [Azure/typespec-azure#6446](https://github.com/Azure/typespec-azure/issues/6446) gap. This does not settle HEAD, unmarked responses, v2+ common-types references or source/latest-version differences. The 990 matched contexts support scoped correspondence, not full functional equivalence. Reviewers retain acceptance and policy decisions.
