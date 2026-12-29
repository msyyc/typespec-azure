# Migration report: `ResponseSchemaSpecifiedForSuccessStatusCode`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [ResponseSchemaSpecifiedForSuccessStatusCode / RPC-Put-V1-24](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/packages/rulesets/src/spectral/functions/response-schema-specified-for-success-status-code.ts).
- **TypeSpec rules:** [no-response-body](https://github.com/Azure/typespec-azure/blob/4782bf32fc101ca7a4e961fba1180af3a9af1430/packages/typespec-azure-resource-manager/src/rules/no-response-body.ts), scoped to actual PUT 200/201 required-body events.
- **Implementation PR:** [Azure/typespec-azure#6489](https://github.com/Azure/typespec-azure/pull/6489)

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |                                      Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | ----------------------------------------------: | -------------------------: | ---------------------------: |
|                              9 |                               9 | 100% (proposed Swagger baseline context recall) |                          6 |                            6 |

Each group retains project/PUT route/status/missing-body check. All nine captured original violations and selected TypeSpec events are PUT 200. This is not the owner's entire default-message family: its 66 events include other verbs and 21 first-404 false positives. All nine scoped events are captured suppressed, not configured compliance.

## Why diagnostic counts differ

Validity is checked independently from actual source/selected bodies and saved schemas. Same-check pairs additionally use the exact recorded operation, project/route/PUT/status and body predicate; an AST candidate or equal total alone is insufficient.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                                                                        |
| -------------------------------- | ------: | -------: | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |       9 |        9 | Every valid original PUT/status context has one actual source/selected/wire counterpart; [complete accounting](runs/refresh-20261228-pr6489/accounting.json).                      |
| Swagger False positives          |       0 |        - | All nine original contexts have an existing 200 response with no schema.                                                                                                           |
| TypeSpec False Positives         |       - |        0 | All nine scoped PUT200 events have missing actual source/selected bodies. The 21 broader first-404 false positives are explicitly excluded checks, not hidden by this scoped zero. |
| Functional issues                |       0 |        0 | No confirmed missing current captured PUT200/201 check. The source's first-response limit still blocks general equivalence.                                                        |
| TypeSpec Improvements            |       - |        0 | No unmatched current PUT200/201 group. Broader valid non-PUT findings do not inflate original recall.                                                                              |
| Grouped cases (all observations) |       9 |        9 | Nine shared contexts, zero one-sided groups in this actual check slice.                                                                                                            |
| Raw diagnostics                  |      23 |        9 | Network repeats one PUT200 context as 15 observations; the other eight occur once. TypeSpec is 0 configured + 9 suppressed; full owner 379 is separately retained.                 |

Matching grouped totals do not imply individual diagnostics pair, and shared keys do not establish operation-level, path-level, or API-version-level parity outside the evidenced checks.

## One-sided cases

There are **0 Swagger-only**, **0 TypeSpec-only** and **9 shared** groups in the PUT200/201 slice.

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

The only scoped raw-count difference is Network `SwapResources.create` at `SwapResource.tsp:129`: 15 repeated original observations, one actual bodyless PUT200 event. All other original contexts pair once. Preserve their raw input attribution rather than claiming fourteen extra defects.

**Broader owner limitation, not additional one-sided cases:** 21 captured default events first select a bodyless 404 (Search 2, AppService 19) and incorrectly emit the success-body message. The remaining 45 default-family events are valid actual 2xx source-policy findings: nine mapped PUTs and 36 other-verb checks. [Exact current false-positive example and ledger](report-refresh-assessment.md#first-404-false-positives). For [Azure/typespec-azure#6439](https://github.com/Azure/typespec-azure/issues/6439); its historical “not planned” closure is not approval of wrong-status diagnostics.

_Comparison limits (non-additive):_ source/latest-service version, unfiltered owner predicates, first-response ordering, HEAD and POST200 exemptions, and actual template/inherited endpoint behavior remain explicit. Neither 379 old/new equality nor nine corpus matches establishes full rule equivalence.

## Function-level coverage

| Swagger behavior                                      | TypeSpec outcome and limit                                                                                                                                                                                                                                                                                                                                       |
| ----------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Existing PUT 200/201 must have a schema/body          | **Covered in all nine captured original contexts** — actual source/selected 200 bodies are absent and the retained same-status wire schemas are missing. No observed 201 positive proves that branch's complete coverage.                                                                                                                                        |
| Inspect each 200 and 201 response independently       | **Partial source behavior** — Swagger loops both statuses; TypeSpec checks only the first response other than 202/204. An earlier body-bearing 200 can hide a later empty 201. No current corpus miss is invented; [source-backed limit](report-refresh-assessment.md#first-response-and-exemption-limits).                                                      |
| Reject only relevant success-body absence             | **Confirmed broader TypeSpec defect** — 21 first-404 events violate the documented 2xx predicate, outside the mapped PUT slice. Keep the existing issue and exact current counts visible.                                                                                                                                                                        |
| Template aliases and concrete inherited PUT endpoints | **Controlled repair at this head** — [26 focused tests](https://github.com/Azure/typespec-azure/blob/4782bf32fc101ca7a4e961fba1180af3a9af1430/packages/typespec-azure-resource-manager/test/rules/no-response-body.test.ts) preserve independent inherited targets and compliant bodies. Six canonical/instrumented compilations agree; no author rerun claimed. |
| HEAD and POST/DELETE200 behavior                      | **Separate explicit exemptions** — HEAD returns before all checks; POST/DELETE200 are exempt from the required-body branch. These are not PUT200/201 gaps or approved retirement of other policies.                                                                                                                                                              |

## Notes

- **Count basis:** nine valid original project/PUT/status groups and nine valid actual operation targets, with nine independently proven same-check pairs. Distinct statuses are not collapsed merely because original diagnostics share a PUT path.
- **TypeSpec impact and files:** 6 compiling projects have scoped observed configured or captured suppressed diagnostics; 6 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4,342` is retained only as historical assessment provenance, not as an impacted-file count.
- **Percentage:** proposed baseline context recall = 9/(9+0) × 100 for the observed original PUT check. It does not prove first-response/201/general semantic coverage or migration acceptance.
- **Difference:** 9 − 9 = 0 valid scoped grouped findings.
- **Raw difference:** 23 − 9 = (15 − 1)+(8 − 8) = +14; Swagger-higher excess 14, TypeSpec-higher 0; 489/490 projects have equal scoped raw counts. [Project ledger](runs/refresh-20261228-pr6489/project-accounting.csv).
- **Population scope:** one coordinator-owned PR6489 capture completed 490/490 ARM projects, zero failures/unassessed projects, exhaustive suppression and source/selected/event/AST/HTTP/version invariants passed. Original Swagger stayed frozen.
- **Revisions and run policy:** candidate `4782bf32fc101ca7a4e961fba1180af3a9af1430`, core `b2a2faf41ffed43c2cb790c14691709c2b090c2a`, compiler 1.19.0, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`; [manifest](runs/refresh-20261228-pr6489/manifest.json) records 2,162.13 seconds under 3,600. Full owner 379 comprises 260 shouldBeEmpty202, 41 shouldBeEmpty200, 12 shouldBeEmpty204 and 66 default events. This report includes nine and excludes 370, retaining the complete status/verb/family ledger.
- **Validation:** 26 focused tests, six controlled compilations, all 15 archives/3,005 members and full baseline-before/after integrity passed; [validation](runs/refresh-20261228-pr6489/validation.json), [controls](runs/refresh-20261228-pr6489/controls.json). Every indexed packet file is included unchanged. Normal default activation, PR-wide CI, public replay/publication and acceptance are not certified here.
- **Evidence:** [current cases/decisions](report-refresh-assessment.md), [complete accounting including 21 broader false positives](runs/refresh-20261228-pr6489/accounting.json), [raw events](runs/refresh-20261228-pr6489/native-results.json.gz), [semantic metadata](runs/refresh-20261228-pr6489/semantic-metadata.json.gz), [historical scope only](evidence-details.md). Shared379 warnings are not counted once per report.
