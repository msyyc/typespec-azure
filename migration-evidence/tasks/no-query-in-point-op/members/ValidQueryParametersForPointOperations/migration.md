# Migration report: `ValidQueryParametersForPointOperations`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [ValidQueryParametersForPointOperations](https://github.com/Azure/azure-openapi-validator/blob/55717c46eebaa1e25b403510c9f131f3aaa395e9/packages/rulesets/src/spectral/functions/valid-query-parameters-for-point-operations.ts).
- **TypeSpec rules:** [no-query-in-point-op](https://github.com/Azure/typespec-azure/blob/c06bde4f3d7dbd6e3a4f913283c257b9f728cab3/packages/typespec-azure-resource-manager/src/rules/no-query-in-point-op.ts).
- **Implementation PR:** [Azure/typespec-azure#6482](https://github.com/Azure/typespec-azure/pull/6482)

This note compares completed `arm-staging-spectral` observations against the
original TypeSpec source-program capture. The immutable parent and all654
supplement payload hashes match. The coordinator's [public packet](https://github.com/msyyc/azure-rest-api-specs/releases/tag/migration-numeric-staging-20261229)
was freshly recovered and verified; all379 exact recovered query cases equal the
local analysis. No count-only correspondence assumption is used.

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |                       Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | -------------------------------: | -------------------------: | ---------------------------: |
|                            379 |                             395 | 100% (staging same-check recall) |                         67 |                          197 |

All379 executed Swagger findings have independently verified invalid query
declarations and match actual TypeSpec endpoint/query targets. This is the full
staging member denominator, not the former42-project subset. The additional16 valid source checks are six
removed-version cases and ten C#-scoped DeploymentStacks cases. See
[the complete relation](../../numeric-query-recovery/complete-query-correspondence.json).

## Why diagnostic counts differ

Groups retain project, concrete path, verb and serialized query. Every source
occurrence remains distinct, even when several share one property location.
Only fourteen existing source-proven GET path-slot label differences are aligned.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                                             |
| -------------------------------- | ------: | -------: | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |     379 |      379 | All379 valid executed Swagger checks match actual source/HTTP targets and retained declarations; complete same-check relation, not a raw-count minimum. |
| Swagger False positives          |       0 |        - | All379 executed findings have actual invalid query declarations, with no unassessed or ambiguous document binding.                                      |
| TypeSpec False Positives         |       - |        0 | All395 source checks have concrete point/query witnesses. Source-only SDK/version cases are not declared false positives or approved policy exceptions. |
| Functional issues                |       0 |        0 | No missing retained-wire check is demonstrated. Mixed-case api-version remains an explicit source-policy mismatch outside this corpus.                  |
| TypeSpec Improvements            |       - |        0 | Six removed-version and ten SDK-scoped source cases are comparison limits, not additional current-wire coverage.                                        |
| Grouped cases (all observations) |     379 |      395 | 379 shared+0 Swagger-only;379 shared+16 TypeSpec-only source groups, all exactly attributed.                                                            |
| Raw diagnostics                  |     379 |      395 | Completed selected-rule Spectral execution reports379 errors. TypeSpec records GET218, DELETE138, PUT30, PATCH9;395 configured+0 suppressed.            |

Matching grouped totals do not imply individual diagnostics pair, and shared keys
do not establish operation-level, path-level, or API-version-level parity.

## One-sided cases

The complete source/selected-wire sets have **0 Swagger-only**, **16 TypeSpec-only**
and **379 shared** cases. All staging observations and source targets are accounted for.

| Disposition                                                              | Swagger-only | TypeSpec-only |
| ------------------------------------------------------------------------ | -----------: | ------------: |
| **Swagger False positives**                                              |            0 |             0 |
| **TypeSpec False Positives**                                             |            0 |             0 |
| **Functional issues - Swagger**                                          |            0 |             0 |
| **Functional issues - TypeSpec**                                         |            0 |             0 |
| **TypeSpec Improvements**                                                |            0 |             0 |
| **Needs investigation**                                                  |            0 |             0 |
| **Outside comparison scope**                                             |            0 |            16 |
| &nbsp;&nbsp;Removed query properties or interfaces in unprojected source |            0 |             6 |
| &nbsp;&nbsp;Concrete C#-scoped DeploymentStacks endpoint/query cases     |            0 |            10 |
| **Total (unique observed cases)**                                        |        **0** |        **16** |

[Exact cases](../../numeric-query-recovery/cases.md) retain all source/property
chains and version states. DeploymentStacks has eight concrete source endpoints,
not six endpoints plus unexposed templates:40 warnings at five shared positions
remain40 source groups. Two C#-scoped endpoints explain its ten source-only cases.

The original template repair still removes877→395 unexposed-source warnings
while retaining concrete inherited endpoints; [the example](../../evidence-details.md#template-source-repair-example)
is unchanged. For [Azure/typespec-azure#6467](https://github.com/Azure/typespec-azure/issues/6467),
related with [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438).

_Comparison limits (non-additive):_218 GET findings overlap the production member
and must not be added again. TypeSpec accepts case variants of `api-version`;
Swagger exempts only the exact string. Source-only scope classification is not
approval to retire checks or change SDK lint policy.

## Function-level coverage

| Swagger behavior                              | TypeSpec outcome and limit                                                                                                                                                                                             |
| --------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Point GET/PUT/PATCH/DELETE query restrictions | **Complete assessed staging coverage** —379 executed same-check matches; all four verbs have source-function and real-corpus evidence.                                                                                 |
| Per-query/per-endpoint multiplicity           | **Preserved** —all395 distinct source identities, including40 DeploymentStacks occurrences, are retained without AST-site deduplication.                                                                               |
| Collection/providerless/POST exemptions       | **Source controls passed** —violating/compliant controls preserve the actual point-path and verb predicates.                                                                                                           |
| Exact api-version exception                   | **Source policy differs** —Swagger is case-sensitive, TypeSpec is case-insensitive; no matching mixed-case retained-wire violation occurs.                                                                             |
| Executed staging recall                       | **Measured** —379/379 valid original groups match; no failed/unassessed staging input or pending target remains. The public packet's fresh-recovery gate passed; broader policy/migration acceptance remains separate. |

## Notes

- **Count basis:**379 independently valid retained selected-wire cases and395 independently valid concrete source checks. All81 formerly pending wire cases and97 TypeSpec occurrences now have complete target attribution;16 source-only cases remain preserved.
- **TypeSpec impact and files:** 67 compiling projects have scoped observed configured or captured suppressed diagnostics; 197 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4,338` is retained only as historical assessment provenance, not as an impacted-file count.
- **Percentage:**staging same-check grouped-case recall =379/379×100, established by executed original findings, independent validity and exact source/HTTP matching. This is not full-policy equivalence.
- **Difference:**displayed Coverage totals give Swagger379−TypeSpec395=−16, explained by6 removed-version+10 C#-scoped source groups. The comparable selected-wire valid difference is379−379=0. These units remain separate; all395 source findings are preserved.
- **Raw difference:**379−395=−16; Swagger-higher excess0, TypeSpec-higher16, absolute difference16 across490 projects. These are the retained source-only cases, not missing Swagger checks. Production GET551−218=+333 remains separate.
- **Population scope:**the original full TypeSpec capture completed490/490 projects. Authorized metadata recovery compiled only25 missing-metadata projects, reproducing all97 original configured occurrences as multisets; no full490 capture or Swagger generation was dispatched.
- **Staging provenance:**supplement identity `ee0bfdb3aa588f877f54ebb8fcdf6dce0fa447ab3ee3901b7552d77594b96f4b`, parent `7eebd1aed4f40d8305c29be3ecbf6b4ee4585db2f4b3b1b4fe5c800fac7583d8`;490 projects/652 inputs all succeeded. Runtime Nodev26.5.0, rulesets2.2.6, Spectral1.23.1; producer `5d8e95100608e84f761a2f1169f0285a5faaac022a88bdd60ef63831961bd9dd`, lockfile `d8ce84ffd31d5878687673eaa0ff3e809ded5c4a23513d875750f024eb75191c`. This is direct selected-rule Spectral staging, not an AutoRest staging-config run or production refresh.
- **Revisions and run policy:**source `c06bde4f3d7dbd6e3a4f913283c257b9f728cab3`, core `0c32d530fe090044ad1361ab6bc032e042c2b27a`, compiler/HTTP1.19.0, ARM0.75.1, Nodev26.5.0, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`. All15 archived packages/2,925 payload files and491 pinned TypeSpec/configuration source blobs were verified. Process-local bindings resolve original source and JavaScript imports without changing current aliases or stores; no common216ccf/compiler1.18.1 capture was substituted.
- **Validation:**original18 controls, four runtime-binding regressions, six recovered-target controls and four completed-staging controls accompany the complete ledgers. Each original TypeSpec diagnostic multiset passed before metadata was admitted. [Saved installed controls](../../receipts/fixed-controls.json), [reviews](../../receipts/review-checkpoints.json) and [recovery](../../receipts/fresh-recovery.json) remain at their original scope. Completed staging execution and local654-file hash verification passed; the coordinator's public publication/fresh-recovery receipt passed, with independent exact query-case reanalysis.
- **Public recovery:**[verified release packet](https://github.com/msyyc/azure-rest-api-specs/releases/tag/migration-numeric-staging-20261229);608,499 bytes, SHA-256 `47857908493e1bde959e229ed487134eca3f9f861dee40a0b80d88cf08a2c0cb`. Manifest SHA-256 `5652213a421026ca63612ef4fb3e1c534f8d0fa54f1fe95c6e923862980f3ce1`;662 indexed files and three downloaded-input raw replays passed. All654 supplement payload hashes and all379 query/declaration/target records were independently checked after recovery. [Receipt](../../numeric-query-recovery/public-staging-recovery-receipt.json).
- **Metadata recovery:**[published metadata release](https://github.com/msyyc/typespec-azure/releases/tag/migration-numeric-query-metadata-20261229), [approved archive](https://github.com/msyyc/typespec-azure/releases/download/migration-numeric-query-metadata-20261229/query-metadata-20261229-5.zip),1,758,522 bytes, SHA-256 `a6529c21b5d0179f1e76d714f545fa0f2734ba83ded4282802ce2a1a4c98d484`, manifest SHA-256 `6d534b198eeb71cf217a7718cb43dd953162db441bf875f62858b462b3254898`. Fresh safe extraction203/all202 indexed hashes, all25 original97 diagnostic multisets, exact379 staging keys and2/40 representatives passed. This is Python-only saved-data replay, not another TypeSpec compilation. [Portable receipt](../../numeric-query-recovery/metadata-recovery.json).
- **Evidence:**[complete executed staging findings, declaration proofs and490-project accounting](../../numeric-query-recovery/staging-query-analysis.json), [complete count analysis](../../numeric-query-recovery/complete-query-analysis.json), [395 source targets](../../numeric-query-recovery/native-complete-metadata-ledger.json), [379 wire declarations](../../numeric-query-recovery/selected-wire-query-declarations.json), [code-backed cases](../../numeric-query-recovery/cases.md), [production member](../ParametersInPointGet/migration.md).
