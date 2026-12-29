# Migration report: ParameterDescriptionRequired

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [ParameterDescriptionRequired](https://github.com/Azure/azure-openapi-validator/blob/e1b8b207a196cf2fc288593efec22e6e38ab98d5/packages/rulesets/src/spectral/az-common.ts#L410-L423).
- **TypeSpec rules:** [@azure-tools/typespec-azure-core/documentation-required](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-core/src/rules/require-docs.ts), operation-parameter `default`/`empty` checks only. [Main report](../../migration.md), [name member](../DescriptionMustNotBeNodeName/migration.md), and [blank member](../DescriptiveDescriptionRequired/migration.md) retain shared warnings once in the combined group.
- **Implementation PR:** [Azure/typespec-azure#5663](https://github.com/Azure/typespec-azure/pull/5663)

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |     Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | -------------: | -------------------------: | ---------------------------: |
|                              0 |                            1290 | Not applicable |                         47 |                          106 |

Eligible missing or explicitly blank operation.parameters checks contribute 1287 default groups and three blank groups. The eight uninformative parameter events belong only to the name member.

## Why diagnostic counts differ

The first six rows use grouped observations, not raw events. Equivalent cases use proven original rule/project/JSON-path relation groups; their TypeSpec endpoint count remains separately recorded. Partial cause categories overlap and are not an additive partition.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                                                                                          |
| -------------------------------- | ------: | -------: | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |       0 |        0 | No original member finding exists in this configured baseline; same-check common overlap is measured zero, not proof of compliance or 100% recall.                                                   |
| Swagger False positives          |       0 |        - | Zero observed original groups means no observed false-positive group; the selector limit does not prove compliance.                                                                                  |
| TypeSpec False Positives         |       - |        0 | Scoped source predicates and exact eligible owners establish validity independently; source-only checks are not false positives.                                                                     |
| Functional issues                |       0 |        0 | Zero confirmed affected original-global-parameter groups is a known subtotal; the object/string selector defect is preserved, not measured by all 1290 broader source groups.                        |
| TypeSpec Improvements            |       - |     1290 | 1290 missing/blank parameter source groups under an additional actual check.                                                                                                                         |
| Grouped cases (all observations) |       0 |     1290 | 0 = 0 matched original endpoints + 0 unpaired original endpoints; 1290 = 0 matched source endpoints + 1290 unpaired source endpoints. These endpoints have different domains.                        |
| Raw diagnostics                  |       0 |     1427 | Scoped configured plus captured suppressed diagnostics. [Signed cause accounting](../../documentation-causes.md) preserves repeated emitted references, actual source instances and member overlaps. |

Matching grouped totals do not imply individual diagnostics pair, and shared keys do not establish operation-level, path-level, or API-version-level parity.

## One-sided cases

The original observed set is empty under this member's executable Swagger predicate. Source findings are disposed below using their actual check and retained context; zero common groups does not establish recall.

| Disposition                                               | Swagger-only | TypeSpec-only |
| --------------------------------------------------------- | -----------: | ------------: |
| **Swagger False positives**                               |            0 |             0 |
| **TypeSpec False Positives**                              |            0 |             0 |
| **Functional issues - Swagger**                           |            0 |             0 |
| **Functional issues - TypeSpec**                          |            0 |             0 |
| **TypeSpec Improvements**                                 |            0 |          1290 |
| &nbsp;&nbsp;Eligible undocumented parameter source groups |            0 |          1287 |
| &nbsp;&nbsp;Network singleton-key blank parameter groups  |            0 |             3 |
| **Needs investigation**                                   |            0 |             0 |
| **Outside comparison scope**                              |            0 |             0 |
| **Total (unique observed cases)**                         |        **0** |      **1290** |

Known source/retained-schema differences are in [reviewed source/schema cases](../../refresh-assessment.md). Three Network blank parameter groups/22 events overlap the blank member and count once in the main union. Their selected singleton keys are literal route segments, not retained dynamic parameters. The broader source-parameter checks do not repair or approve the original object/string selector defect.

## Function-level coverage

| Swagger behavior                                                | TypeSpec outcome and limit                                                                                                                                                                                                                                                                    |
| --------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Global reusable-parameter description requirement               | **Different executable predicate.** The original selector sends objects to a string-only descriptive function. Zero original findings does not mean every emitted parameter is documented.                                                                                                    |
| Missing documentation on actual operation.parameters properties | **Additional valid source check.** Exact receiving/template/sourceProperty and eligible operation ownership establish 1287 default groups; unrelated default model/enum/operation checks stay excluded.                                                                                       |
| Explicitly blank eligible parameter docs                        | **Additional source check, counted once in the main union.** Three Network groups/22 events overlap the blank member. Selected singleton paths contain literal default segments and no corresponding dynamic key parameter. Eight uninformative parameter events belong only to name quality. |

## Notes

- **Count basis:** 0 independently valid original rule/project/JSON-path groups and 1290 independently valid TypeSpec project/check/source-location groups; 0/1427 scoped raw diagnostics. These are different endpoint domains, not a defect-count ratio.
- **TypeSpec impact and files:** 47 compiling projects have scoped observed configured or captured suppressed diagnostics; 106 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4342` is retained only as historical assessment provenance, not as an impacted-file count.
- **Percentage:** Not applicable. There are zero independently valid original findings under this member's actual configured Swagger predicate. No recall percentage exists; controls and additional source checks do not change that denominator.
- **Difference:** 0 - 1290 = -1290; same Coverage operands, with their distinct grouping domains retained.
- **Raw difference:** 0 - 1427 = -1427; [complete signed causal/member accounting](../../documentation-causes.md) separates repetition, still-unpaired name checks, default parameter checks and explicit blanks.
- **Captured channels:** 0 configured and 1427 captured suppressed scoped source diagnostics. [Exact channel ledger](../../numeric-resolution/scoped-channels.json) verifies pure canonical source/check-location channels and original result hashes; library-filtered callbacks are neither channel.
- **Signed project accounting:** Swagger excess 0; TypeSpec excess 1427; 443 equal-count projects. All 490 project rows are retained, including positive equal-count cases.
- **Population scope:** 490/490 successful ARM source programs, no capture failures. TypeSpec source programs are unprojected; correspondence edges use actual selected-version operations and visibility, then exact retained Swagger references and field/value identities. No version or visibility exclusion is inferred from an absent name.
- **Revisions and run policy:** assessed source `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, compiler 1.18.1, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`. The original Swagger producer remains separately pinned in [baseline descriptor](../../runs/native-20261118/baseline-descriptor.json). DataFactory's preflight recovered79cases;8named captures recovered43. [Selected Common dependency proofs](../../numeric-resolution/common-dependency-proof.json) resolve27Vmss cases. The two earlier prerequisite failures were BOM/hash-reader mismatches, not source drift. Separately authorized frozen-source isolated captures recovered4SecurityInsights and7SQL cases; pinned NodeHost source-text hashes, real package peers and original16-rule multisets passed before derived metadata. [Recovery packet](../../numeric-resolution/compact-metadata/manifest.json) retains old failures and both new attempts. No full corpus, production edit, package install, shared mutation or Swagger generation occurred.
- **Validation:** [identity and saved-evidence receipts](../../numeric-resolution/validation.json) cover focused correspondence/collision controls, retained six DOC regressions, arithmetic and report/link validation. Committed publication links and independent final acceptance remain coordinator gates; a local contract pass does not certify policy approval.
- **Evidence:** [exact correspondence](../../numeric-resolution/correspondence.json), [residual inventory](../../numeric-resolution/residual-original-groups.json), [source/schema examples and decisions](../../refresh-assessment.md), [source/member ledger](../../current-case-ledger.json).
- **Tracking:** [Azure/typespec-azure#6440](https://github.com/Azure/typespec-azure/issues/6440) is closed not-planned, not an approved retirement of discriminator-sibling missing-doc behavior. Preserve [Azure/azure-rest-api-specs#48090](https://github.com/Azure/azure-rest-api-specs/pull/48090) and the distinct [Azure/azure-rest-api-specs#48628](https://github.com/Azure/azure-rest-api-specs/pull/48628) follow-up. Their consumer SHA, CI, source-policy approval and acceptance limits stay separate.
