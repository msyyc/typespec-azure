# Migration report: DefinitionsPropertiesNamesCamelCase

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [DefinitionsPropertiesNamesCamelCase](https://github.com/Azure/azure-openapi-validator/blob/e1b8b207a196cf2fc288593efec22e6e38ab98d5/docs/definitions-properties-names-camel-case.md).
- **TypeSpec rules:** [@azure-tools/typespec-azure-core/casing-style](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-core/src/rules/casing-style.ts), only its `ModelProperty` camelCase check.

- **Implementation PR:**

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |                                             Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | -----------------------------------------------------: | -------------------------: | ---------------------------: |
|                            568 |                            3192 | 83.27% (exact frozen-baseline original-finding recall) |                        169 |                          313 |

## Why diagnostic counts differ

All 3192 source Property checks are independently valid under the authored-name rule. Ninety-five required JSON-wire/underscore keys remain missing; 1808 non-Property owner checks are excluded.

The common overlap unit is a proved original valid check instance. Source endpoint groups and raw emission multiplicity remain separate; one source warning may have several original edges.
Known subtotals do not turn unmatched findings or pending policy into accepted differences.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                                                                                                          |
| -------------------------------- | ------: | -------: | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |     473 |      473 | Proved original valid check instances in the [exact graph](numeric-coverage.json); source endpoint groups are separately retained.                                                                                   |
| Swagger False positives          |       0 |        - | Independently confirmed applicable subtotal; [case dispositions](numeric-coverage.md#required-gaps-and-pending-decisions).                                                                                           |
| TypeSpec False Positives         |       - |        0 | No additional false-positive subtotal is inferred from unpaired cases; the source endpoint mapping limit is separate from the fully adjudicated original scope.                                                      |
| Functional issues                |      95 |        0 | Confirmed required-gap affected original findings only; unresolved attribution or policy is not counted as a functional defect. [Limits](numeric-coverage.md#required-gaps-and-pending-decisions).                   |
| TypeSpec Improvements            |       - |     1569 | Confirmed additional source-policy/check subtotal only; casing's1569 are naming-policy extensions, not extra selected-wire violations or migration recall credit. Unpaired cases are not automatically improvements. |
| Grouped cases (all observations) |     568 |     3192 | Original and source endpoint domains are preserved, not merged by locations; matched source endpoints 480, unpaired source endpoints 2712.                                                                           |
| Raw diagnostics                  |     614 |     3192 | Configured and captured suppressed original-check observations. The full owner and excluded checks remain in the linked ledger.                                                                                      |

Matching grouped totals do not establish complete diagnostic pairing or whole-policy parity.

## One-sided cases

These are original and source endpoint observations without a proved graph edge. They are not all confirmed missed or additional valid requirements.

| Disposition                                                                                                                                                                                | Swagger-only | TypeSpec-only |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -----------: | ------------: |
| **Swagger False positives**                                                                                                                                                                |            0 |             0 |
| **TypeSpec False Positives**                                                                                                                                                               |            0 |             0 |
| **Functional issues - Swagger**                                                                                                                                                            |            0 |             0 |
| **Functional issues - TypeSpec**                                                                                                                                                           |           95 |             0 |
| &nbsp;&nbsp;Confirmed required predicates; no policy retirement inferred                                                                                                                   |           95 |             0 |
| **TypeSpec Improvements**                                                                                                                                                                  |            0 |          1569 |
| **Needs investigation**                                                                                                                                                                    |            0 |          1142 |
| &nbsp;&nbsp;Exact original/source ownership and pending decisions; concrete case identities and next action in [ledger](numeric-coverage.md#confirmed-required-uncovered-original-records) |            0 |          1142 |
| **Outside comparison scope**                                                                                                                                                               |            0 |             1 |
| **Total (unique observed cases)**                                                                                                                                                          |       **95** |      **2712** |

The seven-row table's source additions can overlap these unpaired endpoint observations; they are not an additive equivalence partition. Actual original/source endpoint units and every signed project contribution remain in evidence.

## Function-level coverage

| Swagger behavior                                                                                                                                                                                                                                                                                                                                                            | TypeSpec outcome and limit                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| CamelCase definition-property names: [selector](https://github.com/Azure/azure-openapi-validator/blob/e1b8b207a196cf2fc288593efec22e6e38ab98d5/packages/rulesets/src/spectral/az-arm.ts#L1217-L1226) and [predicate](https://github.com/Azure/azure-openapi-validator/blob/e1b8b207a196cf2fc288593efec22e6e38ab98d5/packages/rulesets/src/spectral/functions/camel-case.ts) | **Different.** [TypeSpec source lines 69-89](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-core/src/rules/casing-style.ts#L69-L89) checks authored property names; [violating/compliant tests](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-core/test/rules/casing-style.test.ts#L155-L173) prove that narrower check, not wire-name parity.                      |
| Leading underscore keys of at least two characters                                                                                                                                                                                                                                                                                                                          | **Missing Swagger scope.** [Utility lines 152-154](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-core/src/rules/utils.ts#L152-L154) permits one leading non-alphanumeric character; DocumentDB supplies62 actual selected leading-underscore gaps. Bare `_` is one character and is selected out by the original selector; it is not an uncovered original finding. Retaining this difference requires an explicit scope decision. |
| Encoded JSON property names                                                                                                                                                                                                                                                                                                                                                 | **Different.** [Identifier-versus-wire control](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-core/test/rules/casing-style.test.ts#L379-L395) and CognitiveServices/Components witnesses establish the mechanism. Existing authored-name policy is not blanket Swagger equivalence; retain the qualification associated with [Azure/typespec-azure#6442](https://github.com/Azure/typespec-azure/issues/6442).                     |
| Acronyms, `@`-prefixed and one-character names                                                                                                                                                                                                                                                                                                                              | **Different/stronger source check.** Swagger permits short uppercase runs and skips names selected out by `/^[^@].+$/`; TypeSpec uses a stricter acronym predicate and evaluates authored names. Do not assign all 153 TypeSpec-higher projects to one cause.                                                                                                                                                                                                                                      |
| ARM and data-plane applicability                                                                                                                                                                                                                                                                                                                                            | **ARM observations only.** Data-plane behavior is not measured by this 490-project ARM population.                                                                                                                                                                                                                                                                                                                                                                                                 |

## Notes

- **Count basis:** 568 confirmed original member/check findings. The TypeSpec value is 3192 independently valid source-check groups in its stated policy; different domains do not create an exact defect-count gap.
- **TypeSpec impact and files:** 169 compiling projects have scoped observed configured or captured suppressed diagnostics; 313 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4342` is retained only as historical assessment provenance, not as an impacted-file count.
- **Percentage:** Exact473/568 =83.27% frozen selected ARM baseline recall for the captured Core ModelProperty camelCase owner. All568 original groups are adjudicated:473 detected and95 required uncovered. This is not whole-policy equivalence.
- **Difference:** Same Coverage operands: [568 - 3192, 568 - 3192] = [-2624, -2624]. This is valid-group bookkeeping across stated source/original domains, not a missed-defect count.
- **Raw difference:** 614 - 3192 = -2578; every project and both directions are retained in the [bounded signed ledger](numeric-signed-causes.json). Member slices are identified independently in the [case ledger](numeric-coverage.json).
- **Population scope:** The complete490 canonical and metadata capture has490 successes and zero partial projects. Exact matched witnesses align their own original API version/selected operation/source owner; no all-version projection parity is assumed.
- **Revisions and run policy:** Assessed source `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, compiler1.18.1, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`, frozen baseline `swagger-arm-20261117-6eeeaa99`. This refresh reanalyzes saved outputs; no corpus, package install, rule change, baseline change or emission occurred.
- **Validation:** Focused identity/regression controls execute separately from the original captured-rule controls. Report/member/schema checks validate presentation only; the95 required gaps and unresolved additional-source mappings are not waived.
- **Evidence:** [Numerical assessment and exact cases](numeric-coverage.md), [original whole-capture receipts](complete-assessment.md), [source/schema/suppression observations](evidence-details.md).

[Current required-gap examples](current-gap-examples.md).

[Current required-gap examples](current-gap-examples.md).
