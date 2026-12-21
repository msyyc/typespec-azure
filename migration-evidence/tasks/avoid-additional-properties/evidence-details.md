# AvoidAdditionalProperties supporting evidence

This completed assessment is preserved by [E1 `9add5707a63e`](https://github.com/msyyc/typespec-azure/blob/9add5707a63e55630509e05a5be53f6a03413d7d/migration-evidence/tasks/avoid-additional-properties/migration.md) and its immutable E1-anchored release. Final source `5afcb971e768ad8e5fc5dd5e4b91530a73412fa2` matches the assessed tree/content. Actual fresh remote read/download/hash/reanalysis and exact cleanup passed; this document proposes only recovery/publication metadata updates, not new linter execution. C1 is fully run/recovered but A round 1 recommends changes; local fixer assessment is pending and no future source is assessed here.

## Differing project groups

The following is a configured rule-ID audit, **not** the original-policy scorecard. TypeSpec totals include every configured and captured suppressed warning, including confirmed unrelated policy checks. Same-check subsets are identified separately in the [per-diagnostic ledger](evidence-data/scoped-accounting.json). Matching projects are preserved in the [complete 490-project inventory](evidence-data/projects.json), rather than included as difference groups.

| Differing group | Swagger raw | TypeSpec unfiltered | Signed difference | Same-check assessment / proposed action |
| --- | ---: | ---: | ---: | --- |
| [SQL](#multi-file-attribution-limit) | 341 | 26 | +315 | Exact correspondence remains unassessed; retain input-fallback and multiplicity limits, not an invented normalization. |
| [Network](#multi-file-attribution-limit) | 94 | 30 | +64 | Same attribution limit; source arrays are now diagnosed, but exact emitted occurrence/source pairing is not established. |
| [DeviceRegistry](#deviceregistry) | 31 | 28 | +3 | 26 original-check findings plus two unrelated findings; original-policy difference is +5. No further missing authored dictionary check was identified in the independent investigation. |
| [SecurityInsights](#selector-collision) | 35 | 33 | +2 | Two extra Swagger parent-map selector hits; propose not duplicating them in TypeSpec. This is not an approved retirement decision. |
| [HCP OpenShift](#patch-multiplicity) | 4 | 2 | +2 | Normal/Update multiplicity for two authored operator dictionaries; no additional source warning proposed. |
| [BatchPricings](#external-reference) | 2 | 1 | +1 | Original-check TypeSpec count is zero; its unrelated `tags` warning is excluded. External-file coverage must not be credited by project overlap. |
| [All 212 TypeSpec-higher projects](#source-scope-and-unattributed-findings) | 766 | 1,582 | -816 | Original-policy subset remains unassessed; source/version policy and exact-name exceptions are investigated, not blanket exclusions. |

This accounts for all **218 differing projects**, in both directions. The [complete difference index](evidence-data/differing-projects.md) retains each project's configured/suppressed components, signed/absolute/relative gap and unresolved same-check status. Every target remains available in the source-excerpt and scope ledgers; no unmatched warning is silently dropped.

## Unfiltered count accounting

| Unit | Swagger linter | TypeSpec linter |
| --- | ---: | ---: |
| Individual configured observations, before adding captured suppressions | 1,535 | 131 |
| Captured suppressed observations | Not separately applicable to this pinned Swagger policy | 1,833 |
| Unfiltered diagnostic total | 1,535 | 1,964 |
| Conservative file-independent/source-location summary | 1,121 | 1,865 |
| Affected projects | 275 | 374 |

Distinct Swagger occurrence locations number 1,508, not 1,535; these are a location summary and do not remove the other 27 diagnostic occurrences. Likewise 1,865 TypeSpec locations do not replace 1,964 diagnostics. Distinct checks/semantic targets can share locations.

The 272 equal-count projects contribute `262 - 262 = 0`. The six Swagger-higher projects contribute `507 - 120 = +387`; the 212 TypeSpec-higher projects contribute `766 - 1,582 = -816`. Therefore:

`1,535 - 1,964 = (507 - 120) + (262 - 262) + (766 - 1,582) = +387 - 816 = -429`.

The total absolute project gap is `387 + 816 = 1,203`; opposite gaps are not canceled as evidence of correspondence. The full source-mode project-set overlap is `275`, with zero Swagger-only and 99 TypeSpec-only projects. BatchPricings demonstrates why that overlap cannot establish matching-check recall.

The original-policy ledger currently retains **62 included**, **3 excluded**, and **1,899 unassessed** TypeSpec observations. Included capture is `1 configured + 61 suppressed`; excluded capture is `3 suppressed`; unassessed capture is `130 configured + 1,769 suppressed`. This is a fully enumerated scope-accounting limit, not a claim that only 62 original-policy findings exist.

All 490 worker reconciliations have zero unmatched configured findings. Target-only execution assesses the selected rule; per-project default activation is not assessed and is covered separately by injected configured controls.

## Assessed inputs and history

| Identity | Value / scope |
| --- | --- |
| Mapping | `AvoidAdditionalProperties` → `@azure-tools/typespec-azure-resource-manager/arm-no-record` |
| Candidate source tree | `c8d430676400243bc9c7c141b1a3b407bc039ed4`; committed source [`5afcb971e768`](https://github.com/Azure/typespec-azure/commit/5afcb971e768ad8e5fc5dd5e4b91530a73412fa2) |
| Rule TypeScript SHA-256 | `6d838c5f493f1a0433b1ef451522d193abaa9557100108ec31fb0af5c507d7c2` |
| Loaded rule JavaScript SHA-256 | `a2d2132c38c3ff4841cbd081109a73dbb8065f127ba8f2549a669c86b9f7136f` |
| Candidate compiler / core | `1.19.0` / `b2a2faf41ffed43c2cb790c14691709c2b090c2a` |
| Candidate artifacts | 20 tarballs; 19 unchanged subtree/payload reuses, only ARM rebuilt; source-to-payload receipt remains required |
| Frozen specs | `Azure/azure-rest-api-specs` at `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc` |
| Source preservation | `msyyc/azure-rest-api-specs:evidence/shared-swagger-baseline-20261117-source` at the same SHA |
| Shared Swagger baseline | `swagger-arm-20261117-6eeeaa99` |
| Descriptor metadata commit | `2c35e1f6a7139768b03234983ad201d8fefa4d0b` |
| Baseline identity | `7eebd1aed4f40d8305c29be3ecbf6b4ee4585db2f4b3b1b4fe5c800fac7583d8` |
| Policy | `frozen-reference`; retained latest-emitted API-version Swagger versus unprojected TypeSpec `source` mode |
| Execution | `target-only`, suppression capture enabled, concurrency 4, native-stage budget 7,200 seconds excluding baseline preparation/post-I/O |
| Native PR/base | [Azure/typespec-azure#6460](https://github.com/Azure/typespec-azure/pull/6460), user-required `release/december-2026` |

The older baseline producer and candidate compiler/library closure differ. Frozen-reference reuse assumes backward compatibility; it neither proves identical Swagger emission nor relabels old Swagger as candidate output.

Historical observations remain distinct:

- The existing `batch-20261215` committed run contains 1,535 Swagger and 1,755 unfiltered TypeSpec findings on the older compiler/source closure. The old report also had inconsistent project-count prose; its immutable [historical note](https://github.com/msyyc/typespec-azure/blob/062d03512b89851055284df9727acc3e7e6f60a7/migration-evidence/tasks/avoid-additional-properties/migration.md) and underlying run files must be retained, not treated as this source assessment.
- `full-native-001` assessed snapshot `64d4989436ccf90466dbb6031e02e46a5016d7e8`: 490 completed projects; `127 + 1,833 = 1,960` TypeSpec findings; 274 overlaps, one Swagger-only Chaos project; directional excesses `+388/-813`. It exposed the remaining resource-template body bug and does not validate the repaired source.
- Completed `full-native-002` workers contain four additional configured findings, one each in ApiManagement `ContentItemContract`, Chaos `Target`, DataFactory `GlobalParameterResource`, and IoTHub `EventHubConsumerGroupInfo`. All four are project resource models supplying a dictionary through `ProxyResource<...>`. The [actual additions](evidence-data/new-findings-versus-001.json) retain exact source and capture identities.

The legacy broad gist/category report is not the population baseline for this repair. No new claim is inferred from its migration-disposition categories or its aggregate population; the historical per-rule coverage and the frozen shared baseline supply this assessment's observations.

## Original and TypeSpec check contracts

The installed `@microsoft.azure/openapi-validator-rulesets` `2.2.6` `dist/spectral/az-arm.js:255-267` was read directly and agrees with [upstream pinned implementation](https://github.com/Azure/azure-openapi-validator/blob/55717c46eebaa1e25b403510c9f131f3aaa395e9/packages/rulesets/src/spectral/az-arm.ts#L304-L321):

```text
given: $.definitions..[?(@property !== 'tags' && @property !== 'delegatedResources' && @property !== 'userAssignedIdentities' && @ && @.additionalProperties)]
resolved: false
formats: OAS2
then: falsy
```

The predicate selects truthy `additionalProperties`, including `{}`; `false` is not selected. Exact case-sensitive immediate keys are exempt anywhere under `definitions`; their whole descendant subtrees are not exempt. Thus a dictionary at `tags.nonTags` may still be selected.

The assessed TypeSpec source `packages/typespec-azure-resource-manager/src/rules/arm-no-record.ts` was read directly with its tests:

- `containsRecord` uses standard/compiler type identity, anonymous unions and array element types; ordinary named models own their findings rather than repeating them at every use.
- `checkModel` walks model-is/spread source models, retains named owners and dictionary-spread diagnostics, and limits the resource fallback to a project ARM resource with library-located `properties` and a dictionary type.
- Operation returns, model properties/parameters, named union variants, model-is/base sources and dictionary spreads retain their actual message families.
- Library-managed tags/identity remain compliant controls, but no blanket name exemption for authored `tags`, `delegatedResources` or `userAssignedIdentities` is introduced.

This explains policy differences; it is not a full Swagger-equivalence claim or approval to retire external-schema behavior.

## Repaired dictionary shapes

These are actual pinned excerpts and retained schema fragments, not invented examples. [Code-backed witness records](evidence-data/code-backed-witnesses.json) retain source hashes, lines and exact selected schema paths. Routine matching controls belong in the test inventory, not difference totals.

### Dictionary spread

- **Classification/status:** formerly missing TypeSpec authored shape; repaired in controls and captured worker observations.
- **Project/source:** `Microsoft.AzureDataTransfer/AzureDataTransfer`, `models.tsp:868-869`.

```typespec
model InternalMetadataProperties {
  ...Record<unknown>;
```

The retained `definitions.InternalMetadataProperties` schema has truthy `additionalProperties: {}`. The historical zero-warning project had three Swagger findings; current workers capture three TypeSpec findings. This is observed shape coverage, not an inference that arbitrary equal totals are paired defects.

### Nullable and array-wrapped dictionaries

`Microsoft.KubernetesConfiguration/extensions/models.tsp:160` contains:

```typespec
configurationSettings?: Record<string> | null;
```

It already had an authored `arm-no-record` suppression; the old implementation never produced the corresponding warning. Current workers capture six suppressed dictionary findings in this project. Saved schema paths include the dictionary `configurationSettings` nodes.

`Microsoft.Advisor/Advisor/models.tsp:734-736` contains:

```typespec
@identifiers(#[])
actions?: Record<unknown>[];
```

The retained `RecommendationProperties.properties.actions.items` node is an object with `additionalProperties`. The current worker records the array-target dictionary warning. No property-name-only pairing is used to generalize this example to all source/emission instances.

**Coverage status:** the formerly missing spread/anonymous-union/array families have violating and compliant executed controls plus these real-source witnesses. **Analysis/proposed action:** retain the focused repair and canonical regressions; no count-equalization edit is proposed. All nine historically zero-warning projects now have captured findings, including the Chaos witness below; these project observations do not establish exhaustive defect correspondence.

## Resource-properties fallback

- **Classification/status:** missing authored resource-body dictionary in the first candidate; repaired in controls and captured workers.
- **Project/API/source:** `Microsoft.Chaos/Chaos`, `2026-11-01`, `target.models.tsp:20`.

```typespec
model Target is Azure.ResourceManager.ProxyResource<Record<unknown>, false> {
```

Retained `definitions.Target.properties.properties` excerpt:

```json
{
  "type": "object",
  "additionalProperties": {},
  "description": "The properties of the target resource.",
  "x-ms-client-flatten": true
}
```

| Engine | Observed result |
| --- | --- |
| Swagger linter | One dictionary diagnostic. |
| First TypeSpec candidate | Zero; the project resource's dictionary type retained the library field's location. |
| Current completed worker | One configured finding on authored `Target`; no suppression is fabricated. |

**Coverage status:** this resource-body surface is covered by the narrow fallback. **Analysis/proposed action:** retain project/resource/location restrictions and controls for Proxy/Tracked resource arguments, defined properties, named ownership, copies, independent resources, suppression and configured activation. Do not traverse or diagnose all library properties globally. The other three added real findings retain their exact dictionary resource argument in source; generic source traversal is independently reviewed and tested.

## DeviceRegistry

- **Classification/status:** count-only source/update/copy multiplicity; no further missing authored dictionary check found in the independent investigation.
- **Project/API:** `Microsoft.DeviceRegistry/DeviceRegistry`, `2026-11-02-preview`.

`common/deviceAttributeTypes.tsp:111`:

```typespec
compatibilityProperties?: Record<string>;
```

Retained `definitions.AgentInfo.properties.compatibilityProperties` excerpt:

```json
{
  "type": "object",
  "additionalProperties": { "type": "string" },
  "description": "Properties used to determine compatibility with available updates."
}
```

The investigated 21 dictionary sites produce **31** Swagger diagnostics: 21 authored sites plus ten Update occurrences. TypeSpec workers capture **26** original-check warnings: 21 source sites plus five copied-source warnings. The five repeated source locations are `assets.tsp:99`, `properties/ns_assetProperties.tsp:78`, `properties/ns_deviceProperties.tsp:53`, `properties/ns_discoveredAssetsProperties.tsp:70`, and `properties/ns_discoveredDeviceProperties.tsp:40`. They are preserved as distinct diagnostics, not deduplicated because locations agree.

Two additional captured `tags` findings are outside this original comparison: `SchemaProperties.tags` is immediate-key exempt, while the removed `PolicyUpdate.tags` declaration is absent from retained Swagger. Hence original-policy difference `31 - 26 = +5`; configured audit difference `31 - (26 + 2) = +3`. **Analysis/proposed action:** preserve source/update/copy units, keep all observations, and do not add a check to equalize raw totals.

## Selector collision

- **Classification/status:** Swagger selector artifact; proposed non-duplication, not an approved rule retirement.
- **Project/API/source:** `Microsoft.SecurityInsights/SecurityInsights`, `2025-10-01-preview`, `models.tsp:7147,7180`.

```typespec
additionalProperties?: Record<string> | null;
```

The actual `RecommendationProperties` and `RecommendedSuggestion` schemas each contain a properties-map key literally named `additionalProperties`, whose schema itself contains truthy `additionalProperties`. The saved paths include both:

```text
definitions.RecommendationProperties.properties
definitions.RecommendationProperties.properties.additionalProperties
definitions.RecommendedSuggestion.properties
definitions.RecommendedSuggestion.properties.additionalProperties
```

The recursive predicate therefore selects the two containing maps as well as the two dictionary schemas. Current workers capture 33 suppressed dictionary findings; Swagger reports 35, with the two extra map hits. **Coverage status:** authored dictionary checks are observed; parent-map duplication is not an additional authored defect. **Analysis/proposed action:** do not manufacture a duplicate TypeSpec warning for these selector hits; reviewers retain the policy decision.

## PATCH multiplicity

- **Classification/status:** count-only normal/Update schema emission; no additional source check proposed.
- **Project/API/source:** `Microsoft.RedHatOpenShift/hcpopenshiftclusters`, `2026-10-01`, `hcpCluster-models.tsp:576,583`.

```typespec
controlPlaneOperators: Record<UserAssignedIdentityResourceId>;
```

```typespec
dataPlaneOperators: Record<UserAssignedIdentityResourceId>;
```

Both use `@visibility(Lifecycle.Read, Lifecycle.Create, Lifecycle.Update)`. Retained `UserAssignedIdentitiesProfile` and `UserAssignedIdentitiesProfileUpdate` each contain both dictionary properties with `additionalProperties: {"$ref":"#/definitions/UserAssignedIdentityResourceId"}`.

| Engine | Observed result |
| --- | --- |
| Swagger linter | Four diagnostics: two fields in normal plus Update schemas. |
| TypeSpec linter | Two captured suppressed diagnostics on the authored fields. |

**Coverage status:** both authored operator dictionary checks are observed. **Analysis/proposed action:** retain `4 - 2 = +2` as emission multiplicity; no additional TypeSpec diagnostic is required solely for the standard PATCH-generated schemas.

## External reference

- **Classification/status:** external Swagger findings without an authored dictionary counterpart; original-check coverage is not demonstrated.
- **Project/API/source:** `Microsoft.Security/Security/BatchPricingsAPI`, `2026-07-01`, `models.tsp:18-19`.

```typespec
@useRef("./pricings.json#/definitions/PricingProperties")
model PricingPropertiesReference {}
```

The retained referenced `pricings.json` contains `Extension.additionalExtensionProperties`:

```json
{
  "type": "object",
  "additionalProperties": {},
  "description": "Property values associated with the extension."
}
```

| Engine | Observed result |
| --- | --- |
| Swagger linter | Two occurrences of this external dictionary. |
| TypeSpec linter for the same check | Zero: the authored placeholder has no dictionary field. |
| Separate captured TypeSpec finding | One suppressed `Security/Common/main.tsp:319` `tags` warning; unrelated and excluded. |

**Coverage status:** not demonstrated by the empty placeholder; project overlap receives no original-check coverage credit. **Analysis/proposed action:** retain external-file findings and this attribution limit. There is no evidence for adding JSON/reference parsing to the TypeSpec production rule. Any narrower policy or separate external-schema responsibility requires reviewer ownership/approval, not automatic retirement.

## Multi-file attribution limit

- **Classification/status:** observed repeated input occurrences with unresolved exact source correspondence.
- **Projects/API:** SQL `2026-08-01-preview`; Network `2026-03-01`.

SQL has **341** raw observations across **111** recorded input files and **11** file-independent paths; 330 observations have `sourceAttribution: input-fallback`. For example:

```typespec
results: Record<string[][]>;
```

This is actual SQL source at `models.tsp:6753` (also another independently located target at `:6781`), not an asserted unique source pairing for all occurrences of `DatabaseSqlVulnerabilityAssessmentBaselineSetProperties.results`. Its retained schema describes an object whose additional values are arrays of string arrays.

Network has **94** observations across **11** recorded input files and **11** file-independent paths; 83 observations use input-fallback attribution. Its source at `models.tsp:19444` contains:

```typespec
context?: Record<string>[];
```

Retained `ConnectivityIssue.properties.context.items` contains `{"type":"object","additionalProperties":{"type":"string"}}`; that path occurs 16 times in observations. Current TypeSpec workers capture 26 SQL and 30 Network unfiltered warnings.

**Coverage status:** dictionary predicates and repeated emitted occurrences are observed, but exact source-to-each-input correspondence remains unassessed. **Analysis/proposed action:** preserve all `+315`/`+64` configured project gaps and fallback identities. Neither the repeated property names nor the 11-path summaries prove that all occurrences are equivalent defects. No universal deduplication or count-equalization fix is proposed.

## Immediate-name exemption

- **Classification/status:** stricter TypeSpec authored-name policy; original-check attribution must not be inferred wholesale.
- **Project/source:** `Microsoft.KeyVault/KeyVault/models.tsp:1673`.

```typespec
tags?: Record<string>;
```

Retained schemas include `tags` nodes with `additionalProperties: {"type":"string"}`; the Swagger selector excludes the immediate `tags` node. The TypeSpec worker records this authored dictionary warning under its existing rule policy. This is not original Swagger check coverage merely because both rules are mapped.

**Coverage status:** actual policy difference, with no blanket authored-name exemption added. **Analysis/proposed action:** retain TypeSpec policy and ledger evidence; do not automatically classify every source line named `tags` as an excluded emitted node without checking the source/version/encoding relationship. The exact case-sensitive exemption does not exempt deeper descendants such as `tags.nonTags`.

## Source scope and unattributed findings

All **99 TypeSpec-only projects**, totaling **230** captured diagnostics, are retained in the population/source ledgers. Their source-line syntax hints are 180 `tags`, 27 `userAssignedIdentities`, and 23 other targets. These hints are not a correspondence algorithm or a blanket exclusion ledger. The saved wire enumeration found no eligible dictionary nodes for these projects, but wire-node enumeration does not pair source findings to Swagger diagnostics.

Representative actual source/version gap:

```typespec
@removed(Versions.v2025_06_01)
@summary("The user-specified tags associated with the pool.")
resourceTags?: Record<string>;
```

This is `Microsoft.Batch/Batch/models.tsp:2248-2250`. The unprojected TypeSpec program retains the declaration; the latest retained Swagger comparison has no corresponding `resourceTags` dictionary node. The version decorator, rather than a fabricated emitted schema excerpt, is the evidence for why this source needs version-scope treatment.

Other non-name-hint findings include shared `Insights/Common/main.tsp` dictionaries imported by several programs, Migrate Waves common models, a named HealthBot identity dictionary, an Edge type-changed property, Relay source flattening, SecurityConnectorsDevOps source models and StorageMover's `ArbitraryProperties`. Their exact source snippets remain available for every observation. Same-project zero Swagger observations are real configured results, not inferred compilation failures.

**Coverage status:** source-policy reach is observed; full original-policy warning attribution remains unassessed. **Analysis/proposed action:** preserve all 1,899 unknown-scope findings, their opposing differences and recorded source/version evidence. Do not label all unmatched findings defects, compliant behavior, approved retirement or out of scope. Missing exact attribution does not by itself justify a production edit or another corpus run.

## Validation and test mapping

The following are coordinator-confirmed results at the assessed source content; public raw/sanitized receipts must be bound before publication. These are not claims about later PR CI or consumer repositories.

| Gate | Actual result / scope |
| --- | --- |
| Owning package | All 1,504 tests passed in the authorized final rerun, including 40 target-rule cases, at the original 10-second test/hook limits and `--maxWorkers=1`. |
| Original required failure | Earlier run had 1,503 passes and one unchanged `no-unsafe-patch-body-properties` beforeEach hook timeout. Preserve the failure; no environmental cause is established. |
| Explicitly authorized diagnostic | Measured maximum hook 6,057 ms; no hook increase was justified. The ignored compiler testing probe was restored byte-exact. |
| Injected final controls | 22 actual cases passed, preserving configured/suppressed counts and installed rule JavaScript hash. |
| Portable controls | 41 passed; six predeclared resource-group-framework nonapplicable fixtures are excluded, not credited as passes. |
| Other package gates | ARM build, root lint/format, eight actual documentation examples, 33 ruleset tests and Chronus passed. |
| Independent local review | Retained reviewer cleared generic source traversal, narrow resource fallback, exact final source tree and the corrected scope-export consistency. Applicable GitHub A/B reviews remain separate coordinator-owned gates. |
| Corpus finalization | 490 successful worker receipts, zero worker failures/unmatched configured findings; final manifest and post-verification passed. |

Canonical committed tests: [direct/is/extends/library tags](https://github.com/Azure/typespec-azure/blob/5afcb971e768ad8e5fc5dd5e4b91530a73412fa2/packages/typespec-azure-resource-manager/test/rules/arm-no-record.test.ts#L39-L214); [spread and anonymous wrappers](https://github.com/Azure/typespec-azure/blob/5afcb971e768ad8e5fc5dd5e4b91530a73412fa2/packages/typespec-azure-resource-manager/test/rules/arm-no-record.test.ts#L221-L283); [ordinary models and diagnostic ownership](https://github.com/Azure/typespec-azure/blob/5afcb971e768ad8e5fc5dd5e4b91530a73412fa2/packages/typespec-azure-resource-manager/test/rules/arm-no-record.test.ts#L285-L369); [library identity and operation templates](https://github.com/Azure/typespec-azure/blob/5afcb971e768ad8e5fc5dd5e4b91530a73412fa2/packages/typespec-azure-resource-manager/test/rules/arm-no-record.test.ts#L371-L410); [generic source ownership](https://github.com/Azure/typespec-azure/blob/5afcb971e768ad8e5fc5dd5e4b91530a73412fa2/packages/typespec-azure-resource-manager/test/rules/arm-no-record.test.ts#L412-L468); [resource-body fallback and controls](https://github.com/Azure/typespec-azure/blob/5afcb971e768ad8e5fc5dd5e4b91530a73412fa2/packages/typespec-azure-resource-manager/test/rules/arm-no-record.test.ts#L470-L559). All anchors come from the committed source; no tests were rerun for binding.

## Public A review history on C1

[Review `6434109146`](https://github.com/Azure/typespec-azure/pull/6460#pullrequestreview-6434109146) followed coordinator-verified request event `40065620415` on source `5afcb971e768ad8e5fc5dd5e4b91530a73412fa2`. The API state is `COMMENTED`; the generated recommendation is **Changes recommended**, not a clean review. Its generated summary lists **3 open issues**, and all three exact discussion links map to the three REST comments. [Linked review receipt](runs/full-native-002/review-A-round1.json) preserves collection hashes, original metadata, exact IDs/permalinks and pending disposition.

| Public comment | Reported concern | Local assessment / disposition |
| --- | --- | --- |
| [4996370770](https://github.com/Azure/typespec-azure/pull/6460#discussion_r4996370770) | Spread-only generic inheritance-chain dictionary detection | Pending local fixer reproducer/assessment; not declared valid or fixed. |
| [4996370802](https://github.com/Azure/typespec-azure/pull/6460#discussion_r4996370802) | Duplicate warning for an anonymous copy of a named dictionary | Pending local fixer reproducer/assessment; not declared valid or fixed. |
| [4996370829](https://github.com/Azure/typespec-azure/pull/6460#discussion_r4996370829) | Author-facing documentation paragraph | Pending local fixer assessment; not declared valid or fixed. |

C1's 490-project run, 1,964 unfiltered observations, scoped ledger, source/artifact identities and completed recovery remain immutable evidence for C1. They do **not** validate a future C2. If the coordinator confirms a source-semantic repair, the separate source owner and coordinator own new controls and fresh `003` coverage, followed by source binding and a coherent stable-report assessment refresh. No new findings, count revisions, acceptance verdict, source fix or consumer result is inferred by this status update.

## Recovery and publication receipts

- **Published E1:** [`9add5707a63e55630509e05a5be53f6a03413d7d`](https://github.com/msyyc/typespec-azure/blob/9add5707a63e55630509e05a5be53f6a03413d7d/migration-evidence/tasks/avoid-additional-properties/migration.md); the stable branch/report URL is unchanged. E1 accurately recorded recovery pending at initial publication; it is not rewritten.
- **Immutable release:** [evidence-arm-no-record-6460-20261221-5afcb971e768](https://github.com/msyyc/typespec-azure/releases/tag/evidence-arm-no-record-6460-20261221-5afcb971e768) targets actual E1. [Download `arm-no-record-6460-full-native-002-5afcb971e768.tar.gz`](https://github.com/msyyc/typespec-azure/releases/download/evidence-arm-no-record-6460-20261221-5afcb971e768/arm-no-record-6460-full-native-002-5afcb971e768.tar.gz) is `3645588` bytes, SHA-256 `ceef407e042c783ed7c95d7d954b59b8d5aaece1619355aba18cecee50d47d99`. Upload/readback and a fresh actual download/hash round trip passed.
- **Fresh remote checkout:** 24 actual committed Git blobs/byte hashes matched E1. No unpublished local evidence seeded the checkout. The downloaded archive had 1,128 unique safe file members; all 1,127 payload-integrity entries passed.
- **Saved-observation replay:** the committed dependency-free helper matched committed expected counts and the corrected per-observation scope ledger. [Recovery receipt](runs/full-native-002/recovery.json) retains the exact relative replay command, full numerical summary, identities and cleanup evidence.
- **Cleanup:** a [verification checkpoint](runs/full-native-002/recovery-verification-checkpoint.json) was saved before cleanup, then only the exact physically contained task-owned checkout was removed after rejecting reparse escapes. The final receipt marks cleanup complete. Downloaded inputs remain retained in the persistent evidence role.

These are distinct claims: **read saved evidence** and **reanalyze saved observations** passed; **regenerate full coverage** was not executed. The existing verified pinned Swagger baseline recovery is reused without unpacking, duplicating or re-hashing its 99k-file dataset. No source/corpus/dependency or private-consumer work was performed by the evidence publisher.

To recover E1 later, fetch the immutable evidence commit from `msyyc/typespec-azure`, not a moving latest-source checkout; retrieve the exact release asset and verify its size/hash. Safely unpack verified file-only members, then run the committed helper from the recovered checkout with its archived `runs\full-native-002`, `integrity.json` and committed `replay-summary.json`. Exact relative command and the performed recovery limits are in the receipt. Re-running the linters would require the recorded closure, specs and separate authorized controls/execution, not this arithmetic replay.

[Publication audit](runs/full-native-002/publication.json) retains E1, stable/immutable report links, release/asset identities and actual Git blob hashes. E2 is only this proposed metadata refresh; its approval, committed validation, push and readback remain pending. A round 1 recommends changes on C1; local fixer assessment, applicable A/B reviews and consumer assessment remain separate coordinator-owned gates.

## Gap analysis and decision

The focused repair has code-backed control and real-source evidence for the formerly missed authored dictionary shapes, generic source ownership and resource-body fallback. Current workers close the historically zero-warning Chaos project and preserve distinct source diagnostics. These observations support review of the focused source repair, not an unconditional migration verdict.

Swagger selector collisions and normal/Update emission explain investigated count differences without requiring extra authored dictionary checks. BatchPricings remains an external-schema case without an authored counterpart, and SQL/Network exact occurrence attribution and the full original-policy TypeSpec subset remain unassessed. No unapproved restriction is presented as retirement, no unknown finding is silently excluded, and no known required failure is discarded.

Reviewers retain acceptance, policy ownership and any external-schema disposition. Runner post-verification and final saved-observation replay passed. Final source binding passed. Fresh remote asset/read/reanalysis recovery and exact cleanup passed. E1 committed-link validation and publication passed. This proposed E2 requires approval and its own committed validation/push; applicable GitHub A/B reviews and consumer assessment remain separate gates.

## Content-bound publication metadata

Large source/member diagnostic arrays and the complete scope ledger are retained in the checksummed downloadable-asset payload, not committed as multi-megabyte Git files. Relative JSON links are explicit download/member indexes, with exact member size/hash and record counts; they do not impersonate the archived diagnostic arrays. The compact ledger retains every assessed included/excluded observation ID and aggregate unknown-scope count; the complete 1,964-row ledger is archived. No scope decision or raw diagnostic was removed from evidence.

[Source binding](runs/full-native-002/source-binding.json) retains C, the assessed working-tree base/diff/four file hashes, exact Git blobs and package payload identity. [Public validation receipts](runs/full-native-002/validation/final-package-gate.json) preserve original limits and separate historical failure. E1 was published explicitly recovery-pending; its immutable archive and initial assessment remain intact. The verified download/fresh checkout/arithmetic replay/checkpoint/cleanup support this proposed E2 recovery receipt. E2 itself is not yet approved or published.
