# Migration report: `no-query-in-post`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [ParametersInPost](https://github.com/Azure/azure-openapi-validator/blob/55717c46eebaa1e25b403510c9f131f3aaa395e9/packages/rulesets/src/spectral/functions/parameters-in-post.ts).
- **TypeSpec rules:** [no-query-in-post](https://github.com/Azure/typespec-azure/blob/620c969016b6b053e399266f6ccdb6d8b31e674d/packages/typespec-azure-resource-manager/src/rules/no-query-in-post.ts).
- **Implementation PR:** [Azure/typespec-azure#5281](https://github.com/Azure/typespec-azure/pull/5281)

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |                              Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | --------------------------------------: | -------------------------: | ---------------------------: |
|                            474 |                             474 | 100% (proposed Swagger baseline recall) |                         34 |                           63 |

These are actual invalid POST/query declaration contexts, not a ratio of diagnostic totals. All TypeSpec observations are captured suppressed findings; configured warnings alone would misleadingly show zero.

## Why diagnostic counts differ

The declared group retains project, selected document/version, POST route and serialized query declaration. Two AppService placeholder-label pairs are bound by the actual source/HTTP path parameters; literal segments, query names and raw occurrences are unchanged.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                                                                                   |
| -------------------------------- | ------: | -------: | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |     474 |      474 | Independently valid query declarations and actual concrete operation/query correspondence in [all 474 contexts](analysis/query-correspondence.json); no fuzzy path or property-name matching. |
| Swagger False positives          |       0 |        - | Every observation binds to an actual evaluated document and invalid query declaration. Repetition is not a false-positive category.                                                           |
| TypeSpec False Positives         |       - |        0 | Fixed observations retain actual eligible endpoints. The two historical unexposed source-template warnings were removed.                                                                      |
| Functional issues                |       0 |        0 | No confirmed required-behavior mismatch in the current captured contexts. Version/emission boundaries remain explicit.                                                                        |
| TypeSpec Improvements            |       - |        0 | No unmatched current POST/query context in this comparison.                                                                                                                                   |
| Grouped cases (all observations) |     474 |      474 | Each side is 474 shared + 0 one-sided exact declared contexts.                                                                                                                                |
| Raw diagnostics                  |     726 |      474 | Network contributes 286 observations for 34 declarations; all other projects contribute 440 on each side. TypeSpec is 0 configured + 474 captured suppressed.                                 |

Matching grouped totals do not imply individual diagnostics pair, and shared keys do not establish operation-level, path-level, or API-version-level parity beyond the explicitly evidenced checks.

## One-sided cases

The fixed capture contains **0 Swagger-only**, **0 TypeSpec-only** and **474 shared** groups.

| Disposition                       | Swagger-only | TypeSpec-only |
| --------------------------------- | -----------: | ------------: |
| **Swagger False positives**       |            0 |             0 |
| **TypeSpec False Positives**      |            0 |             0 |
| **Functional issues - Swagger**   |            0 |             0 |
| **Functional issues - TypeSpec**  |            0 |             0 |
| **TypeSpec Improvements**         |            0 |             0 |
| **Needs investigation**           |            0 |             0 |
| **Outside comparison scope**      |            0 |             0 |
| **Total (unique observed cases)** |        **0** |         **0** |

**Count mechanism:** [Network repeated validations](evidence-details.md#network-repeated-validation-observations) cause all 252 raw excess observations. All 726 observations have exact declaration bindings; 252 fallback-input observations are recovered from the retained project/version/URI/query evidence. SQL's three observations are three distinct declarations, not duplication.

**Resolved mechanism:** [HybridConnectivity template-source repair](evidence-details.md#template-source-repair) removes precisely two unexposed `ArmResourceActionSync` findings at `EndpointResource.tsp:138` and `:167` (476 → 474). Their concrete `listCredentials` and `listIngressGatewayCredentials` aliases remain diagnosed. Two parameters and two endpoints sharing a source property remain independently counted. For [Azure/typespec-azure#6468](https://github.com/Azure/typespec-azure/issues/6468), related with [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438).

_Comparison limit (non-additive):_ TypeSpec checks an unprojected source program; Swagger selects the latest emitted version. The two [AppService source-proven path-label renames](analysis/path-identifier-alignment.json) are comparison identities, not exemptions or count reductions.

## Function-level coverage

| Swagger behavior                                                    | TypeSpec outcome and limit                                                                                                                                                                                                                                                                                                                                                          |
| ------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Every query parameter other than exact `api-version` on an ARM POST | **Covered in the assessed population** — 474 actual declarations/endpoint checks; [source](https://github.com/Azure/typespec-azure/blob/620c969016b6b053e399266f6ccdb6d8b31e674d/packages/typespec-azure-resource-manager/src/rules/no-query-in-post.ts#L30-L51) and [retained declarations](analysis/swagger-declaration-proof.json).                                              |
| Project templates and inherited generic-interface operations        | **Repaired with endpoint multiplicity retained** — six regressions distinguish source-template artifacts from concrete endpoints; [tests](https://github.com/Azure/typespec-azure/blob/620c969016b6b053e399266f6ccdb6d8b31e674d/packages/typespec-azure-resource-manager/test/rules/no-query-in-post.test.ts), [control inventory](evidence-details.md#validation-and-test-claims). |
| Case-sensitive `api-version` exemption                              | **Preserved** — exact name is compliant; `API-Version` warns in canonical and installed-package controls.                                                                                                                                                                                                                                                                           |
| POST-only/provider audience; null/non-array Swagger parameter lists | **Preserved typed-input boundary** — non-ARM/non-POST controls are compliant; TypeSpec uses HTTP metadata rather than emitted JSON parsing. Messages, authored targets, severity and enablement are unchanged.                                                                                                                                                                      |

## Notes

- **Count basis:** each actual invalid POST/query declaration at an eligible endpoint is counted once. Validity follows independently from the original function and actual query declarations; matching additionally binds document/version, path, verb and source target.
- **TypeSpec impact and files:** 34 compiling projects have scoped observed configured or captured suppressed diagnostics; 63 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4,338` is retained only as historical assessment provenance, not as an impacted-file count.
- **Percentage:** proposed Swagger baseline recall = 474 / (474 + 0) × 100 for the evidenced POST/query comparison, including captured suppressed findings.
- **Difference:** 474 − 474 = 0 independently valid grouped findings.
- **Raw difference:** 726 − 474 = (286 − 34) + (440 − 440) = +252; Swagger-higher excess 252, TypeSpec-higher 0, absolute difference 252; [complete 490-project accounting](analysis/query-correspondence.json).
- **Population scope:** both saved before/fixed captures assessed 490/490 projects with no failures, unassessed projects, excluded target checks or introduced eligible endpoints. Historical coverage reports are not this baseline.
- **Revisions and run policy:** specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`, tested snapshot `5095842868a8ba0083cb4fdd16ad7c9bbe5f395f`, tree `d0dbd3f85c767ed0297db5c723b1fa16f948e6f6`, canonical source `620c969016b6b053e399266f6ccdb6d8b31e674d`, core `0c32d530fe090044ad1361ab6bc032e042c2b27a`, compiler 1.19.0. Saved Swagger producer/closure is distinct; [provenance](evidence-details.md#provenance-and-recovery).
- **Validation:** recorded package/ruleset/docs/artifact/before/fixed gates passed; [validation](receipts/native-validation-summary.json), [local review](receipts/final-local-development-review.json), [source binding](receipts/native-source-commit.json). Recorded publication, A/B GitHub reviews, current external CI and recovery remain pending. None is rerun or inferred by this report refresh; private diagnostics were not authorized.
- **Evidence:** [before](runs/cycle-0-before/coverage.json), [fixed](runs/cycle-0-fixed/coverage.json), [source/Swagger examples](evidence-details.md), [member note](members/ParametersInPost/migration.md), [deterministic refresh recount](report-refresh-counts.json). Scoped observed closure is not blanket equivalence or migration acceptance.
