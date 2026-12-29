# Migration report: `SystemDataInPropertiesBag`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`SystemDataInPropertiesBag`](https://github.com/Azure/azure-openapi-validator/blob/e1b8b207a196cf2fc288593efec22e6e38ab98d5/packages/rulesets/src/spectral/functions/system-data-in-properties-bag.ts).
- **TypeSpec rules:** [`no-reserved-resource-property`](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/no-reserved-resource-property.ts), `systemData` predicate only.
- **Implementation PR:** [Azure/typespec-azure#5892](https://github.com/Azure/typespec-azure/pull/5892)

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |     Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | -------------: | -------------------------: | ---------------------------: |
|                              0 |                               1 | Not applicable |                          1 |                            1 |

## Why diagnostic counts differ

The group is `(project, resource properties model, reserved systemData property)`.
The actual DataBoxEdge source and schema establish validity before any comparison.
The other reserved-name predicate, `billingData`, is not part of this assessment.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                         |
| -------------------------------- | ------: | -------: | ----------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |       0 |        0 | No Swagger corpus hits exist; there is no positive baseline overlap or recall denominator.                                          |
| Swagger False positives          |       0 |        - | No captured target observations.                                                                                                    |
| TypeSpec False Positives         |       - |        0 | The one captured property is actual system metadata placed directly inside the resource properties bag.                             |
| Functional issues                |       0 |        1 | One TypeSpec-observed group exposes a Swagger helper false negative; zero in the Swagger column does not mean zero Swagger defects. |
| TypeSpec Improvements            |       - |        0 | The one finding is a confirmed missed original check, not an unrelated stronger predicate.                                          |
| Grouped cases (all observations) |       0 |        1 | One DataBoxEdge property group.                                                                                                     |
| Raw diagnostics                  |       0 |        1 | Zero configured plus one captured suppressed TypeSpec finding in the 490-project capture.                                           |

Matching grouped totals do not imply individual diagnostics pair, and shared keys
do not establish operation-level, path-level, or API-version-level parity.

## One-sided cases

| Disposition                                                                  | Swagger-only |                                                                                                                                                              TypeSpec-only |
| ---------------------------------------------------------------------------- | -----------: | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------: |
| **Swagger False positives**                                                  |            0 |                                                                                                                                                                          0 |
| **TypeSpec False Positives**                                                 |            0 |                                                                                                                                                                          0 |
| **Functional issues - Swagger**                                              |            0 |                                                                                                                                                                          1 |
| &nbsp;&nbsp;Recursive helper stops after an empty result on an earlier child |            0 | [1](https://github.com/msyyc/typespec-azure/blob/c6937d5d0fca468f708736affa74e496fee0305c/migration-evidence/tasks/system-data-in-properties-bag/databoxedge-witness.json) |
| **Functional issues - TypeSpec**                                             |            0 |                                                                                                                                                                          0 |
| **TypeSpec Improvements**                                                    |            0 |                                                                                                                                                                          0 |
| **Needs investigation**                                                      |            0 |                                                                                                                                                                          0 |
| **Outside comparison scope**                                                 |            0 |                                                                                                                                                                          0 |
| **Total (unique observed cases)**                                            |        **0** |                                                                                                                                                                      **1** |

DataBoxEdge's selected `2023-12-01` Swagger has
`DataBoxEdgeDevice.properties -> DataBoxEdgeDeviceProperties`. That bag has a
literal `systemData` property referencing common-types `systemData`, marked
`readOnly: true`. Its authored target is `models.tsp:1447:3` in the detailed
witness; older prose also cites line 1448. The witness's source and Swagger hashes
are retained, not replaced by this line-number correction.

The schema key order is `type`, `description`, `properties`. The explanatory
Swagger helper tests `if (result)` on an empty array, which is truthy in
JavaScript, and returns before the later child containing `systemData`. The
TypeSpec linter reads the recognized resource's immediate/inherited properties
and captures one warning before suppression. This maps to Functional issues -
Swagger. Retain the TypeSpec check; this report does not authorize an upstream fix.

## Function-level coverage

| Swagger behavior                                      | TypeSpec outcome and limit                                                                                                                                                                                                               |
| ----------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Direct `systemData` in a resource properties bag      | **Covered for recognized ARM resources.** DataBoxEdge is a real violating witness; canonical tests and published incorrect/correct snippet controls distinguish forbidden bag placement from valid envelope metadata.                    |
| Case variants and inherited properties                | **Covered within that scope.** TypeSpec matches authored names case-insensitively; canonical tests include three casings and inherited/spread properties. Swagger explicitly searches `systemData`, then `SystemData`, not every casing. |
| Recursive descendants and arbitrary non-resource bags | **Different, bounded policy.** The current TypeSpec rule does not traverse arbitrary nested bags; the rejected recursive implementation and its AzureDataTransfer finding are historical, not current misses or approved full parity.    |
| JSON aliases and embedded resource envelopes          | **Not added to this rule's predicate.** Authored-name controls retain this limit; legitimate embedded envelopes must not be called violations solely because nested metadata exists.                                                     |

## Notes

- **Count basis:** Zero valid Swagger groups and one valid TypeSpec resource/property group; billingData excluded.
- **Difference:** Valid groups `0 - 1 = -1`.
- **Raw difference:** `0 - 1 = -1`; 489 of 490 raw project counts equal, Swagger-higher excess zero and TypeSpec-higher excess one.
- **Percentage:** Not applicable. Zero genuine Swagger hits means no baseline recall denominator. Controls demonstrate supported behavior; they do not turn the extra TypeSpec finding into 100% corpus recall.
- **Executed controls:** [Eight actual-package controls and 37 portable controls](https://github.com/msyyc/typespec-azure/blob/c6937d5d0fca468f708736affa74e496fee0305c/migration-evidence/tasks/system-data-in-properties-bag/controls.json) are historical execution evidence, with their recorded compiler `1.17.0`/Azure `0.73.0` closure. They cover direct/inherited placement, valid envelope/embedded placement, alias boundaries, activation and suppression. Six unrelated migration controls were pre-excluded. These are not execution of every broader Swagger recursive branch under the later 490-project closure.
- **TypeSpec impact and files:** 1 compiling projects have scoped observed configured or captured suppressed diagnostics; 1 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4338` is retained only as historical assessment provenance, not as an impacted-file count.
- **Population scope:** 490 successful ARM projects, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`, selected-version Swagger versus source-program TypeSpec.
- **Revisions and run policy:** Latest recorded candidate `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, compiler `1.18.1`; baseline `swagger-arm-20261117-6eeeaa99`, `frozen-reference`, target-only with exhaustive suppression capture. Frozen installed Swagger producer: rulesets `2.2.6` / linter `2.2.4`; newer explanatory source is not a replacement producer receipt.
- **Validation:** Source/tests, saved controls and published witness inspected. The [named-cache audit](named-cache-audit.json) found 490 successful `run-7-presupp` rows, but runner/entrypoint fingerprints do not bind them to immutable source/core and the complete loaded payload. The separate unfinished `run-8` folders have no individual outputs and cannot supply that binding. No individual cache diagnostics imported, new execution or full-recursive approval claimed.
- **Evidence:** [Assessed source tests](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/test/rules/no-reserved-resource-property.test.ts), [producer audit](https://github.com/msyyc/typespec-azure/blob/c6937d5d0fca468f708736affa74e496fee0305c/migration-evidence/tasks/system-data-in-properties-bag/producer-audit.json), [historical scope decisions](https://github.com/msyyc/typespec-azure/blob/c6937d5d0fca468f708736affa74e496fee0305c/migration-evidence/tasks/system-data-in-properties-bag/evidence-details.md), and [latest capture manifest](https://github.com/msyyc/typespec-azure/blob/c6937d5d0fca468f708736affa74e496fee0305c/migration-evidence/tasks/system-data-in-properties-bag/runs/wave1-20261216/manifest.json).
