# Supporting evidence: point-operation query repair

## Member matrix and scope

| Swagger linter                         | Source/profile                                          | Responsibility                 | Evidence                                                                                              | Conclusion                                                                                       |
| -------------------------------------- | ------------------------------------------------------- | ------------------------------ | ----------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------ |
| ParametersInPointGet                   | ARM production, resolved `$[paths,'x-ms-paths']`, error | Per invalid query on point GET | Saved551 observations, actual218 parameter declarations and matched compiled operation/query contexts | Covered on assessed inputs after explicit route-slot alignment; no blanket emission/parity claim |
| ValidQueryParametersForPointOperations | ARM staging-only, same selector, error                  | GET/PUT/PATCH/DELETE           | Code intake, four-verb tests and395 fixed TypeSpec findings                                           | Completed staging379/379 recall;395 source groups with16 explicit source-only cases              |

Both original implementations and their shared point-path utilities are pinned at `55717c46eebaa1e25b403510c9f131f3aaa395e9` ([source links](analysis/source-links.json), [utility hash](analysis/point-path-utils-source.json)). The native responsibility remains one warning per invalid query parameter per eligible concrete point operation, targeting the authored property. Severity, serialized names, point regex, verbs and enablement are unchanged.

## Operation and query correspondence

The full source runs assessed490 projects each. A report-only helper then compiled the complete42-project GET union with the exact installed rule. Every configured and pre-suppression warning multiset reconciled to its saved fixed receipt before HTTP path, query name, operation/source and path-parameter metadata were used ([summary](analysis/operation-correspondence/summary.json), [plan](analysis/operation-correspondence/plan.json)).

The strict URI join initially exposed14 opposing DevTestLabs pairs despite equal totals. Actual declarations prove only slot identifiers differ, such as `{name}` versus `{labName}`. Both source predicates accept arbitrary names inside braces; they do not inspect their spelling. The declared correspondence identity erases only these identifiers, retaining every literal segment/case, project, GET and serialized query name. All14 bindings are unique and raw paths remain recorded ([proof](analysis/path-identifier-alignment.json)). No warning is deduplicated by source location. Controls cover two distinct routes sharing one property, multiple query names at one JSON path, different projects/routes and literal-case preservation.

After this alignment, every one of218 groups has a saved Swagger finding and exactly one actual TypeSpec finding; no one-sided context remains. This is operation/query/schema evidence, not merely common names or equal218 totals. Source scope still includes all declarations while the saved Swagger selection is latest-emitted; conclusions are limited to these verified inputs and the preserved case exemption.

## Difference-group summary

Only Network has a raw count gap: Swagger359 versus TypeSpec26, +333. Other41 affected projects contribute192 versus192;448 projects have neither GET finding. Raw equal-count projects are489/490; Swagger-higher excess333, TypeSpec-higher excess0, absolute difference333. All26 Network contexts and all14 zero-count route-label alignments are listed below or in the linked machine-readable accounting.

## Network repeated validation observations

These are repeated observations of26 named query contexts across validation inputs, not390 proven duplicate files. Source attribution must remain separate from the invoked input. Of551 saved observations,218 are `reported` and333 are `input-fallback`. The latter cannot be treated as originally reported source documents.

### Gap example: repeated validation of a retained GET query

- **Classification:** count-only
- **Status:** explained validation multiplicity
- **Project/API version:** Network /2026-03-01
- **Source:** `Microsoft.Network.LoadBalancers.get`, `LoadBalancer.tsp:55`

**TypeSpec source**

```typespec
       */
      @query("$expand")
      $expand?: string;

      /**
```

**Emitted OpenAPI or Swagger linter behavior**

```json
{
  "path": [
    "paths",
    "/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Network/loadBalancers/{loadBalancerName}",
    "get",
    "parameters"
  ],
  "parameter": {
    "parameterIndex": 4,
    "origin": "projects/specification/network/resource-manager/Microsoft.Network/Network/Network/swagger/stable/2026-03-01/loadBalancer.json",
    "viaReference": false,
    "in": "query",
    "name": "$expand",
    "type": "string"
  }
}
```

| Engine          | Observed result                                                          |
| --------------- | ------------------------------------------------------------------------ |
| Swagger linter  | 18 observations of this exact GET/query context across validation inputs |
| TypeSpec linter | 1 concrete operation/query warning                                       |

**Explanation:** Source-context evidence and original input/document fields are retained in [the declaration proof](analysis/swagger-declaration-proof.json) and [all groups](analysis/query-correspondence.json). A demonstrated fallback records applicationGateway.json as input while the exact IpAllocations GET/$expand declaration uniquely exists in virtualNetwork.json at the same evaluated version. The corrected locator preserves the original label and records recovered identity separately; ambiguity is never guessed.

**Coverage status:** all26 Network contexts have actual corresponding TypeSpec operation/query findings.

**analysis:** retain551 reported occurrences and the333 repetition contribution; no linter change is recommended merely to equalize raw totals.

### All differing Network groups

| Exact Swagger route                                                                                                                                                                                                                                                                        | Query         | Swagger raw | TypeSpec | S - N |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------- | ----------: | -------: | ----: |
| `/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Network/IpAllocations/{ipAllocationName}`                                                                                                                                                          | `$expand`     |          15 |        1 |   +14 |
| `/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Network/customIpPrefixes/{customIpPrefixName}`                                                                                                                                                     | `$expand`     |          15 |        1 |   +14 |
| `/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Network/ipGroups/{ipGroupsName}`                                                                                                                                                                   | `$expand`     |          15 |        1 |   +14 |
| `/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Network/loadBalancers/{loadBalancerName}`                                                                                                                                                          | `$expand`     |          18 |        1 |   +17 |
| `/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Network/loadBalancers/{loadBalancerName}`                                                                                                                                                          | `detailLevel` |          18 |        1 |   +17 |
| `/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Network/loadBalancers/{loadBalancerName}/inboundNatRules/{inboundNatRuleName}`                                                                                                                     | `$expand`     |          18 |        1 |   +17 |
| `/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Network/natGateways/{natGatewayName}`                                                                                                                                                              | `$expand`     |          15 |        1 |   +14 |
| `/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Network/networkInterfaces/{networkInterfaceName}`                                                                                                                                                  | `$expand`     |          15 |        1 |   +14 |
| `/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Network/networkProfiles/{networkProfileName}`                                                                                                                                                      | `$expand`     |          15 |        1 |   +14 |
| `/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Network/networkSecurityGroups/{networkSecurityGroupName}`                                                                                                                                          | `$expand`     |          15 |        1 |   +14 |
| `/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Network/networkVirtualAppliances/{networkVirtualApplianceName}`                                                                                                                                    | `$expand`     |          15 |        1 |   +14 |
| `/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Network/privateEndpoints/{privateEndpointName}`                                                                                                                                                    | `$expand`     |          15 |        1 |   +14 |
| `/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Network/privateLinkServices/{serviceName}`                                                                                                                                                         | `$expand`     |          15 |        1 |   +14 |
| `/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Network/privateLinkServices/{serviceName}/privateEndpointConnections/{peConnectionName}`                                                                                                           | `$expand`     |          15 |        1 |   +14 |
| `/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Network/publicIPAddresses/{publicIpAddressName}`                                                                                                                                                   | `$expand`     |          15 |        1 |   +14 |
| `/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Network/publicIPPrefixes/{publicIpPrefixName}`                                                                                                                                                     | `$expand`     |          15 |        1 |   +14 |
| `/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Network/routeFilters/{routeFilterName}`                                                                                                                                                            | `$expand`     |           9 |        1 |    +8 |
| `/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Network/routeTables/{routeTableName}`                                                                                                                                                              | `$expand`     |          15 |        1 |   +14 |
| `/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Network/serviceEndpointPolicies/{serviceEndpointPolicyName}`                                                                                                                                       | `$expand`     |           9 |        1 |    +8 |
| `/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Network/virtualNetworks/{virtualNetworkName}`                                                                                                                                                      | `$expand`     |          15 |        1 |   +14 |
| `/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Network/virtualNetworks/{virtualNetworkName}/subnets/{subnetName}`                                                                                                                                 | `$expand`     |          15 |        1 |   +14 |
| `/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Network/virtualRouters/{virtualRouterName}`                                                                                                                                                        | `$expand`     |          15 |        1 |   +14 |
| `/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/microsoft.Compute/cloudServices/{cloudServiceName}/roleInstances/{roleInstanceName}/networkInterfaces/{networkInterfaceName}`                                                                                | `$expand`     |          15 |        1 |   +14 |
| `/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/microsoft.Compute/cloudServices/{cloudServiceName}/roleInstances/{roleInstanceName}/networkInterfaces/{networkInterfaceName}/ipconfigurations/{ipConfigurationName}/publicipaddresses/{publicIpAddressName}` | `$expand`     |          15 |        1 |   +14 |

The entire gap is **551 -218 =333**. Per-project signed, absolute and relative differences and all matching contexts remain in [the accounting](analysis/query-correspondence.json); opposing gaps are not canceled.

## Path summaries are not query counts

The original function emits one result for every invalid query parameter but targets the shared `parameters` array. The551 observations therefore have161 file-independent JSON paths but218 named-query contexts. The57 difference is distinct query checks at shared paths, not proven extra emitted files. For example, a Products GET at `/providers/Microsoft.Marketplace/products/{productId}` has eight separately named invalid queries (`includeHiddenPlans`, `includeServiceInstructionTemplates`, `includeStopSoldPlans`, `language`, `market`, `planId`, `pricingAudience`, `skuId`) at one diagnostic JSON path. All eight have separate actual TypeSpec findings. This replaces the earlier unverified390 multi-file-only narrative without altering any raw count.

## Route-label example

- **Classification:** count-neutral correspondence metadata
- **Status:** explained alignment, not an API/SDK change
- **Project/API version:** DevTestLabs /2018-09-15
- **Source:** `Microsoft.DevTestLab.Labs.get`, `Lab.tsp:38`

**TypeSpec source**

```typespec
       */
      @query("$expand")
      $expand?: string;
    }
  >;
```

**Emitted OpenAPI or Swagger linter behavior**

```json
{
  "swaggerPath": "/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.DevTestLab/labs/{name}",
  "swaggerPathDeclarations": ["name", "resourceGroupName", "subscriptionId"],
  "nativeHttpPath": "/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.DevTestLab/labs/{labName}",
  "nativePathDeclarations": ["labName", "resourceGroupName", "subscriptionId"],
  "query": "$expand"
}
```

Each engine reports one warning. Literal route segments, GET and `$expand` agree; only the terminal placeholder label differs. This query rule's path predicate ignores the identifier spelling. All14 pairs have actual declaration evidence and unique context bindings; no lowercasing or fuzzy matching is applied.

**Coverage status:** matched under the explicit query-policy identity.

**analysis:** retain both raw routes and this alignment; do not rename authoring, compiler metadata, generated SDKs or public APIs to change a comparison key.

## Template-source repair example

WorkbooksApi `Workbook.tsp:72` reports `canFetchContent` twice before and once after, for one concrete GET. The saved Swagger observation is one. The authored alias begins at `Workbook.tsp:65`:

```typespec
   * Get a single workbook by its resourceName.
   */
  get is WorkbookOps.Read<
    Workbook,
    Parameters = {
```

Its customization contains:

```typespec
       */
      @query("canFetchContent")
      canFetchContent?: boolean;
    }
  >;
```

The only runtime source change adds `isTemplateDeclarationOrInstance(operation) || isTemplatedInterfaceOperation(operation)` before HTTP resolution. Exact package file deltas and unchanged14 archives are retained in [artifact delta](analysis/artifact-delta.json). The packed manifest differs only in unordered peer/dev-dependency key ordering; every value and conditional-export ordering agrees.

Measured before/fixed totals are GET418→218, DELETE372→138, PUT68→30, PATCH19→9, all877→395. Removed warning occurrences total482, including200 GET; no introduced warning key exists. Do not substitute the old approximate208 estimate or deduplicate by locations: different concrete operations sharing one authored parameter must each remain actionable. Six native regressions and installed controls specifically protect that unit.

## Validation and test claims

| Claim/layer                                        | Required evidence                                                                                      | Result                                                                                    |
| -------------------------------------------------- | ------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------- |
| Rule predicate/message/target/count                | Canonical suite,8 original declarations +6 meaningful template/shared-property controls                | 14/14 green; corrected unchanged-source red11 pass/3 expected count failures              |
| Template aliases/official ARM read                 | Project alias, `ArmResourceRead`, inherited generic interface                                          | One per alias; inherited endpoint retained                                                |
| Shared source/parameter across distinct operations | Two direct endpoints and two aliases with different valid routes                                       | Two warnings, no source-location deduplication                                            |
| Compliance                                         | Project template with only api-version; existing collection/providerless controls                      | No target findings                                                                        |
| Full owning-package population                     | Canonical14 approved hook25000 + remaining106 files1465 tests/default10000                             | 1479/1479 aggregate;0 skips                                                               |
| Timeout recovery                                   | Original4 per-test timeouts preserved; coordinator diagnostic1 only changed maxWorkers1                | 1465/1465 passed; original cause unproven                                                 |
| Registration/defaults                              | Existing package/rulesets surface; source wiring unchanged                                             | Rulesets34/34; all490 project-default target counts0                                      |
| Package/tooling                                    | ARM build/lint, applicable rulesets build, Chronus status, explicit format/diff hygiene                | Pass; no full unrelated website/emitter build                                             |
| Published examples                                 | Actual regenerated standard `ArmResourceRead` incorrect/correct snippets, rule explicitly enabled      | Exactly1 authored-query warning versus0; no unrelated diagnostics                         |
| Installed artifacts                                | 15 packages/804 runtime payload files; positive/compliant/suppression/options/negative controls        | 16/16 before and16/16 fixed                                                               |
| Real frozen population                             | Source/configured/capture-suppressed/frozen-reference                                                  | 490/490 before and fixed; final integrity checks pass                                     |
| Correspondence                                     | Three control scenarios +42-project actual-operation metadata, strict pre/post multiset reconciliation | Pass;218 contexts matched,14 route-label pairs evidenced                                  |
| Reviews/publication                                | Same retained development reviewer; A/B separate invocations and independent readiness local review    | Development/readiness local and independent A/B Balanced reviews clean; recovery complete |

Detailed receipts, retained original failures and exact commands are linked from [the validation ledger](receipts/native-validation.json). Setup-hook25000 applies only the canonical no-query suite; ordinary10000 and unrelated hook limits are unchanged. No generic suppression/enablement/compiler-identity tests were added to the rule suite. The helpers live in evidence, never runtime lint logic.

## Provenance and recovery

- Frozen specs source: `Azure/azure-rest-api-specs@6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`, preserved at `msyyc/azure-rest-api-specs:evidence/shared-swagger-baseline-20261117-source`.
- Immutable shared baseline: `swagger-arm-20261117-6eeeaa99`, identity `7eebd1aed4f40d8305c29be3ecbf6b4ee4585db2f4b3b1b4fe5c800fac7583d8`, metadata commit `2c35e1f6a7139768b03234983ad201d8fefa4d0b`, descriptor SHA256 `c156564b764eadfddc667a860f6d904dbd5da46843a2f803a0cbc578f4d94b30`.
- Saved producer: candidate `42a033215c7512522f4117a71b02dc60b8aff060`, core `683031f809a3394a374c21ed587979277f6dd5c7`, compiler1.18.0, Azure0.74 closure. Current before/fixed: base `b226c2e682e94aff877628c2ac99251c9aa8a5c0`, core `0c32d530fe090044ad1361ab6bc032e042c2b27a`, compiler1.19.0, ARM0.75.1, Node26.5.0, native/tooling pnpm11.10.0 and specs pnpm12.6.0. Backward compatibility is the explicit frozen-reference assumption, not identical emission.
- Actual fixed validation snapshot `a77ec5a38b8a3369308117443f723d39748575f9`, tree `4d6d611dd6cb1d48499e24acea8cf84f1f919863`. Final native commit `c06bde4f3d7dbd6e3a4f913283c257b9f728cab3` is verified to have exactly the tested tree. No task source was committed before required checks/local review.
- Pinned public comparison tooling: [f3c2c40](https://github.com/Azure/typespec-azure/tree/f3c2c40d1a102cc4db530249784899c62400d604). Native main need not contain the harness. Exact candidate packages are [Git assets](assets/manifest.json),2,090,894 bytes for the fixed closure; unchanged archives retain their hashes. No node_modules, caches, raw shared log or full Swagger data is committed.
- Full Swagger remains the existing53,558,923-byte release asset on `msyyc/azure-rest-api-specs`, tag `swagger-lint-baseline-20261117-6eeeaa99`, name `swagger-arm-20261117-6eeeaa99.tar.gz`, SHA256 `0331b41caeb28ef10ff3a2d023c96eed14561b357e4179b4fb537969469af20c`. No Swagger was regenerated or baseline downloaded redundantly.

### Read and reanalyze saved evidence

Clone this evidence branch into a fresh temporary folder inside the selected worktrees boundary. Read [task.json](task.json), both run manifests and [assets/manifest.json](assets/manifest.json). Verify every committed payload hash from the publication inventory before use.

The operation metadata and all original production observations are retained. The dependency-free `tools/compare-saved-queries.py` recomputes context counts and directional gaps from saved run receipts and actual metadata:

```powershell
python -X utf8 tools\compare-saved-queries.py --self-test
python -X utf8 tools\verify-swagger-query-contexts.py --self-test
python -X utf8 tools\compare-saved-queries.py --swagger-shard analysis\swagger-observations.json --native-details analysis\operation-correspondence --before-run runs\cycle-0-before\native-results --fixed-run runs\cycle-0-fixed\native-results --normalize-path-identifiers --output reanalysis.json
```

This reanalysis reruns neither linter nor compilation and does not recreate a sealed CLI baseline.

### Regenerate the frozen comparison

Recover the exact canonical source commit/tree, its recorded core gitlink, pinned tooling commit and frozen specs preservation ref. Initialize core and verify SHAs. Use the repo-managed Node/pnpm versions; set process-local `PNPM_CONFIG_VERIFY_DEPS_BEFORE_RUN=false` and `PNPM_CONFIG_MANAGE_PACKAGE_MANAGER_VERSIONS=false` in every command shell and preserve the approved registry.

Assemble each profile's15 exact tarballs from `assets/before/tarballs` or `assets/fixed/tarballs`. Verify all archive hashes and installed payloads, then required positive/compliant controls. The integration CLI is `core\packages\tsp-integration\cmd\tsp-integration.js`; only patch/install stages are allowed on the frozen runtime. Run the pinned tooling's `test\harness\native-coverage.ts` from its declaring package with the specs manager12.6.0 on PATH, explicit `--baseline-run`, `--baseline-policy frozen-reference --scope source --native-mode configured --capture-suppressed true --concurrency 2`, production `--validator-rule ParametersInPointGet` and the target TypeSpec rule. Use a new empty run directory and all490 projects, never filter/limit or run the Swagger producer.

Available source/manifests/locks and actual runtime receipts are retained; registry-transitive inputs are not claimed hermetically locked by a version string. A new complete regeneration, semantic controls and residual investigation are required before writing a newly assessed report. Identical counts/prose are not promised without execution. Fresh published-checkout read/hash/reanalysis and pinned input recovery passed, and the exact owned temporary checkout was removed ([recovery receipt](receipts/fresh-recovery.json)). The receipt binds the recovered evidence commit; subsequent status-only metadata does not relabel the frozen execution. No full second regeneration from that recovery is claimed.

## Review, publication and consumer status

The canonical repair draft [Azure/typespec-azure#6482](https://github.com/Azure/typespec-azure/pull/6482) targets `main` at source `c06bde4f3d7dbd6e3a4f913283c257b9f728cab3`. Early/final development local review and the separate independent readiness local review are clean for the exact tested tree. Checkpoints A and B each completed one new Balanced review, with zero numeric-endpoint comments and zero unresolved threads confirmed by an independent parent refetch; no fixes or source changes followed ([review receipts](receipts/review-checkpoints.json)). The original closed [Azure/typespec-azure#6457](https://github.com/Azure/typespec-azure/pull/6457) remains historical, not an update target. Evidence stays on the same stable branch/path.

Existing current-head native and public external integration CI passed ([CI assessment](receipts/ci-assessment.json)). Those current consumer results are separate from the frozen490-project comparison and do not relabel its closure or counts. No PR-caused public compatibility failure is evidenced, so no empty public suppression companion is created. No private diagnostic dispatch was authorized or performed; current private coverage remains unassessed, and no private companion is invented. No current consumer checkout or validation was run locally in the frozen source.

The assessed GET contexts retain actual source/query/schema evidence and the case-exemption limit; the broader member now has [complete395-source/379-wire same-check attribution](numeric-query-recovery/cases.md), and completed staging379/379 recall. Public staging and25-project metadata packet publication/fresh recovery passed; [the portable metadata receipt](numeric-query-recovery/metadata-recovery.json) records immutable bytes, indexed hashes and saved-data multiset/staging-key replay. Migration acceptance and unapproved policy decisions remain with reviewers.

The [public metadata release](https://github.com/msyyc/typespec-azure/releases/tag/migration-numeric-query-metadata-20261229) and [archive](https://github.com/msyyc/typespec-azure/releases/download/migration-numeric-query-metadata-20261229/query-metadata-20261229-5.zip) are now freshly recovered:1,758,522 bytes, unchanged SHA-256 `a6529c21b5d0179f1e76d714f545fa0f2734ba83ded4282802ce2a1a4c98d484`, manifest `6d534b198eeb71cf217a7718cb43dd953162db441bf875f62858b462b3254898`. Safe extraction203/all202 indexed hashes, all25 original97 configured multisets, exact379 staging keys andnative-13=2/native-415=40 representatives passed without compilation. [Portable receipt](numeric-query-recovery/metadata-recovery.json).
