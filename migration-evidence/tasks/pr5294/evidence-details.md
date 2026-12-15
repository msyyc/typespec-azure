# Evidence Details: `no-unsafe-patch-body-properties` (PR #5294)

## Per-member Swagger observations (487 projects)

| Swagger linter | Profile | Raw observations | Projects | Covered by TypeSpec (projects) | Swagger-only projects |
| --- | --- | ---: | ---: | ---: | ---: |
| `PatchBodyParametersSchema` | production | 715 | 97 | 95 | 2 |
| `ConsistentPatchProperties` | production | 150 | 26 | 26 | 0 |
| `UnSupportedPatchProperties` | production | 110 | 45 | 40 | 5 |
| `PatchPropertiesCorrespondToPutProperties` | staging | 1,314 | 335 | 111 | 224 |
| **Combined (all 4 rules, unnormalized)** | **prod + staging** | **2,289** | **361** | **133** | **228** |

Unique conservative keys across 487 projects: `1,171` Swagger file-independent keys vs. `1,020` TypeSpec unique source+message targets.

## TypeSpec diagnostics by check kind

| Check kind | Raw diagnostics | Unique source+message | Projects |
| --- | ---: | ---: | ---: |
| `required` | 478 | 398 | 78 |
| `default` | 443 | 390 | 71 |
| `missing` | 361 | 230 | 33 |
| `immutable` | 138 | 130 | 42 |
| `incompatibleType` *(from #5481)* | 4 | 1 | 1 |
| `missingBody` *(from #5481)* | 2 | 2 | 2 |
| `nonObjectBody` *(from #5481)* | 2 | 2 | 2 |
| `emptyBody` *(from #5481)* | 1 | 1 | 1 |
| `visibility` | 0 | 0 | 0 |
| **Total** | **1,429** | **1,020** | **133** |

Consolidating #5481 added `+16` verified true-positive diagnostics over the prior 3-rule run (`1,413 -> 1,429`, `131 -> 133` projects, `0` dropped projects, `0` TypeSpec-only projects): `4` `incompatibleType` (`MachineLearningServices` `models.tsp:5735`), `2` `missingBody` (`ProviderHub`, `Quota`), `2` `nonObjectBody` (`MachineLearningServices`, `OffAzure`), `1` `emptyBody` (`NetApp`), and `7` `default` in `OracleDatabase` from inherited `ResourceUpdateAsync` traversal, while eliminating `61` false positives from PR #5481's earlier draft.

## Staging false positives and overlaps

- `1,132` staging `PatchPropertiesCorrespondToPutProperties` observations stem from whole-schema `_.isEqual` comparisons (description-only, readOnly-in-PUT, benign partial-schema differences) across `224` Swagger-only projects (incl. `110` `awsconnector` projects).
- `148` staging membership observations overlap with production `ConsistentPatchProperties` / `UnSupportedPatchProperties` checks.
- `29` staging observations test value/format/bounds constraints outside the TypeSpec type-compatibility checker.
- `5` staging observations map directly to absorbed #5481 checks (`3` identity-map type mismatches + `2` missing bodies).
- Total staging partition: `1,132 + 148 + 29 + 5 = 1,314`.

## Deferred gaps

- `29` staging format/bounds constraint records (no JSON Schema constraint solver).
- `3` production synthetic-discriminator / optionality reports (tracked with version projection in [#5875](https://github.com/Azure/typespec-azure/issues/5875)).

## TypeSpec strictness and source scope

- `192` falsy/array defaults missed by Swagger's truthiness check (`185` prior + `7` newly caught via inherited `ResourceUpdateAsync` in `OracleDatabase`).
- `76` generic resource-lifecycle immutability findings outside the reserved root-field list.
- `24` recursive-reference descendants Swagger cannot traverse.
- `91` client-only / other-version source declarations (version projection tracked in [#5875](https://github.com/Azure/typespec-azure/issues/5875)).
- `21` representation-policy findings and `8` route/version scope findings (`192 + 76 + 24 + 91 + 21 + 8 = 412`).
