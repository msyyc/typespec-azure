# Migration report: `XMSLongRunningOperationProperty`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/9e03f00be50eb31a81c14cd9a86315883698bde5/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [XMSLongRunningOperationProperty](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/packages/rulesets/src/spectral/functions/xms-long-running-operation-property.ts).
- **TypeSpec rules:** [lro-missing-polling-metadata](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/lro-missing-polling-metadata.ts).
- **Implementation PR:** [Azure/typespec-azure#5652](https://github.com/Azure/typespec-azure/pull/5652)

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |   Percentage | TypeSpec impacted projects | TypeSpec spec files |
| -----------------------------: | ------------------------------: | -----------: | -------------------------: | ------------------: |
|                              6 |                             2-7 | Not assessed |                          4 |               4,338 |

## Why diagnostic counts differ

Groups are project/path/method/qualifying-polling-header checks. Advisor and HorizonDb have independent source-policy witnesses; remaining exact TypeSpec events are missing.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                       |
| -------------------------------- | ------: | -------: | --------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |       1 |        1 | Confirmed Advisor common-check subtotal. Five remaining claimed matches lack the complete retained source/operation/check ledger. |
| Swagger False positives          |       0 |        - | All six captured numeric-status/header/no-true-flag checks were independently verified.                                           |
| TypeSpec False Positives         |       - |        0 | Confirmed subtotal for Advisor/HorizonDb; remaining five candidate target groups are not completely adjudicated.                  |
| Functional issues                |       0 |        0 | No confirmed missing current captured header predicate; missing pairing is not a code bug.                                        |
| TypeSpec Improvements            |       - |        1 | HorizonDb's true legacy wire flag lacks semantic polling metadata; valid extra source-policy check.                               |
| Grouped cases (all observations) |       6 |        7 | Six original check keys; seven recorded source-slice targets, including HorizonDb.                                                |
| Raw diagnostics                  |       6 |        7 | Advisor 1 + Help 3 + KeyVault 2; selected member adds one HorizonDb warning, zero suppressed.                                     |

Matching grouped totals do not imply individual diagnostics pair, and shared keys do not establish operation-level, path-level, or API-version-level parity.

## One-sided cases

Recorded selected-member sets have **0 Swagger-only**, **1 TypeSpec-only**; the six claimed shared matches do not all have retained exact matching evidence.

| Disposition                                                                                                                                                   | Swagger-only | TypeSpec-only |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------- | -----------: | ------------: |
| **Swagger False positives**                                                                                                                                   |            0 |             0 |
| **TypeSpec False Positives**                                                                                                                                  |            0 |             0 |
| **Functional issues - Swagger**                                                                                                                               |            0 |             0 |
| **Functional issues - TypeSpec**                                                                                                                              |            0 |             0 |
| **TypeSpec Improvements**                                                                                                                                     |            0 |             1 |
| &nbsp;&nbsp;Legacy-marked HorizonDb cluster PUT lacks semantic polling metadata; [source example](../../report-refresh-assessment.md#horizondb-source-policy) |            0 |             1 |
| **Needs investigation**                                                                                                                                       |            0 |             0 |
| **Outside comparison scope**                                                                                                                                  |            0 |             0 |
| **Total (unique observed cases)**                                                                                                                             |        **0** |         **1** |

Advisor's `ArmProviderActionSync` POST carries `Location` on 202 without a true emitted flag; both original members fire but one source warning is retained. HorizonDb's actual legacy-marked PUT satisfies the wire marker yet lacks source polling metadata. These are different checks, not interchangeable overlaps.

_Comparison limits (non-additive):_ source semantic metadata versus true emitted marker; remaining five reported correspondences need target events. Do not sum this member's seven warnings with the fourteen LroExtension warnings: Advisor overlaps.

## Function-level coverage

| Swagger behavior                                                                             | TypeSpec outcome and limit                                                                                                                                                                                                                                                                                                                           |
| -------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| PUT/PATCH/POST/DELETE 200/201/202/204 with Location/Azure-AsyncOperation require true marker | **Source-policy predicate implemented; exact corpus pairing partial** — actual source checks numeric status, case-insensitive headers and missing metadata; [tests](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/test/rules/lro-missing-polling-metadata.test.ts). |
| True wire marker with no complete semantic polling metadata                                  | **Stronger TypeSpec requirement** — HorizonDb source/recorded warning and output-only flag control are distinct from original compliance.                                                                                                                                                                                                            |
| Multiple headers/responses, shared source properties and services                            | **Recorded controls** — independent endpoints and resolver side effects covered at documented test scope; no rerun claimed.                                                                                                                                                                                                                          |

## Notes

- **Count basis:** six valid original header-check groups, TypeSpec valid groups bounded 2–7 with Advisor/HorizonDb confirmed. Source/check correspondence and validity remain separate.
- **TypeSpec impact and files:** four recorded diagnostic-bearing projects out of 490; original projects three. The 4,338 unique project-source `.tsp` snapshot paths cover all inputs, not installed/generated or exhaustive compiler closure.
- **Percentage:** not assessed; a reported 6/6 tally without the missing five exact source/check events is not recall proof.
- **Difference:** valid grouped difference bounded 6 − 7 through 6 − 2 = −1 to +4.
- **Raw difference:** recorded member 6 − 7 = −1; this is not an exact valid-group or full semantic difference.
- **Population scope:** selected shared capture completed 490/490 ARM production projects, no failures/exclusions/suppressed findings.
- **Revisions and run policy:** source `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, compiler 1.18.1, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`; no new run.
- **Validation:** saved source/tests/reconciliation remain at documented scope; old 100% correspondence claims are narrowed, not renewed. Named candidate files were found, but completed driver/worker-option and full source/package binding to the reported target-only profile remain missing. Unknown-profile events are not imported.
- **Evidence:** [source/Swagger examples](../../report-refresh-assessment.md), [project detail](../../evidence-details.md), [recount](../../report-refresh-counts.json), [main report](../../migration.md).
