# Migration report: `APIVersionPattern`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`APIVersionPattern`](https://github.com/Azure/azure-openapi-validator/blob/e1b8b207a196cf2fc288593efec22e6e38ab98d5/docs/api-version-pattern.md).
- **TypeSpec rules:** [`arm-resource-invalid-version-format`](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/arm-resource-invalid-version-format.ts).
- **Implementation PR:**

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |     Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | -------------: | -------------------------: | ---------------------------: |
|                              0 |                               0 | Not applicable |                          0 |                            0 |

## Why diagnostic counts differ

The observed key is `(project, info.version JSON path)`. Validity is assessed
against the service's API version, not the version of an external common-types
document. No valid common overlap exists in this corpus.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                                      |
| -------------------------------- | ------: | -------: | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| Equivalent cases                 |       0 |        0 | Both valid sets are empty; this is not evidence of recall.                                                                                       |
| Swagger False positives          |       3 |        - | All three observed keys concern external `common.json` with `info.version: "1.0"`, not the service API version.                                  |
| TypeSpec False Positives         |       - |        0 | No configured or captured suppressed findings.                                                                                                   |
| Functional issues                |       0 |        0 | No corpus finding establishes a missing check. Calendar/year and suffix differences remain semantic boundaries below, not three service defects. |
| TypeSpec Improvements            |       - |        0 | No additional corpus findings.                                                                                                                   |
| Grouped cases (all observations) |       3 |        0 | Three separate project/path keys, before validity filtering.                                                                                     |
| Raw diagnostics                  |       3 |        0 | One Swagger occurrence per affected project; TypeSpec is `0` configured plus `0` captured suppressed.                                            |

Matching grouped totals do not imply individual diagnostics pair, and shared keys
do not establish operation-level, path-level, or API-version-level parity.

## One-sided cases

There are three Swagger-only observed keys and no TypeSpec-only keys.

| Disposition                                                                       |                                                                                                                                                                                    Swagger-only | TypeSpec-only |
| --------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------: | ------------: |
| **Swagger False positives**                                                       |                                                                                                                                                                                               3 |             0 |
| &nbsp;&nbsp;Referenced common-types document version, rather than service version | [3](https://github.com/msyyc/typespec-azure/blob/34ead6d15afc99261249e195c979148f5aa88cc5/migration-evidence/tasks/api-version-pattern/evidence-details.md#detailed-causal-notes-and-witnesses) |             0 |
| **TypeSpec False Positives**                                                      |                                                                                                                                                                                               0 |             0 |
| **Functional issues - Swagger**                                                   |                                                                                                                                                                                               0 |             0 |
| **Functional issues - TypeSpec**                                                  |                                                                                                                                                                                               0 |             0 |
| **TypeSpec Improvements**                                                         |                                                                                                                                                                                               0 |             0 |
| **Needs investigation**                                                           |                                                                                                                                                                                               0 |             0 |
| **Outside comparison scope**                                                      |                                                                                                                                                                                               0 |             0 |
| **Total (unique observed cases)**                                                 |                                                                                                                                                                                           **3** |         **0** |

The actual affected projects are **Compute**, **ComputeDisk**, and
**ComputeGallery**. The old main report's Authorization/SecurityInsights project
list contradicts its committed detailed evidence and raw member observations.
The retained documents have service versions `2026-04-01`, `2026-03-02`, and
`2026-03-03`; each diagnostic's range instead points to `"1.0"` in the referenced
common-types file. This cause maps to Swagger False positives, not a TypeSpec
missing-format check.

## Function-level coverage

| Swagger behavior                               | TypeSpec outcome and limit                                                                                                                                                                                                                                                                    |
| ---------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Date-shaped API versions and malformed strings | **Covered in controls.** The assessed rule checks every declared version enum value; canonical tests accept date/suffix values and reject malformed strings and numeric values.                                                                                                               |
| Calendar month/day bounds and a `20xx` year    | **Different.** The TypeSpec regex is `^[\d]{4}-[\d]{2}-[\d]{2}(-[\w]+(\.\d+)?)?$`; it accepts `2026-13-45` and `1842-07-04`. The recorded synthetic controls expose this boundary. A required stricter policy needs an ARM guideline-owner decision; this report does not approve retirement. |
| Suffix restricted to preview                   | **Different.** TypeSpec accepts word suffixes and optional numeric suffix versions, including `-alpha.1` and `-publicpreview`. Do not infer Swagger equivalence from zero service hits.                                                                                                       |
| No version metadata                            | **Outside this rule's predicate.** `getVersion` returning no map produces no warning. `require-versioned` is related ownership, not measured coverage in this selected-rule run.                                                                                                              |

## Notes

- **Count basis:** Independently valid groups are `0 / 0`; observed keys are `3 / 0`. All three false positives are excluded only from valid totals.
- **Difference:** Valid groups `0 - 0 = 0`.
- **Raw difference:** `3 - 0 = +3`.
- **Percentage:** Not applicable: zero genuine Swagger violations. The recorded eight synthetic controls test behavior, not corpus recall.
- **TypeSpec impact and files:** 0 compiling projects have scoped observed configured or captured suppressed diagnostics; 0 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4338` is retained only as historical assessment provenance, not as an impacted-file count.
- **Population scope:** All 490 ARM projects assessed, zero failures; source-program TypeSpec versus selected-version Swagger, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`.
- **Revisions and run policy:** Candidate `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, compiler `1.18.1`, Azure packages `0.74.0`; baseline `swagger-arm-20261117-6eeeaa99`, `frozen-reference`.
- **Validation:** Historical capture reports exhaustive suppression reconciliation with zero unmatched configured findings. The assessed [source and canonical tests](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/test/rules/arm-resource-invalid-version-format.test.ts) were inspected for this report-only refresh; no tests or corpus were rerun. The recorded eight-control execution has no separate control receipt in this evidence branch.
- **Evidence:** [Detailed witnesses](https://github.com/msyyc/typespec-azure/blob/34ead6d15afc99261249e195c979148f5aa88cc5/migration-evidence/tasks/api-version-pattern/evidence-details.md), [raw member observations](https://github.com/msyyc/typespec-azure/blob/34ead6d15afc99261249e195c979148f5aa88cc5/migration-evidence/tasks/api-version-pattern/runs/batch-20261215/coverage.json), and [manifest](https://github.com/msyyc/typespec-azure/blob/34ead6d15afc99261249e195c979148f5aa88cc5/migration-evidence/tasks/api-version-pattern/runs/batch-20261215/manifest.json). The newer explanatory Swagger source link does not replace the frozen producer.
