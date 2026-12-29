# Migration report: `ParametersInPost`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [ParametersInPost](https://github.com/Azure/azure-openapi-validator/blob/55717c46eebaa1e25b403510c9f131f3aaa395e9/packages/rulesets/src/spectral/functions/parameters-in-post.ts).
- **TypeSpec rules:** [no-query-in-post](https://github.com/Azure/typespec-azure/blob/620c969016b6b053e399266f6ccdb6d8b31e674d/packages/typespec-azure-resource-manager/src/rules/no-query-in-post.ts).
- **Implementation PR:** [Azure/typespec-azure#5281](https://github.com/Azure/typespec-azure/pull/5281)

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |                              Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | --------------------------------------: | -------------------------: | ---------------------------: |
|                            474 |                             474 | 100% (proposed Swagger baseline recall) |                         34 |                           63 |

## Why diagnostic counts differ

Groups retain actual document/version, project/POST route/query declaration. Only two source-proven AppService placeholder-label pairs are aligned; literals/query names and raw observations remain unchanged.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                           |
| -------------------------------- | ------: | -------: | ----------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |     474 |      474 | Independently valid actual declarations and exact concrete endpoint/query source/HTTP correspondence. |
| Swagger False positives          |       0 |        - | All original observations have actual declaration/document bindings.                                  |
| TypeSpec False Positives         |       - |        0 | Fixed findings have eligible endpoint/query targets; historical template artifacts were removed.      |
| Functional issues                |       0 |        0 | No confirmed missing captured current POST/query check.                                               |
| TypeSpec Improvements            |       - |        0 | No unmatched fixed context.                                                                           |
| Grouped cases (all observations) |     474 |      474 | 474 shared + zero one-sided on both sides.                                                            |
| Raw diagnostics                  |     726 |      474 | Network 286/34 and other projects 440/440; TypeSpec 0 configured + 474 captured suppressed.           |

Matching grouped totals do not imply individual diagnostics pair, and shared keys do not establish operation-level, path-level, or API-version-level parity.

## One-sided cases

Current sets have **0 Swagger-only**, **0 TypeSpec-only** and **474 shared** groups.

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

[Network repetition](../../evidence-details.md#network-repeated-validation-observations) accounts for 252 raw excess observations. The [HybridConnectivity repair](../../evidence-details.md#template-source-repair) removes two unexposed source-template warnings while preserving `listCredentials`/`listIngressGatewayCredentials` aliases and every invalid parameter/endpoint. For [Azure/typespec-azure#6468](https://github.com/Azure/typespec-azure/issues/6468), related with [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438).

_Comparison limits (non-additive):_ unprojected source versus latest-emitted version; two AppService label mappings are source identities, not exemptions. Suppressed findings are included, not hidden by configured zero.

## Function-level coverage

| Swagger behavior                                            | TypeSpec outcome and limit                                                                                                                      |
| ----------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| ARM POST query other than exact `api-version`               | **Covered in 474 captured contexts** — retained query declarations and exact source/HTTP targets establish the same check.                      |
| Template aliases, shared properties and inherited endpoints | **Repaired/preserved multiplicity** — six recorded regressions distinguish source artifacts, two parameters and independent concrete endpoints. |
| Exact case-sensitive exemption                              | **Preserved** — exact name compliant, `API-Version` warns in recorded canonical/injected controls.                                              |
| POST/provider scope, null/non-array Swagger parameters      | **Preserved typed-input boundary** — actual source/tests retain audience, severity/messages, targets and enablement.                            |

## Notes

- **Count basis:** independent valid POST/query declarations and exact endpoint matches, not raw totals or property-name-only normalization.
- **TypeSpec impact and files:** 34 compiling projects have scoped observed configured or captured suppressed diagnostics; 63 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4,338` is retained only as historical assessment provenance, not as an impacted-file count.
- **Percentage:** proposed baseline recall 474/(474+0) × 100 on the captured comparison only.
- **Difference:** 474 − 474 = 0 valid grouped findings.
- **Raw difference:** 726 − 474 = (286 − 34)+(440 − 440) = +252; Swagger-higher 252, TypeSpec-higher 0, absolute 252.
- **Population scope:** both before/fixed captures completed 490/490 ARM projects, zero failures/unassessed, no target exclusions.
- **Revisions and run policy:** source `620c969016b6b053e399266f6ccdb6d8b31e674d`, tree `d0dbd3f85c767ed0297db5c723b1fa16f948e6f6`, core `0c32d530fe090044ad1361ab6bc032e042c2b27a`, compiler 1.19.0, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`; old Swagger producer remains separate. No corpus/control rerun.
- **Validation:** [recorded checks](../../receipts/native-validation-summary.json) and [local review](../../receipts/final-local-development-review.json) passed; publication, A/B/current external CI and recovery remained pending at capture. No private consumer is assessed.
- **Evidence:** [main report](../../migration.md), [source/Swagger examples and provenance](../../evidence-details.md), [complete accounting](../../analysis/query-correspondence.json), [recount](../../report-refresh-counts.json).
