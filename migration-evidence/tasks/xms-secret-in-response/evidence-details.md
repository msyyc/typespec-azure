# XMSSecretInResponse migration — Supporting Evidence

**Current assessment:**[403/417 = 96.64% exact original recall](numeric-coverage.md). Original attribution and validity are complete;14 required original gaps remain. The original raw/suppression tables below keep their own channel/input scopes, not the current scoped source denominator. [Current source/schema examples](current-recovery-examples.md) and [current signed causes](signed-cause-ledger.md) supersede earlier unresolved-attribution conclusions.

## Frozen Run Provenance

| Field                                                 | Value                                                                                                      |
| ----------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| Task ID                                               | `xms-secret-in-response`                                                                                   |
| Swagger linter(s)                                     | `XMSSecretInResponse`                                                                                      |
| TypeSpec linter target(s)                             | `@azure-tools/typespec-azure-resource-manager/secret-prop`                                                 |
| Candidate commit (`Azure/typespec-azure:main`)        | `216ccf8e69c96faa956791399edc4fe648bd70d9`                                                                 |
| Core submodule commit                                 | `c2b1bf62972de761df5aefe4337d611dc5e25c34`                                                                 |
| Frozen specs commit (`Azure/azure-rest-api-specs`)    | `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`                                                                 |
| Specs preservation ref (`msyyc/azure-rest-api-specs`) | `evidence/shared-swagger-baseline-20261117-source`                                                         |
| Shared Swagger baseline ID                            | `swagger-arm-20261117-6eeeaa99`                                                                            |
| Baseline discovery metadata commit                    | `2c35e1f6a7139768b03234983ad201d8fefa4d0b`                                                                 |
| Baseline content identity                             | `7eebd1aed4f40d8305c29be3ecbf6b4ee4585db2f4b3b1b4fe5c800fac7583d8`                                         |
| Baseline reuse policy                                 | `frozen-reference` (Swagger reused without regeneration)                                                   |
| Execution mode                                        | Single-pass `--batch-manifest`, `--scope source`, `--native-mode target-only`, `--capture-suppressed true` |
| Tooling branch / commit                               | `Azure/typespec-azure:feat/native-coverage-batch-evidence` (`9355a41850`)                                  |
| Assessed projects                                     | `490 / 490` (`0` unassessed, `0` compile failures)                                                         |

## Historical unfiltered Quantitative Summary (all445 captured owner warnings)

| Metric                                       |     Value |
| -------------------------------------------- | --------: |
| Swagger raw diagnostics                      |      1496 |
| Swagger file-independent JSON paths          |       496 |
| TypeSpec configured diagnostics              |         0 |
| TypeSpec captured suppressed diagnostics     |       445 |
| TypeSpec suppression-inclusive total         |       445 |
| Swagger affected projects                    |       104 |
| TypeSpec suppression-inclusive projects      |       118 |
| Same-project overlap (suppression-inclusive) |        93 |
| Swagger-only projects                        |        11 |
| TypeSpec-only projects                       |        25 |
| Projects with equal raw counts               | 409 / 490 |
| Sum of Swagger-higher project excesses       |      1120 |
| Sum of TypeSpec-higher project excesses      |        69 |

The unfiltered raw receipt numbers above are unchanged and do not use the current431 Read-response denominator. Current raw signed1065 / positive1133 / negative68 / absolute-project1201 arithmetic is in [the current ledger](signed-cause-ledger.md). Current discriminator-aware
analysis confirms **417 valid Swagger groups**, **53 unreachable** and
**26 non-read-visible false-positive groups** (79 total), with zero unresolved
graph edges. The earlier 278-valid/218-FP base-only analysis is superseded: it
omitted 139 genuine subtype groups. See [current graph/validity recovery](baseline-recovery.json)
and [current main report](migration.md). These are validity groups, not TypeSpec
matches, new warnings or rewritten raw observations.

## Detailed Causal Notes and Witnesses

- **All 11 Swagger-only projects contain 13 raw diagnostics / 13 file-independent keys**, independently summed from compact project receipts. The old 14 count was incorrect.
  - Eleven non-output keys are false positives under actual GET/PUT/POST response scope: Automation accessToken/refreshToken (2), AzureResilienceManagement skipToken (1), ResourceChanges/ResourceHistory request options (2), and shared MigrationGuidelineContext.contextKey in six Migrate projects (6). This is retained Swagger exposure evidence, not an invented candidate UsageFlags receipt.
  - Flux **BucketDefinition.accessKey is a valid response property**: GET list -> FluxConfigurationsList.value/items -> FluxConfiguration.properties -> FluxConfigurationProperties.bucket -> BucketDefinition. Its source is string | null, outside the TypeSpec builtin-string predicate; this is one confirmed nullable-output gap.
  - Flux **BucketPatchDefinition.accessKey is input-only**, a false-positive key, not a second output gap.
  - Thus the current disposition is **12 false-positive keys + one functional-gap key = 13**. All exact one-sided paths and the flux response chain are retained in [recovery](baseline-recovery.json). This original validity conclusion now participates in the complete403/417 exact recall; all14 required gaps remain in the current ledger.
- **TypeSpec-only population:** 25 projects contain 36 raw occurrences, not 54 grouped cases. The earlier source ledger describes 54 bare-key occurrences across the corpus (including overlapping projects), for example AIGatewayAlias/AppConfiguration/CognitiveServices. It explains the prefix-predicate difference but does not establish 54 additional valid TypeSpec-only groups.

### Actual discriminator-subtype witness: DataBox

The retained GET `/subscriptions/{subscriptionId}/providers/Microsoft.DataBox/jobs`
reaches JobResourceList -> JobResource -> JobProperties.details -> JobDetails.
The actual selected Swagger fields are:

```json
{
  "JobDetails": { "discriminator": "jobDetailsType" },
  "DataBoxDiskJobDetails": {
    "allOf": [{ "$ref": "#/definitions/JobDetails" }],
    "x-ms-discriminator-value": "DataBoxDisk",
    "properties": { "passkey": { "type": "string" } }
  }
}
```

These are selected actual fields, not a replacement document. JobDetails
advertises the concrete subtype; passkey is therefore a genuine response
property. The captured Swagger group at
`definitions.DataBoxDiskJobDetails.properties.passkey` is valid, not an
unreachable-definition false positive. The actual TypeSpec source also declares
`DataBoxDiskJobDetails extends JobDetails` and `passkey?: string`, with an authored
secret-prop suppression. That directive does not itself establish a captured
TypeSpec warning or exact pairing.

The corrected graph follows actual discriminator/allOf relationships, explicit
mappings and supported implicit named-subtype values. It does **not** expand
every arbitrary descendant of an external non-discriminator resource base.
The focused actual DataBox and negative arbitrary-descendant regressions retain
this distinction. All 139 newly recognized subtype groups, 1,371 graph relations,
source paths and the DataBox relationship are in [recovery](baseline-recovery.json).
No Swagger or TypeSpec execution was repeated; original raw hashes stay unchanged.

## Historical unfiltered Top Project Differences

| Project                                                                                                            | Swagger raw | Swagger paths | TypeSpec configured | TypeSpec suppressed | TypeSpec total | Swagger - TypeSpec |
| ------------------------------------------------------------------------------------------------------------------ | ----------: | ------------: | ------------------: | ------------------: | -------------: | -----------------: |
| `specification/sql/resource-manager/Microsoft.Sql/SQL`                                                             |         800 |            30 |                   0 |                  15 |             15 |               +785 |
| `specification/network/resource-manager/Microsoft.Network/Network/Network`                                         |         267 |            37 |                   0 |                  21 |             21 |               +246 |
| `specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement`                               |          19 |            19 |                   0 |                   6 |              6 |                +13 |
| `specification/iotoperations/resource-manager/Microsoft.IoTOperations/IoTOperations`                               |           1 |             1 |                   0 |                  12 |             12 |                -11 |
| `specification/botservice/resource-manager/Microsoft.BotService/BotService`                                        |          18 |            18 |                   0 |                   9 |              9 |                 +9 |
| `specification/web/resource-manager/Microsoft.Web/AppService`                                                      |          34 |            34 |                   0 |                  27 |             27 |                 +7 |
| `specification/certificateregistration/resource-manager/Microsoft.CertificateRegistration/CertificateRegistration` |           4 |             4 |                   0 |                   1 |              1 |                 +3 |
| `specification/compute/resource-manager/Microsoft.Compute/Compute/Compute`                                         |           5 |             5 |                   0 |                   2 |              2 |                 +3 |
| `specification/containerregistry/resource-manager/Microsoft.ContainerRegistry/RegistryTasks`                       |           9 |             9 |                   0 |                   6 |              6 |                 +3 |
| `specification/containerservice/resource-manager/Microsoft.ContainerService/fleet`                                 |           0 |             0 |                   0 |                   3 |              3 |                 -3 |
| `specification/datamigration/resource-manager/Microsoft.DataMigration/DataMigration`                               |           2 |             2 |                   0 |                   5 |              5 |                 -3 |
| `specification/devtestlabs/resource-manager/Microsoft.DevTestLab/DevTestLabs`                                      |           6 |             6 |                   0 |                   3 |              3 |                 +3 |
| `specification/eventgrid/resource-manager/Microsoft.EventGrid/EventGrid`                                           |           0 |             0 |                   0 |                   3 |              3 |                 -3 |
| `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/CloudFunction`                                 |           1 |             1 |                   0 |                   4 |              4 |                 -3 |
| `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/ContainerClusters`                             |           2 |             2 |                   0 |                   5 |              5 |                 -3 |

_Showing top 15 of 81 differing projects; full 490-project breakdown is in [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json)._

## Replay and Recovery

1. Recover the immutable shared Swagger baseline descriptor at `msyyc/azure-rest-api-specs` commit `2c35e1f6a7139768b03234983ad201d8fefa4d0b` (`.lintdiff-baselines/swagger-arm-20261117-6eeeaa99/baseline.json`) and fetch its checksummed release asset `swagger-arm-20261117-6eeeaa99.tar.gz` via `shared_baseline.py fetch`.
2. Check out `Azure/azure-rest-api-specs` at `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc` (or `msyyc/azure-rest-api-specs` ref `evidence/shared-swagger-baseline-20261117-source`).
3. Build and pack the 20-package official Azure (`0.74.0`) + core (`1.18.1`) closure from `Azure/typespec-azure` commit `216ccf8e69c96faa956791399edc4fe648bd70d9` (core `c2b1bf62972de761df5aefe4337d611dc5e25c34`).
4. Run `native-coverage.ts` from `packages/typespec-lintdiff` (on `feat/native-coverage-batch-evidence` at `9355a41850`) with `--baseline-run <verified-baseline> --baseline-policy frozen-reference --scope source --native-mode target-only --capture-suppressed true`.
5. Raw per-project counts and member observations are preserved in [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json).
