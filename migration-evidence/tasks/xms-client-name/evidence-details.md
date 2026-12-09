# XmsClientName -> no-unnecessary-client-name Evidence Details

## Provenance and Pinned Inputs

- **Task ID:** `xms-client-name` (`flowVersion: native-first`)
- **PR:** [Azure/typespec-azure#6261](https://github.com/Azure/typespec-azure/pull/6261)
- **Design approval:** [Azure/typespec-azure#6207](https://github.com/Azure/typespec-azure/issues/6207) (approved by `@markcowl`); simplified to `ModelProperty`-only scope (model properties and operation parameters, matching upstream `XmsClientName`) with zero TCGC core edits.
- **Original Swagger rule:** `XmsClientName`
  - Implementation: `https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/packages/rulesets/src/spectral/functions/Extensions/xms-client-name.ts`
  - Related docs: `https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/xms-client-name-property.md`, `https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/xms-client-name-parameter.md`
- **Native rule:** `@azure-tools/typespec-client-generator-core/no-unnecessary-client-name`
- **Ruleset enablement:** Opt-in (`false`) in `@azure-tools/typespec-azure-rulesets/client-sdk`, `data-plane`, and `resource-manager`.
- **Candidate commit:** `434fd2822b87f148c8d4dd351e976739b0c9688a` (base `origin/main` `216ccf8e69c96faa956791399edc4fe648bd70d9`, `core` `c2b1bf62972de761df5aefe4337d611dc5e25c34`)
- **Shared Swagger baseline:**
  - `baselineId`: `swagger-arm-20261117-6eeeaa99`
  - `baselineIdentity`: `7eebd1aed4f40d8305c29be3ecbf6b4ee4585db2f4b3b1b4fe5c800fac7583d8`
  - Metadata ref: `msyyc/azure-rest-api-specs@evidence/shared-swagger-baseline` (`2c35e1f6a7139768b03234983ad201d8fefa4d0b`)
  - Frozen specs commit: `Azure/azure-rest-api-specs@6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`
  - Specs preservation ref: `msyyc/azure-rest-api-specs@evidence/shared-swagger-baseline-20261117-source`
  - Archive: `msyyc/azure-rest-api-specs` release `swagger-lint-baseline-20261117-6eeeaa99`, asset `swagger-arm-20261117-6eeeaa99.tar.gz` (SHA-256 `0331b41caeb28ef10ff3a2d023c96eed14561b357e4179b4fb537969469af20c`)
  - Baseline policy: `frozen-reference`

## Real-Spec Audit

All **490 / 490** ARM TypeSpec projects were assessed in sealed `runs/run-07` on `434fd2822b87f148c8d4dd351e976739b0c9688a`:

- **Swagger `XmsClientName` findings:** `0`
- **Native `no-unnecessary-client-name` findings:** `1`
  - `specification/dns/resource-manager/Microsoft.Network/Dns/back-compatible.tsp:6` — `@@clientName(RecordSetProperties.ARecords, "ARecords");` (verified genuine redundant `@clientName` on property `ARecords`)
- **False positives:** `0` (an earlier pass `run-04` surfaced `Microsoft.AzureStackHCI/StackHCI/client.tsp:690` `@@clientName(UpdateRun.name, "updateRunName", "csharp")` via ARM `@key("updateRunName")` decorator copying; fixed in `65099d8856` and verified eliminated in `run-07`)
- **Default-activation warnings:** `0`

## Validation Receipts (`434fd2822b87f148c8d4dd351e976739b0c9688a`)

- `pnpm -r --filter "@azure-tools/typespec-client-generator-core" --filter "@azure-tools/typespec-azure-rulesets" build`: Passed
- `pnpm --filter "@azure-tools/typespec-client-generator-core" exec vitest run test/rules/no-unnecessary-client-name.test.ts`: 14/14 passed
- `pnpm --filter "@azure-tools/typespec-client-generator-core" exec vitest run --maxWorkers=2`: 117/117 test files, 2250 passed, 2 skipped, 0 failed
- `pnpm --filter "@azure-tools/typespec-azure-rulesets" test`: 31/31 passed
- `pnpm --filter "@azure-tools/typespec-client-generator-core" regen-docs`, `oxlint`, `prettier --check`, `chronus verify`: All passed
- GitHub PR `#6261` CI (`434fd2822b87f148c8d4dd351e976739b0c9688a`): All checks passed, including `Azure REST API Specs` (33m18s), Ubuntu/Windows Node 22/24/26 builds, `Lint`, `Format`, `Check Changes`, `Website`, and language builds.

## Review History and Remaining Findings (Simplified Rule)

- **Redo Cycle 0 (`b5af286709` -> `77e2180b1d`):** Local review clean; Checkpoint A clean on Round 2 (`6254160959`, 0 comments); Checkpoint B (`6254218120`) returned 1 finding (`4851690647`).
- **Redo Cycle 1 (`1a487d2cd3`):** Local review clean; Checkpoint A clean on Round 1 (`6254282216`, 0 comments); Checkpoint B (`6254500036`) returned 1 finding (`4851924584`).
- **Redo Cycle 2 (`65099d8856`):** Local review clean; Checkpoint A clean on Round 1 (`6254598123`, 0 comments); Checkpoint B (`6254672507`) returned 1 finding (`4852067915`).
- **Redo Cycle 3 (`434fd2822b`):** Local readiness review clean; Checkpoint A clean on Round 1 (`6254782586`, 0 comments); Checkpoint B (`6254862614`) returned 1 remaining edge-case comment at the 3/3 repair-cycle cap:
  - `4852226393` (`PRRT_kwDOKoCXvs7BlygZ`, `no-unnecessary-client-name.ts:129-130`): A parameterized template `@clientName(N)` instantiated as `Envelope<"value">` in a model and `Envelope<"renamed">` only inside `@alternateType` is not visited on the decorator-only instance by the compiler walker. (A 3-line guard skipping non-`StringLiteral` first arguments can address this if desired in a follow-up.)
