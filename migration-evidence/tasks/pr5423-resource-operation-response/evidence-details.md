# Supporting evidence and recovery

## Assessment boundary

The fresh assessed production source is `f346acddba80a54b486c332b773fe76b53141b5a`, with actual core
`3afe635c987fb3eb88f004d1cc9f1eb51af41fbe`, tooling `402e3fb202e9a16f0a8c7dfc1b799098cfba879d`, and frozen specs `2cd3c5dd6d00a5f53214fe594afd2aef3f44d3f9`.
Both production code and canonical unit tests are committed together in `f346acddba80a54b486c332b773fe76b53141b5a`.

The shared Swagger identity remains `aceebb4ebf1ae78205105a94337046d18e583472bd1ebf782effca1e24a75995` and the ARM staging supplement
remains `e0a2c22b857b13fa8ccf318bff1c8a6beaf367e1a1210cbc71cf7161fd86d482`. Their 487-project population and original observations
were reused, not regenerated. Full integrity verification covers 93,496 retained dataset files.
[Baseline receipt](receipts/dec04-20261204-baseline.json).

The native run uses Node 26.13.0 and the frozen specs' pnpm 12.6.0 with the approved registry.
Candidate artifacts were built with its actual pinned core, packed as 18 archives, and source-attested.
Runtime entrypoints were checked against those archives in all fresh receipts.
[Plan](receipts/dec04-20261204-plan.json),
[archive lineage](receipts/dec04-20261204-artifacts.json),
[fresh run manifest](runs/20261204-f346acddb-native-resource-contract/manifest.json),
[full observed coverage](runs/20261204-f346acddb-native-resource-contract/coverage.json).

The comparison is source-program diagnostics versus retained latest-version Swagger, not universal
version-aligned equivalence. Compared against the previous candidate (`cf422a0013427e5c0b22832f83d034f00b705278`),
all 487 projects produced identical selected diagnostics (268 -> 268 configured, 261 -> 261 source) and zero ambient changes.

## Native policy and resolver boundary

Resolve once at global namespace exit in a single pass over `provider.resources`. For each non-internal
resolved resource occurrence, explicit read/create/update/list loops compare actual success bodies/items
with `resource.type`, and lifecycle PUT requests with that same resource (rejecting missing/void bodies
with `missingRequest` and non-single `multipart`/`Http.File` bodies with `requestMismatch`). Resource
occurrences are not collapsed by model. Request checks deduplicate operation/model pairs and canonical
response warnings deduplicate authored operations.

During the same pass, PUT operations from `lifecycle.createOrUpdate`, legacy `@put` `actions`, and
`provider.providerOperations` are collected into a deduplicated candidate map (excluding non-PUT buckets
`lists`, `read`/`update`/`delete`, and `associatedOperations`). After the resource loop, every collected PUT
operation that did not already fail canonical response validation has its body-bearing 200 and 201 payloads
checked for `CommonTypes.Resource` ancestry (`isAzureResource`) or `CustomAzureResource<true>`
(`getCustomResourceOptions?.isAzureResource === true`). Registration, virtual-resource declarations, and
custom-option presence alone do not qualify. No extensions are read and no emitted schema is simulated.

The prior marker-policy correction (adding one SQL finding and reclassifying eight previously accepted
marker-policy differences as `#5995` resolver omissions) remains documented in
[marker-analysis.md](marker-analysis.md). The historical 16-target resolver change remains documented
separately in [resolver-analysis.md](resolver-analysis.md); those older observations are not relabeled as this run.

## Exact correspondence and suppression

All four Swagger members retain exact invoking/reported documents, routes, JSON paths, and repeated
occurrences. Fresh source/selected-version graphs and selected/owning callbacks before suppression
establish correspondence. Message or route co-occurrence alone does not grant credit.

The fresh affected union contains 69 projects. Every inspected project's configured diagnostic set
matches its complete native-run receipt exactly. Historical operations remain retained where needed.
This is not exhaustive suppression-inclusive enumeration across every declaration in all 487 projects.
Distinct callbacks remain distinct; shared callbacks are counted once across member totals.

[Raw configured observations](observations.json), [instance correspondence](instance-correspondence.md),
[source/selected metadata](instance-inputs.json), [assessment](gap-assessment.json),
[scoped count components](diagnostic-count-components.json), [directional project differences](project-differences.md).

## Validation and CI

Final canonical tests pass 62/62 (4 invalid standalone positive cases removed, 2 non-single multipart/file
PUT request cases added, and `Widget` positive/bodyless tests moved onto `@armResourceCreateOrUpdate`).
Required builds, ordinary/type-aware lint, formatting, spelling, Chronus, whitespace, and actual authored
incorrect/correct snippets pass. The snippet receipt is one-time evidence, not continuous documentation testing.

All 45 selected injected controls (including `multipart-put-request-rejected` and `file-put-request-rejected`),
six metadata controls, two versioned controls, and 37 portable controls pass; six unrelated-migration
fixtures are non-applicable. The full native run succeeds 487/487 with no failed/unassessed projects.
Deterministic attribution/accounting tests pass 35/35.
[Complete validation](validation.json), [execution/source attestation](receipts/dec04-20261204-attestation.json).

External consumer CI is separate from this frozen comparison. Final source-head checks are recorded
after publication without awaiting pending CI. Historical companion CI is not a new-head pass.
The existing public/private suppression branches are not rebuilt in this cycle.

<a id="read-recount-and-regenerate"></a>

## Recovery and replay

[New immutable native evidence](dec04-validation-asset.json) retains untouched package archives,
all 487 raw native receipts, full 69-project metadata/callback graphs, controls, source/build hashes,
execution helpers, and the saved-analysis snapshot. Earlier assets remain unchanged.
Shared Swagger data and installed dependencies are not duplicated.

The baseline remains independently recoverable from metadata commit
`1c9d2b0e6a596754af1aa793b1906ff3c4ef2bd6` and its descriptor-bound immutable archive; frozen specs are
preserved at `msyyc/azure-rest-api-specs:2cd3c5dd6d00a5f53214fe594afd2aef3f44d3f9`.

Downloaded asset/index verification and deterministic reanalysis are recorded in
[recovery receipt](receipts/dec04-20261204-recovery.json). This is saved-input replay, not a second
whole-corpus run. The immutable snapshot necessarily predates its own download/recovery receipt;
the evidence branch retains that later verification. Analyzer-generated JSON preserves its
deterministic serialization so byte-level replay does not depend on a formatter.
Full regeneration uses the retained exact plan and artifact injection with source
scope, frozen-reference policy, all four Swagger selectors, the one TypeSpec rule, no filter/limit,
concurrency two, and the shared machine-wide corpus lock.
