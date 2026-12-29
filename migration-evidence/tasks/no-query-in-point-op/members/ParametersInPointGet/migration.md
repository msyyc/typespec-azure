# Migration report: `ParametersInPointGet`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [ParametersInPointGet](https://github.com/Azure/azure-openapi-validator/blob/55717c46eebaa1e25b403510c9f131f3aaa395e9/packages/rulesets/src/spectral/functions/parameters-in-point-get.ts).
- **TypeSpec rules:** [no-query-in-point-op](https://github.com/Azure/typespec-azure/blob/c06bde4f3d7dbd6e3a4f913283c257b9f728cab3/packages/typespec-azure-resource-manager/src/rules/no-query-in-point-op.ts).
- **Implementation PR:** [Azure/typespec-azure#6482](https://github.com/Azure/typespec-azure/pull/6482)

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |                              Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | --------------------------------------: | -------------------------: | ---------------------------: |
|                            218 |                             218 | 100% (proposed Swagger baseline recall) |                         42 |                          130 |

## Why diagnostic counts differ

Groups retain project/GET route/serialized query. Fourteen source-proven DevTestLabs route-slot labels are aligned without changing literal segments or query names.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                            |
| -------------------------------- | ------: | -------: | -------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |     218 |      218 | Actual invalid query declarations and concrete HTTP/source targets establish independent validity and exact same-check correspondence. |
| Swagger False positives          |       0 |        - | All 218 declaration groups are valid; repeated inputs are not false positives.                                                         |
| TypeSpec False Positives         |       - |        0 | Every fixed GET finding has an exposed endpoint/query witness.                                                                         |
| Functional issues                |       0 |        0 | No confirmed missing current captured GET check; case/scope limits remain separate.                                                    |
| TypeSpec Improvements            |       - |        0 | No unmatched current GET/query context.                                                                                                |
| Grouped cases (all observations) |     218 |      218 | 218 shared + zero one-sided on both sides; 161 path-only keys would merge 57 query checks.                                             |
| Raw diagnostics                  |     551 |      218 | Network 359/26 plus other projects 192/192; TypeSpec 218 configured, zero suppressed.                                                  |

Matching grouped totals do not imply individual diagnostics pair, and shared keys do not establish operation-level, path-level, or API-version-level parity.

## One-sided cases

Current production sets have **0 Swagger-only**, **0 TypeSpec-only** and **218 shared** groups.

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

[Network repeated observations](../../evidence-details.md#network-repeated-validation-observations) account for all 333 raw excess. The [template repair example](../../evidence-details.md#template-source-repair-example) retains exposed aliases while removing 200 historical GET warnings and 482 across all verbs; no keys were introduced. For [Azure/typespec-azure#6467](https://github.com/Azure/typespec-azure/issues/6467), related with [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438).

_Comparison limits (non-additive):_ unprojected source/latest-emitted scope; TypeSpec accepts case variants of `api-version`, unlike Swagger. No staging supplement is inferred from this production member.

## Function-level coverage

| Swagger behavior                                   | TypeSpec outcome and limit                                                                                                                  |
| -------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- |
| Point GET query other than exact `api-version`     | **Covered in 218 captured contexts** — [actual declaration/operation proof](../../analysis/query-correspondence.json); case policy differs. |
| Point paths and collection/providerless exceptions | **Preserved source/control behavior** — actual source/tests and existing eight declarations were inspected; no new exemption or activation. |
| Template aliases and inherited endpoints           | **Repaired with per-endpoint/per-query multiplicity** — six recorded regressions and installed controls, not source-location deduplication. |
| Staging-only broader verbs                         | **Not measured by this member** — [separate staging member](../ValidQueryParametersForPointOperations/migration.md).                        |

## Notes

- **Count basis:** independent invalid GET/query declarations plus actual source/HTTP correspondence, not total equality or path-only grouping.
- **TypeSpec impact and files:** 42 compiling projects have scoped observed configured or captured suppressed diagnostics; 130 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4,338` is retained only as historical assessment provenance, not as an impacted-file count.
- **Percentage:** proposed baseline recall 218/(218+0) × 100, only for recorded GET/query contexts.
- **Difference:** 218 − 218 = 0 valid grouped findings.
- **Raw difference:** 551 − 218 = (359 − 26)+(192 − 192) = +333; Swagger-higher 333, TypeSpec-higher 0, absolute 333.
- **Population scope:** both before/fixed captures assessed 490/490 ARM projects, zero failures/unassessed; production GET only.
- **Revisions and run policy:** source `c06bde4f3d7dbd6e3a4f913283c257b9f728cab3`, tree `4d6d611dd6cb1d48499e24acea8cf84f1f919863`, core `0c32d530fe090044ad1361ab6bc032e042c2b27a`, compiler 1.19.0, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`. Old Swagger producer stays distinct; no corpus rerun.
- **Validation:** [recorded reviews](../../receipts/review-checkpoints.json), [recovery](../../receipts/fresh-recovery.json) and [CI](../../receipts/ci-assessment.json) remain at documented scope; private consumers unassessed.
- **Evidence:** [main report and detailed limits](../../migration.md), [source/Swagger examples](../../evidence-details.md), [recount](../../report-refresh-counts.json).
