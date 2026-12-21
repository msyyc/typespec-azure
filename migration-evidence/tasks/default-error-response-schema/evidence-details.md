# Standard-error repair: supporting evidence

## Assessment boundaries and member matrix

This is a follow-up repair of the merged ARM rule, not a second migration or promotion.
The responsibility remains one warning per offending exposed operation, with existing authored-source
deduplication and separate inherited-owner/operation identities. The error predicate, HEAD/template
guards, messages, severity, aliases/nullability and all/default activation policy are unchanged.

| Original rule                                                                                                                                                                                       | Actual upstream audience/selection                                                                                                                                                                                | TypeSpec check and diagnostic unit                                                             | Conclusion                                                                                                                                    |
| --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| [DefaultErrorResponseSchema](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/packages/rulesets/src/native/legacyRules/DefaultErrorResponseSchema.ts) | Native ARM registration R4007, error severity, individual merge state; existing `paths.*.*.responses.default`; schema and nested error/code/message property presence. No options or missing-default requirement. | Marked default payload must use the standard model; one operation warning, source mode.        | Observed 273/273 malformed contexts covered; stricter identity and HEAD/unmarked limits remain.                                               |
| [LroErrorContent](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/packages/rulesets/src/spectral/az-arm.ts)                                          | Production ARM Spectral rule, error severity, unresolved `paths`/`x-ms-paths`, true LRO flag, existing default/4xx/5xx `schema.$ref`; v2-or-later common-types reference regex.                                   | Marked non-HEAD payload policy; member profile selects source-LRO or exact saved LRO contexts. | 990/999 selected check contexts matched, nine unmarked explicit variants not covered. Reference and type-identity policies are not identical. |

The catalog's ARM eligibility is not used as a substitute for these registrations. No RPaaS or
data-plane inference is made. The TypeSpec rule is in ARM library `all` and remains disabled in
the Azure resource-manager preset. Full coverage explicitly enables the rule; default activation
is not assessed in that target-only run and is verified separately by actual injected controls.

## Validation and claim map

| Claim                                                           | Layer and evidence                                                                                                                                                                                                                                                                                                            |
| --------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Original failure and authored interface target                  | Existing canonical rule suite: five new definitions/six executions. On unchanged production, five violating executions failed with zero retained warnings; standard control passed.                                                                                                                                           |
| Independent inherited owners and declaration order              | Two malformed owner interfaces produce two exact-target warnings; mixed valid/invalid owners in both orders retain only the invalid warning.                                                                                                                                                                                  |
| Missing marked error and unchanged project-source deduplication | Compiler-valid unmarked inherited response reports the existing missing-error message; existing shared project template test still reports once, now with exact typed target.                                                                                                                                                 |
| Real registered target/suppression interaction                  | Existing `test/linter.test.ts` family adds three profiles: explicit enabled1, disabled0, authored-interface-suppressed0.                                                                                                                                                                                                      |
| Package and source correctness                                  | Full ARM package: 107 files / 1,482 tests; focused final source: 63 tests; dependency closure build, package/root lint, explicit-path formatting, Chronus verify/status and diff hygiene passed.                                                                                                                              |
| Actual shipped packages                                         | Fifteen exact tarballs, all 3,002 non-manifest payload files verified against prepared build outputs and installed controls; both source ZIPs match every Git blob and reconstruct source trees.                                                                                                                              |
| Artifact and member semantics                                   | Nineteen selected-rule injected cases include independent owners, standard control, both error messages, suppression, default/all, structural branches, HEAD/unmarked limits, and Default-only/LRO-only/both/neither distinctions; 41 portable cases pass, six unrelated unregistered-rule cases are explicitly inapplicable. |
| Published examples                                              | Actual final authored snippets compiled with explicit activation: primary ARM-template incorrect/correct1/0 and provider-interface incorrect/correct1/0. One-time receipt, not continuous documentation testing.                                                                                                              |
| Fresh full population                                           | 490/490 current source compilations succeeded, suppression captured across490; exact body/operation/owner attribution additionally captured for all145 observation-bearing projects.                                                                                                                                          |

All ordinary/hook timeouts remain checked-in defaults. An initial root-lint missing `vite/client`
dependency was restored through a frozen scripts-disabled install of only the missing playground layer;
the original required root lint then passed. No website build or current consumer validation is claimed.
Detailed publication/recovery/A/B status is in [validation](runs/issue-6446-20261221/validation.json).

## Inherited provider repair

The first current real-spec finding is at WorkBookOperations `main.tsp:43:11`.
Its operation declaration is library-owned; its actual owning interface is project-owned.
The captured callback is associated with that exact operation, not guessed from a message or name.

```typespec
interface Operations
  extends Azure.ResourceManager.Legacy.Operations<OperationListResult, ErrorResponse> {}
```

The supplied project error is marked `@error` and has top-level code/message rather than nested error:

```typespec
#suppress "@azure-tools/typespec-client-generator-core/csharp-model-suffix" "Name kept for backward compatibility"
@error
model ErrorResponse {
  /**
   * Error code.
   */
  code?: string;

  /**
   * Error message indicating why the operation failed.
   */
  message?: string;
}
```

The saved default points to `#/definitions/ErrorResponse`; property inspection finds no outer `error`.
The Swagger linter reports one finding and the current TypeSpec linter reports one payload warning
at the authored interface. Exact multiset comparison with the retained historical 490-project receipts
finds **42 added / 0 removed** warnings. Current owner/payload evidence separates five structural
repairs from 37 previously unretained standard-model warnings. This is not a predicted +5 adjustment.

## Matched check multiplicity

Keep raw observations, exact input/source attribution, grouped check keys and warning identities separate.
The group has 4,931 raw matched observations in 1,263 member/status contexts, associated with 1,199
distinct TypeSpec warnings. The 3,668 repeated observations, 65 cross-member shared warnings and
one extra authored warning account for the difference; no distinct raw check is deleted.
Network's structural-default example retains 528 raw findings across39 path/method contexts.
Input-fallback records remain ambiguous about exact originating files.

The [investigation summary](runs/issue-6446-20261221/investigation-summary.json) and complete retained
correspondence keep the member association and the one extra source multiplicity explicit.

## Standard-model identity

A custom marked default can contain `error.code` and `error.message` and pass the structural Swagger
check while violating TypeSpec's already-existing standard-model requirement. Current saved-schema
inspection verifies 4,268 exact-path property-presence-valid counterparts; 17 additional counterparts
are recovered through source-backed literal representations, giving4,285 for the default member.
For the combined mapping, 3,359 such warnings have no selected Swagger finding from either member.
Covered warnings are not reclassified as equivalent defects.

Network's authored `ApplicationGateways.get` uses `ArmResourceRead<ApplicationGateway, Error = CloudError>`.
Its saved response uses `./common.json#/definitions/CloudError`, whose nested code/message fields exist;
the captured body is `Common.CloudError`, not the standard model. The action is to retain the standard
model requirement, not automatically change an existing API's wire contract or create a competing rule.

## Source population

The same frozen source facts were checked against current declaration identities, source SHA-256,
HTTP path/verb and current unprojected service-graph membership for all130 previously unmatched
default diagnostics. Reanalysis establishes67 unavailable-version declarations,46 SDK overrides
and17 explicit path representations. This reuses verified source annotations, not historical TypeSpec counts.
The combined profile adds one explicit-only SDK override, giving47 source-only SDK findings.
All47 SDK and67 unavailable declarations remain in reported scoped totals.

For example, Advisor's `ResourceRecommendationBases.patch` is added in a preview version and removed
before the selected `2026-10-01` snapshot. Its source diagnostic remains observable while no latest
Swagger operation exists. The source availability evidence is not a projected reevaluation of every predicate.

For Resources `moveResources` and `validateMoveResources`, actual
`Legacy.renamePathParameter("resourceGroupName", "sourceResourceGroupName")` annotations explain two
otherwise unmatched LRO paths. Case, parameter names and literal source evidence are preserved;
no case-folding or fuzzy operation-name normalization is used.

## Unmarked explicit payloads

All nine unmatched LRO checks are unmarked response variants: eight400 validation-result payloads
in deployments/deploymentStacks and one404 IoTHub wrapper. A warning for a different marked default
on the same operation is not credited as coverage of these checks.

```typespec

  /** Runs preflight validation on the Deployment stack template at the specified scope to verify its acceptance to Azure Resource Manager. */
  #suppress "@azure-tools/typespec-azure-resource-manager/arm-post-operation-response-codes" "Back compat. There's a 400 response for validation failures."
  @added(Versions.v2024_03_01)
  @action("validate")
  validateStack is Extension.ActionAsync<
    Scope,
    DeploymentStack,
    DeploymentStack,
    DeploymentStackValidateResult,
    OverrideResourceName = ResourceName,
    Error =
      | ErrorResponse
      | ValidationBadRequestResponse<DeploymentStackValidateResult>
  >;
```

`ValidationBadRequestResponse<TBody>` spreads `BadRequestResponse` and adds `@bodyRoot`, but has no
`@error` marker. The saved400 response references `#/definitions/DeploymentStackValidateResult`.
The standard marked default is compliant, so TypeSpec emits no selected warning for deploymentStacks.
The Swagger linter reports three400 occurrences there. This is the sole Swagger-only project,
not an unexplained compiler failure or a repaired target-location issue.

**Coverage status:** original unmarked-payload scope remains missing.
**Decision:** retain the approved marked-error policy for this ownership repair; guideline owners
must decide any future broader policy or retirement. Do not silently add `@error` to compatibility
validation results, which can change SDK exception behavior.

## Bodyless errors and LRO metadata

BillingBenefits supplies a marked bodyless404 response:

```typespec
/**
 * ARM not found response
 */
#suppress "@azure-tools/typespec-client-generator-core/csharp-model-suffix" "Name kept for backward compatibility"
@error
model ArmNotFoundResponse {
  ...Response<404>;
}
```

Its saved404 has no `schema.$ref`, so the reference selector skips it; TypeSpec still warns.
ContainerApps has the analogous marked bodyless400 case. A separate Web SDK override has a bodyless429
but is classified as source-only rather than an emitted-body counterpart.

Four other LRO-member-only warnings have source LRO metadata but no true LRO flag in saved output:
BotService's result GET, Web's result GET, and two Network service-gateway helper operations.
The exact saved flags/responses and current payload facts are retained individually.
This is an explicit comparison-profile/runtime boundary, not a claim of identical emission.

## Reproducibility and review boundaries

The [asset manifest](runs/issue-6446-20261221/assets.json) separates reading saved evidence, dependency-free reanalysis,
and regenerating the frozen comparison. Candidate/source archives, package proof, all490 raw receipts,
145 current metadata captures, selected Swagger shards and semantic controls are retained with byte hashes.
The shared Swagger archive is reused by its original immutable reference, not duplicated or regenerated.

Reanalysis recomputes scoped counts from captured response facts and original shards.
It does not rerun TypeSpec, either Swagger linter, emission, or an equivalence decision.
Full regeneration requires the recorded specs preservation ref, exact tarballs, Node/pnpm versions
and pinned tooling; integration's incidental transitive dependencies are not claimed fully frozen.
Fresh recovery, final native commit equality and separate A/B review status must be read from
[validation](runs/issue-6446-20261221/validation.json), not inferred from passing local controls.
