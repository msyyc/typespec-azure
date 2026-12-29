# Migration report: DescriptionMustNotBeNodeName

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [DescriptionMustNotBeNodeName / R3011](https://github.com/Azure/azure-openapi-validator/blob/e1b8b207a196cf2fc288593efec22e6e38ab98d5/packages/rulesets/src/native/legacyRules/DescriptionMustNotBeNodeName.ts).
- **TypeSpec rules:** [@azure-tools/typespec-azure-core/documentation-required](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-core/src/rules/require-docs.ts), only `uninformative`. See the [main report](../../migration.md) and [member matrix](../../refresh-assessment.md#owner-and-control-matrix).
- **Implementation PR:** [Azure/typespec-azure#5663](https://github.com/Azure/typespec-azure/pull/5663)

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |                              Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | --------------------------------------: | -------------------------: | ---------------------------: |
|                           7841 |                            8351 | 99.99% (same-check grouped-case recall) |                        149 |                          142 |

Only actual uninformative name-quality callbacks contribute these 8351 source/check groups. Missing-doc and explicit-blank checks belong to other slices.

## Why diagnostic counts differ

The first six rows use grouped observations, not raw events. Equivalent cases use proven original rule/project/JSON-path relation groups; their TypeSpec endpoint count remains separately recorded. Partial cause categories overlap and are not an additive partition.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                                                                                                                                                                         |
| -------------------------------- | ------: | -------: | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |    7840 |     7840 | Exactly 7840 original rule/project/JSON-path groups have a same-check source/schema witness, linked to 7200 TypeSpec source/check groups. 1 original groups and 1147 source name-check groups remain unpaired; emitted-document, reference and source multiplicities are preserved. |
| Swagger False positives          |       0 |        - | Independently valid original groups are retained; a missing source relationship is not a false-positive decision.                                                                                                                                                                   |
| TypeSpec False Positives         |       - |        0 | Scoped source predicates and exact eligible owners establish validity independently; source-only checks are not false positives.                                                                                                                                                    |
| Functional issues                |       1 |        0 | One original GroupQuotasEntity.properties name-quality check has an exact library-origin callback but no retained TypeSpec warning; it is a target-retention gap, not a suppression or wrong-name match. Count affected groups, not engine bugs.                                    |
| TypeSpec Improvements            |       - |        4 | Known subtotal: three source names versus qualified emitted definition names and one authored-operation name versus HTTP-method name. No complete additional-name total is guessed.                                                                                                 |
| Grouped cases (all observations) |    7841 |     8351 | 7841 = 7840 matched original endpoints + 1 unpaired original endpoints; 8351 = 7200 matched source endpoints + 1151 unpaired source endpoints. These endpoints have different domains.                                                                                              |
| Raw diagnostics                  |   88500 |     8355 | Scoped configured plus captured suppressed diagnostics. [Signed cause accounting](../../documentation-causes.md) preserves repeated emitted references, actual source instances and member overlaps.                                                                                |

Matching grouped totals do not imply individual diagnostics pair, and shared keys do not establish operation-level, path-level, or API-version-level parity.

## One-sided cases

The following table accounts for unpaired observed endpoints, not a claim that every pending endpoint is a proven one-sided defect. All 7840 original matched groups have explicit retained edges to 7200 source groups; no missing cross-pairs are invented.

| Disposition                                                                                    | Swagger-only | TypeSpec-only |
| ---------------------------------------------------------------------------------------------- | -----------: | ------------: |
| **Swagger False positives**                                                                    |            0 |             0 |
| **TypeSpec False Positives**                                                                   |            0 |             0 |
| **Functional issues - Swagger**                                                                |            0 |             0 |
| **Functional issues - TypeSpec**                                                               |            1 |             0 |
| &nbsp;&nbsp;Library-origin resource property callback is not retained by the compiler          |            1 |             0 |
| **TypeSpec Improvements**                                                                      |            0 |             4 |
| &nbsp;&nbsp;Exact qualified-definition and authored-operation name-quality source scopes       |            0 |             4 |
| **Needs investigation**                                                                        |            0 |          1147 |
| &nbsp;&nbsp;Unpaired source name-quality groups; source scope is not inferred from their names |            0 |          1147 |
| **Outside comparison scope**                                                                   |            0 |             0 |
| **Total (unique observed cases)**                                                              |        **1** |      **1151** |

Known source/retained-schema differences are in [reviewed source/schema cases](../../refresh-assessment.md). Four extra source-name scopes and one library-filtered original miss have concrete witnesses. All original enum relationships are decided. The 1147 unpaired source name groups retain separate source-policy/retained-emission decisions; no general source-policy approval follows.

## Function-level coverage

| Swagger behavior                                                                             | TypeSpec outcome and limit                                                                                                                                                                                                                                                                                         |
| -------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Normalized node-name/placeholder descriptions on model/property/enum/union/operation targets | **Covered on 7840 exact original groups.** Source owners and emitted nodes are linked through actual selected HTTP roots, visibility, references and literal enum identity; neither matching names nor matching counts creates an edge.                                                                            |
| Repeated inline parameter enum copies, standalone definitions and discriminated bodies       | **Completed original-scope attribution.** HTTP in/name/owner, actual selected namespace/dependency members and advertised discriminator plus retained allOf base references recover real copies. The sole unmatched original group is the confirmed Quota retention miss; no source-name cross-product is counted. |
| Ordinary authored property names versus JSON-encoded names, effective HTTP names and verbs   | **Different source policy remains visible.** Retained canonical controls distinguish source names from encoded names. No blanket source-policy approval is inferred from this report.                                                                                                                              |

## Notes

- **Count basis:** 7841 independently valid original rule/project/JSON-path groups and 8351 independently valid TypeSpec project/check/source-location groups; 88500/8355 scoped raw diagnostics. These are different endpoint domains, not a defect-count ratio.
- **TypeSpec impact and files:** 149 compiling projects have scoped observed configured or captured suppressed diagnostics; 142 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4342` is retained only as historical assessment provenance, not as an impacted-file count.
- **Percentage:** 99.99% (same-check grouped-case recall). Exact same-check recall is 7840/7841. All original groups have a completed same-check decision: 7840 matched and one confirmed library-filtered retention miss. No original correspondence is pending. This is not 9648/7841, a project-overlap score, or function-level coverage; stronger source-policy decisions remain separate.
- **Difference:** 7841 - 8351 = -510; same Coverage operands, with their distinct grouping domains retained.
- **Raw difference:** 88500 - 8355 = 80145; [complete signed causal/member accounting](../../documentation-causes.md) separates repetition, still-unpaired name checks, default parameter checks and explicit blanks.
- **Captured channels:** 7852 configured and 503 captured suppressed scoped source diagnostics. [Exact channel ledger](../../numeric-resolution/scoped-channels.json) verifies pure canonical source/check-location channels and original result hashes; library-filtered callbacks are neither channel.
- **Signed project accounting:** Swagger excess 81167; TypeSpec excess 1022; 360 equal-count projects. All 490 project rows are retained, including positive equal-count cases.
- **Population scope:** 490/490 successful ARM source programs, no capture failures. TypeSpec source programs are unprojected; correspondence edges use actual selected-version operations and visibility, then exact retained Swagger references and field/value identities. No version or visibility exclusion is inferred from an absent name.
- **Revisions and run policy:** assessed source `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, compiler 1.18.1, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`. The original Swagger producer remains separately pinned in [baseline descriptor](../../runs/native-20261118/baseline-descriptor.json). DataFactory's preflight recovered79cases;8named captures recovered43. [Selected Common dependency proofs](../../numeric-resolution/common-dependency-proof.json) resolve27Vmss cases. The two earlier prerequisite failures were BOM/hash-reader mismatches, not source drift. Separately authorized frozen-source isolated captures recovered4SecurityInsights and7SQL cases; pinned NodeHost source-text hashes, real package peers and original16-rule multisets passed before derived metadata. [Recovery packet](../../numeric-resolution/compact-metadata/manifest.json) retains old failures and both new attempts. No full corpus, production edit, package install, shared mutation or Swagger generation occurred.
- **Validation:** [identity and saved-evidence receipts](../../numeric-resolution/validation.json) cover focused correspondence/collision controls, retained six DOC regressions, arithmetic and report/link validation. Committed publication links and independent final acceptance remain coordinator gates; a local contract pass does not certify policy approval.
- **Evidence:** [exact correspondence](../../numeric-resolution/correspondence.json), [residual inventory](../../numeric-resolution/residual-original-groups.json), [source/schema examples and decisions](../../refresh-assessment.md), [source/member ledger](../../current-case-ledger.json).
- **Tracking:** [Azure/typespec-azure#6440](https://github.com/Azure/typespec-azure/issues/6440) is closed not-planned, not an approved retirement of discriminator-sibling missing-doc behavior. Preserve [Azure/azure-rest-api-specs#48090](https://github.com/Azure/azure-rest-api-specs/pull/48090) and the distinct [Azure/azure-rest-api-specs#48628](https://github.com/Azure/azure-rest-api-specs/pull/48628) follow-up. Their consumer SHA, CI, source-policy approval and acceptance limits stay separate.
