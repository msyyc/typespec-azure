# XmsClientName -> no-unnecessary-client-name Evidence Details

## Provenance and Pinned Inputs

- **Task ID:** `xms-client-name` (`flowVersion: native-first`)
- **Design approval:** [Azure/typespec-azure#6207](https://github.com/Azure/typespec-azure/issues/6207) (approved by `@markcowl`)
- **Original Swagger rule:** `XmsClientName`
  - Implementation: `https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/packages/rulesets/src/spectral/functions/Extensions/xms-client-name.ts`
  - Related docs: `https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/xms-client-name-property.md`, `https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/xms-client-name-parameter.md`
- **Native rule:** `@azure-tools/typespec-client-generator-core/no-unnecessary-client-name`
- **Ruleset enablement:** Opt-in (`false`) in `@azure-tools/typespec-azure-rulesets/client-sdk`, `data-plane`, and `resource-manager`.
- **Candidate commit:** `707c37089313fb782fa6ee83db5016fa92f44566 (tested source snapshot 75d8b26f288b82bdb501ec1bc037faaa6684393f)` (base `origin/main` `216ccf8e69c96faa956791399edc4fe648bd70d9`, `core` `c2b1bf62972de761df5aefe4337d611dc5e25c34`)
- **Shared Swagger baseline:**
  - `baselineId`: `swagger-arm-20261117-6eeeaa99`
  - `baselineIdentity`: `7eebd1aed4f40d8305c29be3ecbf6b4ee4585db2f4b3b1b4fe5c800fac7583d8`
  - Metadata ref: `msyyc/azure-rest-api-specs@evidence/shared-swagger-baseline` (`2c35e1f6a7139768b03234983ad201d8fefa4d0b`)
  - Frozen specs commit: `Azure/azure-rest-api-specs@6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`
  - Specs preservation ref: `msyyc/azure-rest-api-specs@evidence/shared-swagger-baseline-20261117-source`
  - Archive: `msyyc/azure-rest-api-specs` release `swagger-lint-baseline-20261117-6eeeaa99`, asset `swagger-arm-20261117-6eeeaa99.tar.gz` (SHA-256 `0331b41caeb28ef10ff3a2d023c96eed14561b357e4179b4fb537969469af20c`)
  - Baseline policy: `frozen-reference`

## Real-Spec Audit

All **118** native diagnostics across **28** ARM projects in `runs/run-03` were audited against the frozen TypeSpec source files:

- **Direct `@clientName` decorators:** 1
  - `specification/mongocluster/resource-manager/Microsoft.DocumentDB/MongoCluster/MongoCluster.tsp:363` — `@clientName("MongoClusterStatus", "go")` on `union MongoClusterStatus`
- **Augment `@@clientName` decorators:** 117 (across 27 projects, predominantly in `back-compatible.tsp` / `client.tsp`)
  - Largest outlier: `specification/paloaltonetworks/resource-manager/PaloAltoNetworks.Cloudngfw/Cloudngfw` (36 findings in `back-compatible.tsp`, e.g., `@@clientName(GlobalRulestackResources.commit, "commit");`, `@@clientName(GlobalRulestackResources.getChangeLog, "getChangeLog");`)
  - Second tier: `Microsoft.AzureArcData/AzureArcData` (13), `Microsoft.ManagedNetworkFabric/ManagedNetworkFabric` (13), `Microsoft.DataMigration/DataMigration` (12), `Microsoft.Maps/Maps` (6), `Microsoft.MachineLearningServices/MachineLearningServices` (5), `Microsoft.Migrate/ContainerAppsAssessments` (5), `Microsoft.DevCenter/DevCenter` (4), `Microsoft.ResourceHealth/ResourceHealth` (3), `Microsoft.StorageCache/StorageCache` (2), `Microsoft.StorageSync/StorageSync` (2), and 17 projects with 1 finding each.
- **False positives / unexpected targets:** 0

## Validation Receipts

- `pnpm -r --filter "@azure-tools/typespec-client-generator-core..." --filter "@azure-tools/typespec-azure-rulesets..." --filter "@azure-tools/typespec-autorest..." --filter "@typespec/integration-tester..." build`: Passed
- `pnpm --filter "@azure-tools/typespec-client-generator-core" exec vitest run test/rules/no-unnecessary-client-name.test.ts`: 20/20 passed
- `pnpm --filter "@azure-tools/typespec-client-generator-core" exec vitest run --maxWorkers=2`: 117/117 test files, 2256 passed, 2 skipped, 0 failed (note: an earlier concurrent run during 4-worker coverage had 4 per-test 10s timeouts due to CPU contention; the isolated rerun passed 100%)
- `pnpm --filter "@azure-tools/typespec-azure-rulesets" test`: 31/31 passed
- `pnpm --filter "@azure-tools/typespec-client-generator-core" regen-docs`: Passed
- `pnpm --filter "@azure-tools/typespec-client-generator-core" lint` and `pnpm --filter "@azure-tools/typespec-azure-rulesets" lint`: Passed
- `pnpm exec chronus verify` and `prettier --check` on all 11 changed files: Passed
- Independent local semantic review (early + pre-publication): 3 high/medium findings caught and fixed in early review (`@friendlyName` source `@clientName` substitution, `@client({ name })` fallback precedence, duplicate restoring `@clientName` tracking); clean re-review on final commit.

## Reproduction Commands

1. Pack the 15 Azure + core candidate tarballs from `707c37089313fb782fa6ee83db5016fa92f44566 (tested source snapshot 75d8b26f288b82bdb501ec1bc037faaa6684393f)` using `chronus pack --pack-destination <tgz-dir>`.
2. Run the native coverage analyzer from `packages/typespec-lintdiff` with `pnpm@12.6.0` on `PATH` and the verified `swagger-arm-20261117-6eeeaa99` baseline directory:

```powershell
node --import tsx/esm test\harness\native-coverage.ts `
  --candidate-repo <candidate-checkout> `
  --specs-repo <specs-checkout-at-6eeeaa99> `
  --tgz-dir <tgz-dir> `
  --validator-rule XmsClientName `
  --tsp-rule @azure-tools/typespec-client-generator-core/no-unnecessary-client-name `
  --scope source `
  --baseline-run <verified-swagger-arm-20261117-6eeeaa99> `
  --baseline-policy frozen-reference `
  --output <new-empty-output-dir> `
  --concurrency 4
```

## Review History and Remaining Findings

- **PR:** https://github.com/Azure/typespec-azure/pull/6261 (head `784796c3957b5c2b260e2f26dbb1ed69793a5dac`)
- **Cycle 0 Checkpoint A:** Clean on Round 5 (`6237409064`, head `05c6d4e3c43592716ec761071e0c10fedace577c`, 0 comments; 11 findings fixed across Rounds 1-4).
- **Cycle 0 Checkpoint B:** Local readiness review caught dotted `@service` namespace prefix bug; Copilot review `6237563245` returned 2 findings (`4838558101`, `4838558161`) -> triggered Repair Cycle 1/3.
- **Cycle 1 Checkpoint A:** Clean on Round 2 (`6238049456`, head `d7a2faeb260ca1232e50bd75dbe104f3d7b6e8b0`, 0 comments; 1 finding fixed in Round 1).
- **Cycle 1 Checkpoint B:** Local readiness review clean; Copilot review `6238226619` returned 3 findings (`4839080302`, `4839080374`, `4839080472`) -> triggered Repair Cycle 2/3.
- **Cycle 2 Checkpoint A:** Clean on Round 3 (`6239032385`, head `e923615cd289f0b263cd84cea0d6671be1178c59`, 0 comments; 2 findings fixed across Rounds 1-2).
- **Cycle 2 Checkpoint B:** Local readiness review clean; Copilot review `6239188812` returned 2 findings (`4839815460`, `4839815528`) -> triggered Repair Cycle 3/3.
- **Cycle 3 Checkpoint A:** Clean on Round 1 (`6239494783`, head `784796c3957b5c2b260e2f26dbb1ed69793a5dac`, 0 comments).
- **Cycle 3 Checkpoint B:** Local readiness review clean; Copilot review `6239646399` returned 3 unresolved findings (repair cap `3/3` exhausted; stopped as `partially-succeeded`):
  1. `4840140308` (`PRRT_kwDOKoCXvs7BKFvv`, `no-unnecessary-client-name.ts:131-133`): Indirect `context.call($clientName, ...)` writes from custom decorators are not visible in `type.decorators`.
  2. `4840140365` (`PRRT_kwDOKoCXvs7BKFwT`, `no-unnecessary-client-name.ts:230`): Return `ListenerFlow.NoRecursion` for previously visited types in `collectDependentFriendlyNames` to avoid quadratic traversal.
  3. `4840140419` (`PRRT_kwDOKoCXvs7BKFw5`, `no-unnecessary-client-name.ts:730-731`): Check only resolved JavaScript names (not raw `typeName`) in `changesJsReservedDisambiguation` when `@friendlyName` renames a reserved-word operation.
