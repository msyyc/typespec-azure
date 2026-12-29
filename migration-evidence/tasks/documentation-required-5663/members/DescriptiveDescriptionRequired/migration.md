# Migration report: DescriptiveDescriptionRequired

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [DescriptiveDescriptionRequired](https://github.com/Azure/azure-openapi-validator/blob/e1b8b207a196cf2fc288593efec22e6e38ab98d5/packages/rulesets/src/spectral/az-common.ts#L398-L409).
- **TypeSpec rules:** [@azure-tools/typespec-azure-core/documentation-required](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-core/src/rules/require-docs.ts), only `empty`. See the [main report](../../migration.md).
- **Implementation PR:** [Azure/typespec-azure#5663](https://github.com/Azure/typespec-azure/pull/5663)

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |     Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | -------------: | -------------------------: | ---------------------------: |
|                              0 |                              10 | Not applicable |                          4 |                            9 |

Ten explicit-blank source/check groups produce 32 captured-suppressed events. Four have exact empty emitted counterparts; six have different retained documentation or source-only augmentation.

## Why diagnostic counts differ

The first six rows use grouped observations, not raw events. Equivalent cases use proven original rule/project/JSON-path relation groups; their TypeSpec endpoint count remains separately recorded. Partial cause categories overlap and are not an additive partition.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                                                                                          |
| -------------------------------- | ------: | -------: | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |       0 |        0 | No original member finding exists in this configured baseline; same-check common overlap is measured zero, not proof of compliance or 100% recall.                                                   |
| Swagger False positives          |       0 |        - | Zero observed original groups means no observed false-positive group; the selector limit does not prove compliance.                                                                                  |
| TypeSpec False Positives         |       - |        0 | Scoped source predicates and exact eligible owners establish validity independently; source-only checks are not false positives.                                                                     |
| Functional issues                |       0 |        4 | Four exact empty emitted operation/model descriptions expose Swagger's truthy-selector defect. Count affected groups, not engine bugs.                                                               |
| TypeSpec Improvements            |       - |        6 | Six source-only/replaced blank groups, not Swagger selector misses.                                                                                                                                  |
| Grouped cases (all observations) |       0 |       10 | 0 = 0 matched original endpoints + 0 unpaired original endpoints; 10 = 0 matched source endpoints + 10 unpaired source endpoints. These endpoints have different domains.                            |
| Raw diagnostics                  |       0 |       32 | Scoped configured plus captured suppressed diagnostics. [Signed cause accounting](../../documentation-causes.md) preserves repeated emitted references, actual source instances and member overlaps. |

Matching grouped totals do not imply individual diagnostics pair, and shared keys do not establish operation-level, path-level, or API-version-level parity.

## One-sided cases

The original observed set is empty under this member's executable Swagger predicate. Source findings are disposed below using their actual check and retained context; zero common groups does not establish recall.

| Disposition                                                                                          | Swagger-only | TypeSpec-only |
| ---------------------------------------------------------------------------------------------------- | -----------: | ------------: |
| **Swagger False positives**                                                                          |            0 |             0 |
| **TypeSpec False Positives**                                                                         |            0 |             0 |
| **Functional issues - Swagger**                                                                      |            0 |             4 |
| &nbsp;&nbsp;Exact empty operation/model descriptions skipped by the truthy selector                  |            0 |             4 |
| **Functional issues - TypeSpec**                                                                     |            0 |             0 |
| **TypeSpec Improvements**                                                                            |            0 |             6 |
| &nbsp;&nbsp;Network singleton/standard-resource documentation and ResourceHealth source augmentation |            0 |             6 |
| **Needs investigation**                                                                              |            0 |             0 |
| **Outside comparison scope**                                                                         |            0 |             0 |
| **Total (unique observed cases)**                                                                    |        **0** |        **10** |

Known source/retained-schema differences are in [reviewed source/schema cases](../../refresh-assessment.md). The five Network blank groups are resolved as additional source checks, not pending emission matches or 27 further selector failures. Version/source limits can overlap these endpoints and are not extra cases.

## Function-level coverage

| Swagger behavior                                                       | TypeSpec outcome and limit                                                                                                                                                                                                                                     |
| ---------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Truthy description selector followed by a blank-string predicate       | **Different and stronger source enforcement.** Empty emitted strings are skipped before Swagger's function runs; four selected operation/model witnesses retain that false negative. The original configured denominator is zero.                              |
| Explicit source blanks on model/property/parameter/union/enum surfaces | **Covered source checks.** Ten groups/32 semantic events. Six groups have no selected emitted blank counterpart; Network standard resource-name docs replace blanks and singleton keys become route literals. The 27 Network events are not 27 Swagger misses. |
| Blank status-code properties and exempt declarations                   | **Covered source predicate, with existing exemptions.** Blank checks run before name-quality exclusions. Focused canonical controls remain separate from corpus recall.                                                                                        |

## Notes

- **Count basis:** 0 independently valid original rule/project/JSON-path groups and 10 independently valid TypeSpec project/check/source-location groups; 0/32 scoped raw diagnostics. These are different endpoint domains, not a defect-count ratio.
- **TypeSpec impact and files:** 4 compiling projects have scoped observed configured or captured suppressed diagnostics; 9 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4342` is retained only as historical assessment provenance, not as an impacted-file count.
- **Percentage:** Not applicable. There are zero independently valid original findings under this member's actual configured Swagger predicate. No recall percentage exists; controls and additional source checks do not change that denominator.
- **Difference:** 0 - 10 = -10; same Coverage operands, with their distinct grouping domains retained.
- **Raw difference:** 0 - 32 = -32; [complete signed causal/member accounting](../../documentation-causes.md) separates repetition, still-unpaired name checks, default parameter checks and explicit blanks.
- **Captured channels:** 0 configured and 32 captured suppressed scoped source diagnostics. [Exact channel ledger](../../numeric-resolution/scoped-channels.json) verifies pure canonical source/check-location channels and original result hashes; library-filtered callbacks are neither channel.
- **Signed project accounting:** Swagger excess 0; TypeSpec excess 32; 486 equal-count projects. All 490 project rows are retained, including positive equal-count cases.
- **Population scope:** 490/490 successful ARM source programs, no capture failures. TypeSpec source programs are unprojected; correspondence edges use actual selected-version operations and visibility, then exact retained Swagger references and field/value identities. No version or visibility exclusion is inferred from an absent name.
- **Revisions and run policy:** assessed source `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, compiler 1.18.1, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`. The original Swagger producer remains separately pinned in [baseline descriptor](../../runs/native-20261118/baseline-descriptor.json). DataFactory's preflight recovered79cases;8named captures recovered43. [Selected Common dependency proofs](../../numeric-resolution/common-dependency-proof.json) resolve27Vmss cases. The two earlier prerequisite failures were BOM/hash-reader mismatches, not source drift. Separately authorized frozen-source isolated captures recovered4SecurityInsights and7SQL cases; pinned NodeHost source-text hashes, real package peers and original16-rule multisets passed before derived metadata. [Recovery packet](../../numeric-resolution/compact-metadata/manifest.json) retains old failures and both new attempts. No full corpus, production edit, package install, shared mutation or Swagger generation occurred.
- **Validation:** [identity and saved-evidence receipts](../../numeric-resolution/validation.json) cover focused correspondence/collision controls, retained six DOC regressions, arithmetic and report/link validation. Committed publication links and independent final acceptance remain coordinator gates; a local contract pass does not certify policy approval.
- **Evidence:** [exact correspondence](../../numeric-resolution/correspondence.json), [residual inventory](../../numeric-resolution/residual-original-groups.json), [source/schema examples and decisions](../../refresh-assessment.md), [source/member ledger](../../current-case-ledger.json).
- **Tracking:** [Azure/typespec-azure#6440](https://github.com/Azure/typespec-azure/issues/6440) is closed not-planned, not an approved retirement of discriminator-sibling missing-doc behavior. Preserve [Azure/azure-rest-api-specs#48090](https://github.com/Azure/azure-rest-api-specs/pull/48090) and the distinct [Azure/azure-rest-api-specs#48628](https://github.com/Azure/azure-rest-api-specs/pull/48628) follow-up. Their consumer SHA, CI, source-policy approval and acceptance limits stay separate.
