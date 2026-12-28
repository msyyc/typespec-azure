# Migration report: `RepeatedPathInfo`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/9e03f00be50eb31a81c14cd9a86315883698bde5/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`RepeatedPathInfo`](https://github.com/Azure/azure-openapi-validator/blob/e1b8b207a196cf2fc288593efec22e6e38ab98d5/docs/repeated-path-info.md).
- **TypeSpec rules:** [`no-repeated-path-info`](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/no-repeated-path-info.ts).
- **Implementation PR:** [Azure/typespec-azure#5526](https://github.com/Azure/typespec-azure/pull/5526)

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |   Percentage | TypeSpec impacted projects | TypeSpec spec files |
| -----------------------------: | ------------------------------: | -----------: | -------------------------: | ------------------: |
|                             59 |                              51 | Not assessed |                         24 |                4338 |

## Why diagnostic counts differ

Swagger groups use `(project, JSON path)`; TypeSpec groups use
`(project, source location, message)`. A source property reused by operations
can form one group with several distinct raw violations. The 51 groups are
location summaries, not 51 individual defects or a cross-engine matching key.
Both source predicates establish repeated path/query information independently.

| Comparison                       |      Swagger |     TypeSpec | Explanation                                                                                                                                                                                       |
| -------------------------------- | -----------: | -----------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 | Not assessed | Not assessed | The historical 59/59 claim lacks an admissibly bound operation/property ledger. Potential local rows cannot be attached to this report's source/core/payload/profile merely because counts match. |
| Swagger False positives          |            0 |            - | No invalid repeat check identified; read-only fields are not exempt in either assessed predicate.                                                                                                 |
| TypeSpec False Positives         |            - |            0 | The two removed-resource findings satisfy the source predicate but are outside selected-version comparison.                                                                                       |
| Functional issues                |            0 |            0 | No confirmed missing or extra predicate in the saved cases.                                                                                                                                       |
| TypeSpec Improvements            |            - |            0 | Removed-version observations are not improvements to selected-version coverage.                                                                                                                   |
| Grouped cases (all observations) |           59 |           51 | Per-project summation confirms 59 file-independent Swagger keys and 51 TypeSpec location/message keys; retain all 61 TypeSpec warnings.                                                           |
| Raw diagnostics                  |           59 |           61 | 61 configured plus zero captured suppressed; source reuse explains why 61 warnings do not equal 51 location groups.                                                                               |

Matching grouped totals do not imply individual diagnostics pair, and shared keys
do not establish operation-level, path-level, or API-version-level parity.

## One-sided cases

Two TypeSpec source observations are proven absent from the selected Swagger.
Other exact operation/property pairings remain unassessed, not established
one-sided findings. The named-cache check found potential individual rows, but
no exact producer/closure/profile binding to this report.

| Disposition                                                                                                 |     Swagger-only |                                                                                                                                                                                  TypeSpec-only |
| ----------------------------------------------------------------------------------------------------------- | ---------------: | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------: |
| **Swagger False positives**                                                                                 |                0 |                                                                                                                                                                                              0 |
| **TypeSpec False Positives**                                                                                |                0 |                                                                                                                                                                                              0 |
| **Functional issues - Swagger**                                                                             |                0 |                                                                                                                                                                                              0 |
| **Functional issues - TypeSpec**                                                                            |                0 |                                                                                                                                                                                              0 |
| **TypeSpec Improvements**                                                                                   |                0 |                                                                                                                                                                                              0 |
| **Needs investigation**                                                                                     |     Not assessed |                                                                                                                                                                                   Not assessed |
| &nbsp;&nbsp;Operation/property matching requires the retained original diagnostics, not just project totals |     Not assessed |                                                                                                                                                                                   Not assessed |
| **Outside comparison scope**                                                                                |                0 |                                                                                                                                                                                              2 |
| &nbsp;&nbsp;Resource declarations removed before the selected version                                       |                0 | [2](https://github.com/msyyc/typespec-azure/blob/8b3775b9f3a151252bc7bee982173dd8bffd4cd1/migration-evidence/tasks/no-repeated-path-info/evidence-details.md#1-additional-typespec-detections) |
| **Total (unique observed cases)**                                                                           | **Not assessed** |                                                                                                                                                                               **Not assessed** |

ConfidentialLedger has a shared `ledgerName` finding and an additional
`appName` finding at `models.tsp:449`; the latter belongs to removed ManagedCCF
source. DocumentDB reports `jobName` at `models.tsp:5908` on a removed
DataTransferJobGetResults resource. Both properties carry read visibility.
That annotation is not the cause of divergence: neither assessed repeat predicate
excludes read-only properties. Unprojected source versus selected-version Swagger
is the cause and maps to Outside comparison scope.

## Function-level coverage

| Swagger behavior                                                 | TypeSpec outcome and limit                                                                                                                                                                                                                            |
| ---------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| PUT resource `properties` bag repeats a path or query name       | **Covered predicate.** TypeSpec reads HTTP wire names, requires a single model body and a model-valued `properties` bag, and reports matching JSON property names once per operation/name.                                                            |
| Inherited properties and `@encodedName("application/json", ...)` | **Covered by controls.** Tests exercise inherited fields, JSON aliases in both directions, query wire names and other-media-type exclusions.                                                                                                          |
| Read-only values                                                 | **Not exempt.** The current source does not filter read visibility; do not explain these findings as stronger visibility enforcement.                                                                                                                 |
| Scope and traversal                                              | **Bounded.** PATCH, top-level repeated fields, missing/non-model bodies and bags, generic declarations and cyclic/shared traversal controls are covered. The operation predicate is not restricted by ARM provider metadata; this corpus is ARM-only. |

## Notes

- **Count basis:** 59 Swagger project/JSON-path groups and 51 TypeSpec project/source/message groups; all distinct raw operation occurrences retained.
- **Difference:** `59 - 51 = +8` across different key domains, not eight missed TypeSpec checks. Do not discard ten valid operation occurrences because they reuse source locations.
- **Raw difference:** `59 - 61 = -2`; 488 of 490 projects have equal raw counts, Swagger-higher excess zero and TypeSpec-higher excess two. The arithmetic is fully explained; exact diagnostic correspondence is not.
- **Percentage:** Not assessed. The 23 shared affected projects and raw equality outside two projects do not establish recall.
- **TypeSpec impact and files:** 24 impacted projects out of 490; [4,338 unique project-source snapshot `.tsp` inputs](report-recount.json), recovered from the pinned archive. Include captured client/back-compat files; exclude installed libraries and outside-snapshot imports. Not the exhaustive compiler-input closure or diagnostic-file count.
- **Population scope:** 490 successful ARM programs; specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`, selected-version Swagger versus source program.
- **Revisions and run policy:** Candidate `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, compiler `1.18.1`; baseline `swagger-arm-20261117-6eeeaa99`, `frozen-reference`, target-only, exhaustive suppression capture, zero unmatched configured findings. Enabled in ARM `all`, disabled in recommended `resource-manager`.
- **Validation:** Source/tests and saved counts checked. The [named-cache audit](named-cache-audit.json) found 490 successful potential rows in `all9-native` and `run-7-presupp`, but no immutable output-to-source/core/complete-payload binding. The first also records another configured/no-suppression profile. Staged historical artifact hashes do not bind those outputs; `run-8` variants have none. No cache diagnostics imported or new execution.
- **Evidence:** [Assessed tests](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/test/rules/no-repeated-path-info.test.ts), [original Swagger function](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/packages/rulesets/src/spectral/functions/body-param-repeated-info.ts), [per-project recount inputs](https://github.com/msyyc/typespec-azure/blob/8b3775b9f3a151252bc7bee982173dd8bffd4cd1/migration-evidence/tasks/no-repeated-path-info/runs/run-1/coverage.json), and [detailed cases](https://github.com/msyyc/typespec-azure/blob/8b3775b9f3a151252bc7bee982173dd8bffd4cd1/migration-evidence/tasks/no-repeated-path-info/evidence-details.md).
