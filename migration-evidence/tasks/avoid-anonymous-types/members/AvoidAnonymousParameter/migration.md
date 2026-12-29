# Migration report: `AvoidAnonymousParameter`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`AvoidAnonymousParameter`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/anonymous-body-parameter.md).
- **TypeSpec rules:** [`no-unnamed-types`](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-core/src/rules/no-unnamed-types.ts), request-body subset.
- **Implementation PR:** [Azure/typespec-azure#5522](https://github.com/Azure/typespec-azure/pull/5522)

Member of the [anonymous group](../../migration.md); ARM Record ownership is supporting analysis, not a new measured group member.

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |                              Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | --------------------------------------: | -------------------------: | ---------------------------: |
|                              5 |                               0 | 0% (selected Core parameter-key recall) |                          0 |                            0 |

## Why diagnostic counts differ

Groups are `(project, request-body parameter/schema)`, not all warnings in the shared Core rule.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                |
| -------------------------------- | ------: | -------: | -------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |       0 |        0 | None of the five actual dictionary parameters is rejected by the selected Core check.                                      |
| Swagger False positives          |       0 |        - | Inline Swagger dictionaries satisfy the original anonymous-parameter predicate.                                            |
| TypeSpec False Positives         |       - |        0 | No captured selected parameter finding.                                                                                    |
| Functional issues                |       5 |        0 | Five valid original keys lack this Core predicate; broader ARM owner coverage is not measured at the same parameter/check. |
| TypeSpec Improvements            |       - |        0 | No additional parameter findings in this slice.                                                                            |
| Grouped cases (all observations) |       5 |        0 | Five distinct projects/parameter contexts.                                                                                 |
| Raw diagnostics                  |       5 |        0 | Other 46 Core findings belong to response/property/union checks and are excluded.                                          |

Matching grouped totals do not imply individual diagnostics pair or establish coverage by another owner.

## One-sided cases

| Disposition                                                              |                            Swagger-only | TypeSpec-only |
| ------------------------------------------------------------------------ | --------------------------------------: | ------------: |
| **Swagger False positives**                                              |                                       0 |             0 |
| **TypeSpec False Positives**                                             |                                       0 |             0 |
| **Functional issues - Swagger**                                          |                                       0 |             0 |
| **Functional issues - TypeSpec**                                         |                                       5 |             0 |
| &nbsp;&nbsp;Named Record body parameters are not anonymous source models | [5](../../migration.md#one-sided-cases) |             0 |
| **TypeSpec Improvements**                                                |                                       0 |             0 |
| **Needs investigation**                                                  |                                       0 |             0 |
| **Outside comparison scope**                                             |                                       0 |             0 |
| **Total (unique observed cases)**                                        |                                   **5** |         **0** |

DataFactory, DeveloperHub, HDInsight, MachineLearningServices and OffAzure use
`Record<unknown>` or `Record<string>` bodies emitting inline `additionalProperties`
schemas. Core tests anonymous source expressions, so the named dictionary does
not satisfy its `name === ""` predicate. This is a selected-owner gap, not proof
that no ARM linter can warn.

## Function-level coverage

| Swagger behavior                                                   | TypeSpec outcome and limit                                                                                                                                                                                        |
| ------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Anonymous `{...}` body, `@bodyRoot`, or concrete template argument | **Covered by Core canonical controls.** Supported unnamed model expressions warn; named models pass.                                                                                                              |
| Named dictionary emitted inline                                    | **Missing in the selected Core check.** Related `arm-no-record` tests direct Record parameter/property types. Whole-project suppressed totals do not prove exact five-parameter warning capture.                  |
| Data-plane dictionary body and wrapped/spread/array shapes         | **Missing or partial owner scope.** ARM-only activation and assessed shape limits remain; retain [Azure/typespec-azure#6441](https://github.com/Azure/typespec-azure/issues/6441). No blanket delegated coverage. |

## Notes

- **Count basis:** Five independently valid request dictionary keys; zero selected Core parameter keys.
- **TypeSpec impact and files:** 0 compiling projects have scoped observed configured or captured suppressed diagnostics; 0 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4338` is retained only as historical assessment provenance, not as an impacted-file count.
- **Percentage:** Selected Core parameter-key recall `0 / (0 + 5) = 0%`; not whole-library recall.
- **Difference:** `5 - 0 = +5` selected-owner valid groups.
- **Raw difference:** `5 - 0 = +5`; ARM-related totals remain unallocated.
- **Population scope:** Same 490 successful ARM programs and selected-version policy as the group; no data-plane corpus measurement.
- **Revisions and run policy:** Same frozen batch source/core/specs and exhaustive suppression capture as the group; no second owner totals added.
- **Validation:** Assessed Core/ARM source and canonical controls inspected, not rerun. Captured same-check delegated diagnostics remain unmeasured.
- **Evidence:** [Group source, policy, compatibility and receipts](../../migration.md#notes); existing shape follow-up retained without fixes or approval.
