# Migration report: list response envelopes

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/9e03f00be50eb31a81c14cd9a86315883698bde5/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`GetCollectionOnlyHasValueAndNextLink`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/get-collection-only-has-value-and-next-link.md), [`XmsPageableForListCalls`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/xms-pageable-for-list-calls.md), [`CollectionObjectPropertiesNaming`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/collection-object-properties-naming.md).
- **TypeSpec rules:** [`list-response-envelope`](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/list-response-envelope.ts).
- **Implementation PR:** [Azure/typespec-azure#5358](https://github.com/Azure/typespec-azure/pull/5358)

Members: [envelope](members/GetCollectionOnlyHasValueAndNextLink/migration.md),
[pageability](members/XmsPageableForListCalls/migration.md), [value array](members/CollectionObjectPropertiesNaming/migration.md).

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |   Percentage | TypeSpec impacted projects | TypeSpec spec files |
| -----------------------------: | ------------------------------: | -----------: | -------------------------: | ------------------: |
|                        283-562 |                           7-612 | Not assessed |                         82 |                4338 |

## Why diagnostic counts differ

Original member JSON-path keys and source warnings require check-specific
normalization. Envelope shape, missing `@list`, array `value`, and paging metadata
are distinct predicates, even at one location. Retained-schema recovery independently
confirms 283 valid envelope member keys, 276 pageability member keys and three
array checks. Complete cross-member group normalization remains bounded, not
inferred from shared projects. TypeSpec has seven confirmed array checks.

| Comparison                       | Swagger |     TypeSpec | Explanation                                                                                                                                                                                                                                                   |
| -------------------------------- | ------: | -----------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |       3 |            3 | Proven array-check subtotal: Compute_ListNodes and two AppService expression-trace operations. Other member correspondence is not inferred from 79 shared projects.                                                                                           |
| Swagger False positives          |      28 |            - | Confirmed inherited-envelope false positives only. Two sibling-document member keys are genuine violations; their comparison applicability is pending, not a validity exclusion.                                                                              |
| TypeSpec False Positives         |       - |            0 | Zero confirmed subtotal, not complete validity of all 612 warnings.                                                                                                                                                                                           |
| Functional issues                |       0 |            0 | No confirmed affected-group subtotal. The two valid Pricings_List member keys still need source/comparison-scope attribution; they are not false positives or confirmed TypeSpec functional gaps. `/operations` and default-suffix boundaries remain limited. |
| TypeSpec Improvements            |       - |            4 | Four confirmed array checks on broader `@list` operations in AzureArcData/Bulkactions. Additional source/pageability groups are pending, not added as 52 improvements.                                                                                        |
| Grouped cases (all observations) |     590 | Not assessed | 311 envelope + 276 pageability + three array member keys. Overlapping members need normalization; 509 TypeSpec locations cannot collapse distinct checks. Potential local individual rows lack the recorded producer/complete-payload binding.                |
| Raw diagnostics                  |     900 |          612 | 436 + 461 + 3 Swagger occurrences; TypeSpec 612 configured plus zero captured suppressed.                                                                                                                                                                     |

Matching grouped totals do not imply individual diagnostics pair, and shared keys
do not establish operation-level, path-level, or API-version-level parity.

## One-sided cases

Project presence is 79 shared, three Swagger-only and three TypeSpec-only, not
the exact case overlap. Known one-sided subtotals below do not form a complete
partition of the unpaired check groups.

| Disposition                                                                                  |                                                                    Swagger-only |                                                              TypeSpec-only |
| -------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------: | -------------------------------------------------------------------------: |
| **Swagger False positives**                                                                  |                                                                              28 |                                                                          0 |
| &nbsp;&nbsp;Inherited nextLink hidden by Swagger allOf inspection                            | [28](members/GetCollectionOnlyHasValueAndNextLink/migration.md#one-sided-cases) |                                                                          0 |
| **TypeSpec False Positives**                                                                 |                                                                               0 |                                                                          0 |
| **Functional issues - Swagger**                                                              |                                                                               0 |                                                                          0 |
| **Functional issues - TypeSpec**                                                             |                                                                               0 |                                                                          0 |
| **TypeSpec Improvements**                                                                    |                                                                               0 |                                                                          4 |
| &nbsp;&nbsp;List metadata identifies operations outside the operationId suffix selector      |                                                                               0 | [4](members/CollectionObjectPropertiesNaming/migration.md#one-sided-cases) |
| **Needs investigation**                                                                      |                                                                    Not assessed |                                                               Not assessed |
| &nbsp;&nbsp;Two valid sibling Pricings_List checks need comparison-applicability attribution |                                                      [2](sibling-validity.json) |                                                                          0 |
| &nbsp;&nbsp;Unpaired envelope/pageability/source checks and boundary ownership               |                                                                    Not assessed |                                                               Not assessed |
| **Outside comparison scope**                                                                 |                                                                               0 |                                                                          0 |
| **Total (unique observed cases)**                                                            |                                                                **Not assessed** |                                                           **Not assessed** |

DataProtection's `BackupVaultResourceList extends DppResourceList` and
RecoveryServicesBackup's `BackupEngineBaseResourceList extends ResourceList`
inherit `@nextLink nextLink?: string`. Their emitted `allOf` bases contain the
required property, but the Swagger linter checks local properties. TypeSpec
flattens inherited payload fields: 15 plus 13 false-positive groups, not missing
TypeSpec checks.

BatchPricingsAPI's `@useRef("./pricings.json#/definitions/PricingProperties")`
brings in a sibling document that is present in the retained Swagger inventory.
At `/{scopeId}/providers/Microsoft.Security/pricings`, its `Pricings_List`
operation lacks `x-ms-pageable` and its `PricingList` model has only `value`,
without `nextLink`. Both are genuine violations: two raw occurrences per member,
four total, at two member keys. Source/selected-operation correspondence and the
applicable external-reference comparison policy remain pending. The document's
location does not invalidate the findings. [Exact schema and inventory witness](sibling-validity.json).

AzureArcData and Bulkactions supply two non-array `value` checks each. They are
marked `@list`, but their operation IDs do not satisfy Swagger's
`/.+_List([^_]*)$/`. These four actual same-family warnings are valid additional
scope, not four inferred Swagger bugs.

Network contributes `340 / 32` raw counts from multi-file repetition; this explains
308 raw excess but does not prove 32 equivalent valid check groups. PolicyInsights,
ApiManagement, Search and the other [17 differing projects](https://github.com/msyyc/typespec-azure/blob/3c062ffc30d7f45dd3197354bdd4608e63bb079f/migration-evidence/tasks/list-response-envelope/evidence-details.md#top-differing-projects)
retain separate source, message and version limits. The aggregate 52 opposing
raw excess includes overlapping check families, not 52 unique new defects.

## Function-level coverage

| Swagger behavior                                    | TypeSpec outcome and limit                                                                                                                                                                                                                              |
| --------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Collection GET 200 contains only value and nextLink | **Predicate covered; exact grouped assessment partial.** `invalidEnvelope` flattens inherited Read-payload properties and rejects missing/extra fields or indexers. `/operations` and terminal-default selector differences remain explicit.            |
| Collection GET has x-ms-pageable                    | **Related but not identical representation.** `missingList` checks source `@list`; `pagingMetadata` checks `@pageItems`, `@nextLink`, names and missing metadata. Their observed family counts are 280 and three, not automatic per-member equivalents. |
| Pageable GET/POST has array value                   | **Covered in three exact baseline cases.** `valueArray` has seven observed checks, including four broader list contexts; the member keeps operation identity despite shared model locations.                                                            |
| Response/source boundaries                          | **Scoped controls.** Inherited/encoded names, explicit/implicit bodies, visibility, variants, non-200 and template/library target handling have canonical controls. Source-only client operations remain different from selected Swagger.               |

## Notes

- **Count basis:** Retained-schema recovery confirms 283 envelope, 276 pageability and three array member keys, including both genuine sibling-document checks. Unique grouped bounds are `283 .. 283 + 276 + 3 = 562`; normalization remains unestablished, not an automatic sum. Only 28 inherited-envelope keys are confirmed false positives. TypeSpec has seven confirmed array groups and at most 612 groups; 509 locations are not check identities. [Recount](report-recount.json) and [sibling validity](sibling-validity.json).
- **TypeSpec impact and files:** 82 impacted projects out of 490, not 85 union projects. [4,338 unique project-source snapshot `.tsp` inputs](report-recount.json) recovered from the pinned archive; include captured client/back-compat files, exclude installed libraries and outside-snapshot imports. The 509 diagnostic-location summaries are not input files; snapshot count is not exhaustive compiler-input closure.
- **Percentage:** Not assessed; exact full-member correspondence and validity are incomplete. The three array matches do not turn 79/79 project overlap into group recall.
- **Difference:** Bounds `283 - 612 .. 562 - 7 = -329 .. +555`, not a complete exact defect difference.
- **Raw difference:** `900 - 612 = +288`; independently summed per-project counts retain 473 equal projects, Swagger-higher excess 340 and TypeSpec-higher excess 52. Both directions remain; the net does not cancel gaps.
- **Population scope:** 490 successful ARM projects, selected-version Swagger versus source-program TypeSpec; no staging members included.
- **Revisions and run policy:** Candidate `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`, baseline `swagger-arm-20261117-6eeeaa99`, `frozen-reference`, target-only with exhaustive suppression capture. ARM `all` enables; recommended `resource-manager` disables.
- **Validation:** Source/tests and saved counts checked; no rerun. The [named-cache audit](named-cache-audit.json) found 490 primary/pre-suppression pairs in `all9-presupp`. Its runner records source/target-only, but an immutable producer source/core/loaded-worker/complete-payload binding is absent. Entrypoint hashes and matching totals do not establish rule/helper identity; no individual cache diagnostics imported. Original member work also includes [Azure/typespec-azure#5379](https://github.com/Azure/typespec-azure/pull/5379) and [Azure/typespec-azure#5582](https://github.com/Azure/typespec-azure/pull/5582). Validity, normalization and matching remain limited.
- **Evidence:** Current [sibling validity and pending scope](sibling-validity.json), [predicate ledger](predicate-recount.json) and [recount](report-recount.json). The pinned [historical summary](https://github.com/msyyc/typespec-azure/blob/3c062ffc30d7f45dd3197354bdd4608e63bb079f/migration-evidence/tasks/list-response-envelope/evidence-details.md) retains old external-file classifications, which are not this report's validity conclusion. [Raw coverage](https://github.com/msyyc/typespec-azure/blob/3c062ffc30d7f45dd3197354bdd4608e63bb079f/migration-evidence/tasks/list-response-envelope/runs/run-1/coverage.json), [manifest](https://github.com/msyyc/typespec-azure/blob/3c062ffc30d7f45dd3197354bdd4608e63bb079f/migration-evidence/tasks/list-response-envelope/runs/run-1/manifest.json), and [canonical tests](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/test/rules/list-response-envelope.test.ts) remain unchanged. [Azure/typespec-azure#6044](https://github.com/Azure/typespec-azure/pull/6044) is separately tracked.
