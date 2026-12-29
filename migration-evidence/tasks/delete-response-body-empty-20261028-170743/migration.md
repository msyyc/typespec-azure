# Migration report: `DeleteResponseBodyEmpty`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [DeleteResponseBodyEmpty / RPC-Delete-V1-04](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/packages/rulesets/src/spectral/az-arm.ts#L287-L297).
- **TypeSpec rules:** [no-response-body](https://github.com/Azure/typespec-azure/blob/4782bf32fc101ca7a4e961fba1180af3a9af1430/packages/typespec-azure-resource-manager/src/rules/no-response-body.ts), scoped to actual DELETE 200/204 forbidden-body checks.
- **Implementation PR:** [Azure/typespec-azure#6489](https://github.com/Azure/typespec-azure/pull/6489)

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |                                      Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | ----------------------------------------------: | -------------------------: | ---------------------------: |
|                             45 |                              47 | 100% (proposed Swagger baseline context recall) |                         21 |                           30 |

The grouping unit retains project/operation/DELETE/status: 200 and 204 on one operation are different checks. All 47 TypeSpec findings are captured suppressed events; zero configured warnings is not compliance. The same PR6489 packet supplies the separate PUT-body report, but its full 379 warnings are not attributed to either member wholesale.

## Why diagnostic counts differ

Independent saved schema and actual body predicates establish validity. Pairing additionally requires the recorded event's operation, exact source/selected route and verb, matching numeric status/body, and the same retained wire response. AST associations alone do not pair checks.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                                               |
| -------------------------------- | ------: | -------: | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |      45 |       45 | All original DELETE/status contexts have one actual same-check TypeSpec event; [full accounting](runs/refresh-20261228-pr6489/accounting.json).           |
| Swagger False positives          |       0 |        - | All 45 saved 200/204 schemas are truthy, including empty schema objects that still represent bodies.                                                      |
| TypeSpec False Positives         |       - |        0 | All 47 selected events have actual DELETE 200/204 bodies. Source-only findings remain valid under source policy.                                          |
| Functional issues                |       0 |        0 | No confirmed missing current captured DELETE 200/204 check. Broader first-response/HEAD/POST boundaries are not blanket equivalence.                      |
| TypeSpec Improvements            |       - |        0 | Both extra source findings are outside the selected emitted comparison, not additional emitted matches.                                                   |
| Grouped cases (all observations) |      45 |       47 | Swagger 45 shared + 0 one-sided; TypeSpec 45 corresponding + 2 source-only targets.                                                                       |
| Raw diagnostics                  |      45 |       47 | Scoped TypeSpec is 41 DELETE-200 + 6 DELETE-204 events. The full owner's 12 shouldBeEmpty204 messages include five GET and one POST event, excluded here. |

Matching grouped totals do not imply individual diagnostics pair, and shared keys do not establish operation-level, path-level, or API-version-level parity outside the evidenced checks.

## One-sided cases

The selected comparison contains **0 Swagger-only**, **2 TypeSpec-only** and **45 shared** groups.

| Disposition                                                                                                            | Swagger-only | TypeSpec-only |
| ---------------------------------------------------------------------------------------------------------------------- | -----------: | ------------: |
| **Swagger False positives**                                                                                            |            0 |             0 |
| **TypeSpec False Positives**                                                                                           |            0 |             0 |
| **Functional issues - Swagger**                                                                                        |            0 |             0 |
| **Functional issues - TypeSpec**                                                                                       |            0 |             0 |
| **TypeSpec Improvements**                                                                                              |            0 |             0 |
| **Needs investigation**                                                                                                |            0 |             0 |
| **Outside comparison scope**                                                                                           |            0 |             2 |
| &nbsp;&nbsp;Policy's explicitly SDK-scoped deleteById; [exact example](report-refresh-assessment.md#policy-deletebyid) |            0 |             1 |
| &nbsp;&nbsp;Search's client-only DELETE override; [exact example](report-refresh-assessment.md#search-client-override) |            0 |             1 |
| **Total (unique observed cases)**                                                                                      |        **0** |         **2** |

Policy `client.tsp:94` declares `@scope("java,csharp,go,python")` and DELETE `/{policyAssignmentId}`, with a body-bearing 200. It has a selected HTTP candidate, but no matching retained AutoRest wire operation: selected HTTP presence alone is not emitted inventory. Search `client.tsp:499` is an explicit client override whose actual route lacks the `privateEndpointConnections` literal segment; no selected-service candidate or matching wire route exists. Neither is a second occurrence of its primary service operation.

The old 53-event slice included six non-DELETE 204 events. The new correct slice is 47; this is a **check-scope correction**, not proof that six warnings were fixed or that unchanged full-owner totals imply unchanged cases. For [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438).

_Comparison limits (non-additive):_ source program versus selected service/Swagger version, SDK-scoped operations and authored suppressions remain explicit. DELETE 202, non-DELETE 204 and required-body families are excluded checks, not erased observations.

## Function-level coverage

| Swagger behavior                                                  | TypeSpec outcome and limit                                                                                                                                                                                                                                                                          |
| ----------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| DELETE 200/204 must not have a response schema/body               | **Covered in all 45 captured original contexts** — actual source/selected bodies and wire schemas match. Distinct statuses are retained even at one source location.                                                                                                                                |
| Explicit body, bodyRoot, implicit payload and empty-schema object | **Source/tests cover the shapes** — [26 focused tests](https://github.com/Azure/typespec-azure/blob/4782bf32fc101ca7a4e961fba1180af3a9af1430/packages/typespec-azure-resource-manager/test/rules/no-response-body.test.ts), plus actual captured 200/204 body facts; `"schema": {}` is not no body. |
| Concrete aliases/inherited generic-interface endpoints            | **Guard repair controlled at this head** — source excludes template declarations/instances while tests preserve exposed aliases and independent inherited endpoints. Old/new aggregate counts are not a code-effect isolation test.                                                                 |
| Headers-only/standard empty DELETE responses                      | **Recorded compliant controls** — six canonical/instrumented positive/compliant/suppressed compilations agree; no author rerun claimed.                                                                                                                                                             |
| HEAD, POST 200, first-response and other status families          | **Separate limits** — HEAD is skipped; POST/DELETE 200 are exempt only from the required-body branch. First-response/non-2xx limitations remain in the owner's broader default family; they do not change the scoped forbidden DELETE 200/204 checks.                                               |

## Notes

- **Count basis:** 45 independently valid original DELETE/status groups and 47 valid actual operation/status targets; 45 same-check pairs and two source-only findings. All 47 scoped events are suppressed; distinct checks sharing a location are not deduplicated.
- **TypeSpec impact and files:** 21 compiling projects have scoped observed configured or captured suppressed diagnostics; 30 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4,342` is retained only as historical assessment provenance, not as an impacted-file count.
- **Percentage:** proposed baseline context recall = 45/(45+0) × 100. It is not a raw ratio, full-owner equivalence or migration acceptance.
- **Difference:** 45 − 47 = −2 valid grouped source/context findings; the two SDK-only targets are not missing Swagger defects.
- **Raw difference:** 45 − 47 = −2; Swagger-higher excess 0, TypeSpec-higher 2; 488/490 projects have equal scoped raw counts. [Project ledger](runs/refresh-20261228-pr6489/project-accounting.csv).
- **Population scope:** one coordinator-owned PR6489 source/target-only capture completed 490/490 ARM projects, zero failures/unassessed projects, exhaustive suppression and original event/AST/HTTP/version invariants passed. Original Swagger stayed frozen.
- **Revisions and run policy:** candidate `4782bf32fc101ca7a4e961fba1180af3a9af1430`, core `b2a2faf41ffed43c2cb790c14691709c2b090c2a`, compiler 1.19.0, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`. [Manifest](runs/refresh-20261228-pr6489/manifest.json) records 2,162.13 seconds under 3,600. Full owner 379 = 260 shouldBeEmpty202 + 66 default + 41 shouldBeEmpty200 + 12 shouldBeEmpty204; this report includes 47 and excludes 332 with the complete ledger.
- **Validation:** 26 focused tests, six controlled compilations, all 15 archive/3,005 payload members and full baseline-before/after integrity passed; [validation](runs/refresh-20261228-pr6489/validation.json), [controls](runs/refresh-20261228-pr6489/controls.json). Every manifest-indexed packet file is retained unchanged. Normal default activation, PR-wide CI, public replay/publication and acceptance are not certified here.
- **Evidence:** [current cases/decisions](report-refresh-assessment.md), [deterministic accounting and exclusions](runs/refresh-20261228-pr6489/accounting.json), [raw events](runs/refresh-20261228-pr6489/native-results.json.gz), [semantic metadata](runs/refresh-20261228-pr6489/semantic-metadata.json.gz), [historical scope only](evidence-details.md). Shared packet warnings must not be summed once per report.
