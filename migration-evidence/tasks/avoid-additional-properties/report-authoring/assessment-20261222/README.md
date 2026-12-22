# Offline validity and correspondence assessment

This assessment reuses frozen C2/003 and attribution005/class006. It does not
compile TypeSpec, regenerate Swagger, run either linter, dispatch CI, change
rule code, or resume the paused implementation workflow. Original raw scope
decisions and observations remain unchanged.

The [main report](../../migration.md) separates independently established
validity from matching. The [summary](summary.json) and compressed
[complete key/edge ledger](case-ledger.json.gz) retain every counted key and
original observation ID. The roughly 0.5 MB compressed ledgers are derived
accounting, not copied source bodies, packages or baseline datasets.

## Independent validity

| Measurement                                          | Established result                                                                                                                |
| ---------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------- |
| Swagger observed keys                                | 1,121                                                                                                                             |
| Swagger confirmed valid keys                         | 1,117: 1,108 dictionary-schema checks and nine documented literal-name checks                                                     |
| Swagger validity pending                             | Four exact external/predefined-reference keys                                                                                     |
| TypeSpec observed keys                               | 1,865                                                                                                                             |
| TypeSpec confirmed valid keys                        | 1,065: 1,057 with retained semantic/wire or reviewed source evidence, plus eight independently confirmed active-source union keys |
| TypeSpec additional validity pending                 | 13 keys; maximum valid total 1,078                                                                                                |
| TypeSpec keys outside the original comparison policy | 787, not a false-positive total                                                                                                   |
| Impacted compiled projects                           | 374 of 490; includes excluded and pending captured findings                                                                       |
| Spec-owned input files                               | 4,338 unique `.tsp` files in the frozen project snapshots                                                                         |

Swagger keys are `(project, rule, literal JSON path)`, without the input-file
component. TypeSpec keys are `(project, retained sourceFile, line, column, rule,
message)`. These units are neither individual defects nor interchangeable
locations. A group is confirmed when at least one actual valid violation has
been established; an uncertain occurrence does not erase another valid witness.

All 1,964 TypeSpec occurrences remain. The frozen ledger still has 1,113
included, 825 excluded and 26 unassessed scope occurrences. Scope inclusion,
source validity and exact cross-linter pairing are separate assessments.
The 26 scope-pending occurrences occupy 24 retained keys: three keys already
have ordinary valid witnesses, and eight further keys gain independent
active-source validity below. This leaves 13 additional validity-pending keys,
not 26 unknown groups.

Twenty-five copied-owner occurrences occupy four keys. Each key also has an
ordinary exact semantic/wire witness. This confirms those groups without
approving every extra warning or deduplicating any raw occurrence.

### Active-source union evidence

Seven configuration-manager fields and one configurations field have
`string | Record<unknown>` in the captured compiler metadata. Their direct
selected Swagger properties contain descriptions/read-only annotations but
do not expose a truthy `additionalProperties` check.

Their validity does not need to wait for complete wire matching. For both
services, the frozen `main.tsp` declares `2026-06-01` as the last version,
after the recorded `2026-05-01-preview` type change. The selected enum member,
service namespace, active property state, current Record branch, actual direct
property presence and file hashes are checked by the offline helper.
The current source type is therefore active at the selected latest version,
not merely a newer unprojected type being credited to an older API.

This proves eight source-policy findings. It does **not** prove that every
generated/canonical representation is absent, create an exact pairing, or
establish eight unique additional violations. The raw scope ledger is not
rewritten as eight exclusions or inclusions.

## Literal-name behavior

The earlier report called nine selected `properties` maps false positives
because they are not schema nodes. That interpretation is withdrawn.
The [original requirement](https://github.com/Azure/azure-openapi-validator/blob/55717c46eebaa1e25b403510c9f131f3aaa395e9/docs/avoid-additional-properties.md)
explicitly declares a property named `additionalProperties` invalid, and its
example includes that literal property name.

The [source selector](https://github.com/Azure/azure-openapi-validator/blob/55717c46eebaa1e25b403510c9f131f3aaa395e9/packages/rulesets/src/spectral/az-arm.ts#L304-L321)
also selects a containing properties map when that field's value is a truthy
schema object. This can happen even when the field's own type is scalar and
there is no dictionary-type violation in its value.

The [selected TypeSpec source](https://github.com/Azure/typespec-azure/blob/5c78ca491d810a3fbefbcd8e4fc43b76031c82a4/packages/typespec-azure-resource-manager/src/rules/arm-no-record.ts)
checks the value type in `modelProperty`; `containsRecord` rejects scalar types
without inspecting the property name. This is a distinguishing source-code
argument, **not an executed new compiler or Swagger control**.

The nine captured checks are one Network key, two SecurityInsights keys and
six other keys listed in the full ledger. They remain valid under the published
literal-name contract until an explicit policy decision narrows or retires it.
The selected rule does not independently enforce that predicate.
No new JSON-key naming rule is proposed here, and a dictionary warning on the
same field is not automatic equivalent-predicate credit.

## Reference applicability

The original documentation permits predefined references such as common-types.
Four exact keys therefore need an explicit applicability/ownership decision,
not automatic validity or false-positive classification:

| Project                   | Literal key                                                                                                      | Raw occurrences |
| ------------------------- | ---------------------------------------------------------------------------------------------------------------- | --------------: |
| Compute                   | `definitions.UserAssignedIdentities` in the retained shared `common-types/v1/common.json`                        |               1 |
| ComputeDisk               | The same shared definition under its own compiled project                                                        |               1 |
| ComputeGallery            | The same shared definition under its own compiled project                                                        |               1 |
| Security/BatchPricingsAPI | `definitions.Extension.properties.additionalExtensionProperties` behind the authored empty `@useRef` placeholder |               2 |

The precise question is whether each node is within the documented
predefined-reference exception for the assessed API contract. If it is allowed,
it is not a missing TypeSpec violation. If it is not allowed, identify the
responsible source/policy check without crediting unrelated `tags` or lowercase
identity warnings. Original `input-fallback` provenance is preserved even where
an exact retained shared file corroborates the schema.

These are four keys and five raw occurrences. The full ledger contains their
case IDs; [historical literal source/schema evidence](../../evidence-details.md#shared-and-external-schema-responsibility)
remains available.

## Correspondence and bounds

The recorded semantic dictionary/reference witnesses establish
**1,025 Swagger-key to 1,001 TypeSpec-key** coverage through a many-edge relation.
No exact raw-occurrence or semantic-owner bijection is invented.

| Recorded relation disposition                                             | Swagger keys | TypeSpec keys |
| ------------------------------------------------------------------------- | -----------: | ------------: |
| Paired by eligible same-check witnesses                                   |        1,025 |         1,001 |
| Confirmed dictionary/source keys awaiting pairing                         |           83 |            64 |
| Valid literal-name checks not independently enforced by the selected rule |            9 |             0 |
| Validity/applicability pending                                            |            4 |            13 |
| Captured keys outside the common policy                                   |            0 |           787 |
| All observed keys                                                         |        1,121 |         1,865 |

The 64 confirmed TypeSpec keys awaiting pairing are 56 retained reviewed
dictionary cases plus eight active-source union keys. An unpaired key is not
automatically an independent missed or additional violation.

The conservative **predicate-aligned key coverage** interval uses exact
fractions `1025/1121 .. 1108/1117`, displayed outward as **91.43%-99.20%**.
The minimum uses the confirmed matches and maximum possible valid denominator.
For the maximum, all 83 other confirmed valid dictionary keys could eventually
pair, but the nine distinct literal-name checks are not independently enforced
by the selected rule. The four reference-validity decisions can change the
denominator; they are not silently counted as valid or false.

This is not operation/path/version-level recall or full functional equivalence.
The per-engine valid-key count difference is `[1117,1121] - [1065,1078]`,
or **39-56**, not a count of independent missing defects.

## Remaining questions

These counts concern **raw scope-pending occurrences**, including keys whose
validity is already independently known. The final column counts additional
validity-pending keys, not raw occurrences. Exact positions, owner identities,
API versions, selected-schema probes and case IDs are in the summary.

| Project                   | Scope-pending occurrences | Distinct retained keys | Additional validity-pending keys | Exact remaining evidence                                                                                                                                                      |
| ------------------------- | ------------------------: | ---------------------: | -------------------------------: | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| ContainerApps             |                         2 |                      2 |                                2 | Selected operation/schema ownership for `Object` and `DaprSubscriptionProperties.metadata`; their computed definitions are absent.                                            |
| Compute/Bulkactions       |                         4 |                      2 |                                2 | Selected serialization of `baseProfile` and `resourceOverrides` for both ResourceProvision payload owners; historical type data alone does not identify their emitted owners. |
| ContainerService/aks      |                         1 |                      1 |                                0 | Actual emitted owner of the copied `AgentPoolManagedClusterAgentPoolProfileProperties.nodeLabels`; another ordinary finding already establishes this retained key's validity. |
| DataFactory               |                         1 |                      1 |                                1 | Concrete selected use/serialization of the generic `Dfe` dictionary variant, not a guessed `Dfe` definition.                                                                  |
| Discovery                 |                         2 |                      2 |                                1 | Actual update-body serialization of `ToolUpdateProperties.environmentVariables` and shared `definitionContent`; source ancestry is not a complete emitted-owner relation.     |
| Edge/configurationmanager |                         7 |                      7 |                                0 | Source validity is confirmed by latest-version/type-history evidence; actual generated/canonical Record-branch representations remain unpaired.                               |
| Edge/configurations       |                         1 |                      1 |                                0 | The same distinction for `DynamicConfigurationVersionProperties.values`: valid active source type, incomplete exact wire pairing.                                             |
| EventHub                  |                         1 |                      1 |                                1 | Actual serialized owner/reference behavior for the anonymous create-response `tags` target, with exact version/name guards; spelling alone does not settle it.                |
| HybridAks                 |                         1 |                      1 |                                0 | Actual owner relation for `AgentPoolProfile.nodeLabels`; another captured semantic frame already proves this key valid.                                                       |
| Migrate/Waves             |                         2 |                      2 |                                2 | Selected owning service/operation/schema relations for `MigrateProjectProperties.summary` and `ProjectSummary.extendedSummary`.                                               |
| ResourceConnector         |                         2 |                      2 |                                2 | Selected list-keys response/schema relation for `ApplianceListKeysResults.artifactProfiles` and `sshKeys`; do not adopt similar names.                                        |
| DeploymentStacks          |                         2 |                      2 |                                2 | Actual inline/generic parent serialization for `DeploymentStacksChangeDelta<Record<unknown>>.before` and `.after`; stripping type arguments is not identity.                  |
| Total                     |                        26 |                     24 |                               13 | Three retained keys have ordinary valid witnesses and eight further keys have active-source validity.                                                                         |

These are named gaps in saved ownership/serialization evidence, not unreadable
diagnostics or permission to force a number. The smallest next capture, if
separately authorized, is selected-service/selected-version owner and operation
metadata for these named targets, retaining source ancestry and concrete
generic/union identities. It is not a new whole-corpus or Swagger run.
Reference exceptions and the literal-name policy need their own policy owners,
not more repeated counts.

## File inventory

The sealed dataset metadata has a complete `projects[].typespecFiles` manifest
for all 490 project snapshots. Filtering `.tsp` and deduplicating yields
**4,338 snapshot paths and 4,338 original project source paths**.
Each file body is checked against the sealed baseline file-hash index.

This is a scoped project-input inventory. It excludes installed libraries and
the generator-excluded `.git`, `dist`, `node_modules`, `preview`, `stable`,
`temp` and `tsp-output` directories. Shared imports inside a snapshot are
counted there; imports outside all snapshots and the full compiler/library
closure are not claimed. Neither diagnostic-source counts nor a partial lexical
catalog replaces this inventory.

The baseline's logical identity is
`7eebd1aed4f40d8305c29be3ecbf6b4ee4585db2f4b3b1b4fe5c800fac7583d8`.
The helper verifies its producer-compatible JSON identity, then only the
needed Swagger files and the 4,338 input files. It does not copy, unpack or
rehash every one of the baseline's 99,960 bodies.

## Offline reproduction

Use the existing verified immutable inputs:

- [C2/003 archive](https://github.com/msyyc/typespec-azure/releases/download/evidence-arm-no-record-6460-003-20261221-5c78ca491d81/arm-no-record-6460-full-native-003-5c78ca491d81.tar.gz), SHA-256 `664befed33f067f97ef681fcf39c19bf1f2f8be92da693d634319d39dabea105`.
- [Attribution005 archive](https://github.com/msyyc/typespec-azure/releases/download/evidence-arm-no-record-attribution-005-20261221-26ca62344f10/arm-no-record-6460-attribution-005-26ca62344f10.tar.gz), SHA-256 `402fae41cb4a588a22b1d0d24e47aa5376c6aea8e3f4aa9c1e740dfa6628e966`.
- The existing recovered baseline run and dataset from the [pinned discovery descriptor](https://github.com/msyyc/azure-rest-api-specs/blob/2c35e1f6a7139768b03234983ad201d8fefa4d0b/.lintdiff-baselines/swagger-arm-20261117-6eeeaa99/baseline.json). Use its original sealed `baseline.json`, not a guessed or moving replacement.

From the task directory containing `migration.md`, run the stdlib-only helper
with Python 3.12+ and a new output directory:

```powershell
python -B report-authoring\reassess.py `
  --archive-003 "<verified-003-archive>" `
  --archive-005 "<verified-005-archive>" `
  --baseline "<verified-baseline-run>\baseline.json" `
  --dataset "<verified-baseline-run>\dataset" `
  --output "<new-output-directory>" `
  --verify-published report-authoring\assessment-20261222
```

The helper reads fixed archive members without extraction, verifies the sealed
baseline identity and input hashes, reconstructs all 1,121 Swagger and 1,865
TypeSpec keys, confirms source/wire edges, checks active-source version proofs,
and regenerates every summary, project, key/edge and input-inventory JSON value.
Gzip keeps the two large derived arrays compact; no baseline or source payload
is duplicated here.

The [generated receipt](generated-receipt.json) preserves the original exporter
hashes. The [published receipt](published-receipt.json) separately records actual
published bytes and canonical JSON identities after intentional text formatting.
Replay requires exact published byte hashes and complete regenerated JSON
equality. It does not falsely claim that formatter-normalized text is byte-equal
to the unformatted exporter text.

This assessment does not turn historical C2 package/fixture tests into new runs,
clear the source A4/3 pause, run checkpoint B, approve a policy retirement, or
make the distinct red postmerge consumer suite green.
