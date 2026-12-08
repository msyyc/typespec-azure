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
