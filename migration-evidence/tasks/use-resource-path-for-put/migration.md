# Migration report: `EvenSegmentedPathForPutOperation`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/9e03f00be50eb31a81c14cd9a86315883698bde5/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`EvenSegmentedPathForPutOperation`](https://github.com/Azure/azure-openapi-validator/blob/e1b8b207a196cf2fc288593efec22e6e38ab98d5/docs/even-segmented-path-for-put-operation.md).
- **TypeSpec rules:** [`use-resource-path-for-put`](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/use-resource-path-for-put.ts).
- **Implementation PR:** [Azure/typespec-azure#5550](https://github.com/Azure/typespec-azure/pull/5550)

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |   Percentage | TypeSpec impacted projects | TypeSpec spec files |
| -----------------------------: | ------------------------------: | -----------: | -------------------------: | ------------------: |
|                             87 |                              93 | Not assessed |                         27 |                4338 |

## Why diagnostic counts differ

Swagger groups use `(project, full PUT path)` after removing file multiplicity.
TypeSpec groups use its 93 source-location/message keys. Each assessed diagnostic
is produced by rejection of the documented resource-pair regex; this establishes
validity separately from cross-linter matching. The domains are different.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                                                                                                                                                |
| -------------------------------- | ------: | -------: | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |       1 |        1 | Proven common subtotal: Network's exact `sharedkey` PUT path below. The committed table does not reconstruct the other 86 pairs. Potential local rows lack an exact producer/closure/profile binding; the historical 87-match claim is not used as recall. |
| Swagger False positives          |       0 |        - | The eight repeated Network emissions are multiplicity, not invalid paths.                                                                                                                                                                                  |
| TypeSpec False Positives         |       - |        0 | Six source-only operations still violate the source policy; their absence from selected Swagger is not invalidity.                                                                                                                                         |
| Functional issues                |       0 |        0 | No confirmed required-predicate gap in the retained cases.                                                                                                                                                                                                 |
| TypeSpec Improvements            |       - |        0 | The six additions are outside selected-version comparison, not demonstrated new wire-policy coverage.                                                                                                                                                      |
| Grouped cases (all observations) |      87 |       93 | Swagger file-independent keys versus TypeSpec source/message keys; these must not be equated by project counts.                                                                                                                                            |
| Raw diagnostics                  |      95 |       93 | Network repeats one path in nine files. TypeSpec is 93 configured plus zero captured suppressed.                                                                                                                                                           |

Matching grouped totals do not imply individual diagnostics pair, and shared keys
do not establish operation-level, path-level, or API-version-level parity.

## One-sided cases

Six TypeSpec observations are proven absent from the selected Swagger. The
remaining per-path correspondence is not established by admissibly bound
individual evidence. Named local caches contain potential rows but lack the
exact producer/closure/profile binding; this does not create additional confirmed
one-sided findings.

| Disposition                                                                     |     Swagger-only |                                                                                                                                                                            TypeSpec-only |
| ------------------------------------------------------------------------------- | ---------------: | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------: |
| **Swagger False positives**                                                     |                0 |                                                                                                                                                                                        0 |
| **TypeSpec False Positives**                                                    |                0 |                                                                                                                                                                                        0 |
| **Functional issues - Swagger**                                                 |                0 |                                                                                                                                                                                        0 |
| **Functional issues - TypeSpec**                                                |                0 |                                                                                                                                                                                        0 |
| **TypeSpec Improvements**                                                       |                0 |                                                                                                                                                                                        0 |
| **Needs investigation**                                                         |     Not assessed |                                                                                                                                                                             Not assessed |
| &nbsp;&nbsp;Exact operation/source pairing beyond Network                       |     Not assessed |                                                                                                                                                                             Not assessed |
| **Outside comparison scope**                                                    |                0 |                                                                                                                                                                                        6 |
| &nbsp;&nbsp;Client overrides, back-compatibility, and removed source operations |                0 | [6](https://github.com/msyyc/typespec-azure/blob/82dacef06663888f724cbe7c2c0b7639681bfb00/migration-evidence/tasks/use-resource-path-for-put/evidence-details.md#2-native-only-projects) |
| **Total (unique observed cases)**                                               | **Not assessed** |                                                                                                                                                                         **Not assessed** |

Network's path ends
`/connections/{virtualNetworkGatewayConnectionName}/sharedkey`. After the provider,
`sharedkey` lacks a name segment. Both linters diagnose that same PUT path; nine
Swagger files give nine occurrences for one valid group. This is a count-only
cause, not a Swagger false positive.

The six source-only findings are Search `client.tsp:192,459,652`, policy
`client.tsp:46-48` (`/{policyAssignmentId}`), ManagementGroups
`back-compatible.tsp:162` (`/{extensionProvider}/{groupId}/{subscriptionId}`), and
PostgreSql's removed operation (`routes.tsp:166,184`, model `@removed` at
`models.tsp:4286-4287`). They map to Outside comparison scope, not Improvements.

## Function-level coverage

| Swagger behavior                                                           | TypeSpec outcome and limit                                                                                                                                                                                                                                                                             |
| -------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| ARM PUT ends in provider namespace followed by resource type/name pairs    | **Related regex predicates, not identical.** TypeSpec requires a literal dot in the provider namespace. The pinned Swagger pattern string uses an unescaped dot (`\\w+.\\w+`), which can accept a different separator. Resource type/name alternation is shared; this is not a general ARM URI parser. |
| Singleton `default`, nested resources and extension-provider continuations | **Covered by canonical controls.** Tests include compliant singleton/nested paths and violating provider-root, collection, odd-suffix and final extension-provider collection paths.                                                                                                                   |
| Method, templates and source ownership                                     | **Scoped.** The assessed rule checks only PUT, skips template instances, templated interface operations and non-project operations. It evaluates an unprojected program, so removed and client-only declarations remain visible.                                                                       |

## Notes

- **Count basis:** 87 file-independent Swagger path groups and 93 TypeSpec source/message groups, independently valid under their stated regex policies. Source comparison corrects the historical "identical regex" claim: the Swagger provider separator is unescaped.
- **Difference:** Valid bookkeeping difference `87 - 93 = -6`, across different key domains; not six missing Swagger checks.
- **Raw difference:** `95 - 93 = +2 = +8 - 6`. Independent per-project sums agree; 485 of 490 raw counts are equal, Swagger-higher excess 8 and TypeSpec-higher excess 6.
- **Percentage:** Not assessed. The 23 shared affected projects do not establish operation-level recall; the saved evidence proves one common path explicitly, not all 87 pairings.
- **TypeSpec impact and files:** 27 impacted projects out of 490; [4,338 unique project-source snapshot `.tsp` inputs](report-recount.json) across the full assessed population, not diagnostic-source files. Include captured client/back-compat inputs; installed libraries and imports outside snapshots are excluded. Not an exhaustive compiler-input closure.
- **Population scope:** 490 successful ARM projects; specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`, selected-version Swagger versus source-program TypeSpec.
- **Revisions and run policy:** Candidate `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, compiler `1.18.1`; baseline `swagger-arm-20261117-6eeeaa99`, `frozen-reference`, target-only with exhaustive suppression capture. ARM `all` enables this rule; recommended `resource-manager` disables it. No enablement PR is established here.
- **Validation:** Source/tests and project counts checked. The bounded [named-cache audit](named-cache-audit.json) found 490 successful `all9-native` rows, but no output-set source/core/payload binding and another configured/no-suppression profile. `run-7-presupp` lacks its own immutable producer binding; `run-8` variants retain no individual output directory. No cache diagnostics imported or new execution claimed. The provider-separator boundary still needs a discriminating control.
- **Evidence:** [Assessed tests](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/test/rules/use-resource-path-for-put.test.ts), [actual Swagger selector](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/packages/rulesets/src/spectral/az-arm.ts#L618-L633), [coverage.json](https://github.com/msyyc/typespec-azure/blob/82dacef06663888f724cbe7c2c0b7639681bfb00/migration-evidence/tasks/use-resource-path-for-put/runs/run-1/coverage.json), [detailed cases](https://github.com/msyyc/typespec-azure/blob/82dacef06663888f724cbe7c2c0b7639681bfb00/migration-evidence/tasks/use-resource-path-for-put/evidence-details.md), and [manifest](https://github.com/msyyc/typespec-azure/blob/82dacef06663888f724cbe7c2c0b7639681bfb00/migration-evidence/tasks/use-resource-path-for-put/runs/run-1/manifest.json) retain the capture.
