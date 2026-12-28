# Migration report: `NoErrorCodeResponses`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/9e03f00be50eb31a81c14cd9a86315883698bde5/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [NoErrorCodeResponses](https://github.com/Azure/azure-openapi-validator/blob/55717c46eebaa1e25b403510c9f131f3aaa395e9/packages/rulesets/src/spectral/functions/no-error-code-responses.ts).
- **TypeSpec rules:** [use-standard-response-codes](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/use-standard-response-codes.ts).
- **Implementation PR:** [Azure/typespec-azure#5556](https://github.com/Azure/typespec-azure/pull/5556)

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |   Percentage | TypeSpec impacted projects | TypeSpec spec files |
| -----------------------------: | ------------------------------: | -----------: | -------------------------: | ------------------: |
|                            155 |                           0-398 | Not assessed |                         78 |               4,338 |

The 155 original invalid-code keys occupy 153 operations. BillingBenefits' PATCH 404 is independently valid Swagger/source evidence, but its documented TypeSpec event cannot be independently recovered. The full 398 owner warnings cap possible distinct groups but are not wholesale credited to this member; exact check filtering/target grouping is pending.

## Why diagnostic counts differ

Groups retain original project/path/method/explicit-code identity. GET/PATCH set messages can overlap this requirement and cannot be attributed by message family alone.

| Comparison                       |      Swagger |     TypeSpec | Explanation                                                                                                                                                                            |
| -------------------------------- | -----------: | -----------: | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 | Not assessed | Not assessed | Complete original-code/operation/TypeSpec-warning edges are not retained; project hits or raw subtraction cannot supply them.                                                          |
| Swagger False positives          |            0 |            - | All 155 explicit codes in retained evaluated documents independently violate the original allowed set.                                                                                 |
| TypeSpec False Positives         |            - | Not assessed | BillingBenefits' source violation remains; a complete captured target/check validity ledger is missing.                                                                                |
| Functional issues                | Not assessed | Not assessed | Admissible current target events are needed to count affected original-code cases.                                                                                                     |
| TypeSpec Improvements            |            - | Not assessed | Broader PATCH policy is not automatically extra original-code coverage; exact scoped events remain unadmitted.                                                                         |
| Grouped cases (all observations) |          155 | Not assessed | Original code keys complete; exact TypeSpec member target groups missing.                                                                                                              |
| Raw diagnostics                  |          155 |          122 | Known explicit-code message-family subtotal only. GET/PATCH warning contributions to the same original check are not completely attributed; the full 398 owner total remains separate. |

Matching grouped totals do not imply individual diagnostics pair, and shared keys do not establish operation-level, path-level, or API-version-level parity.

## One-sided cases

Exact case-level one-sided/shared sets are **not assessed**.

| Disposition                                                                                          |     Swagger-only |    TypeSpec-only |
| ---------------------------------------------------------------------------------------------------- | ---------------: | ---------------: |
| **Swagger False positives**                                                                          |                0 |                0 |
| **TypeSpec False Positives**                                                                         |                0 |     Not assessed |
| **Functional issues - Swagger**                                                                      |                0 |                0 |
| **Functional issues - TypeSpec**                                                                     |                0 |                0 |
| **TypeSpec Improvements**                                                                            |                0 |                0 |
| **Needs investigation**                                                                              |     Not assessed |     Not assessed |
| &nbsp;&nbsp;Compound GET/PATCH warning attribution and source-only targets need event evidence       |     Not assessed |     Not assessed |
| **Outside comparison scope**                                                                         |                0 |     Not assessed |
| &nbsp;&nbsp;Full 180-warning PATCH slice requires exact-check exclusion, not an assumed 168 subtotal |                0 |     Not assessed |
| **Total (unique observed cases)**                                                                    | **Not assessed** | **Not assessed** |

The frozen shard contains **three PATCH code occurrences at two operations**: BillingBenefits 404 and AppService 400/404 at one VnetRoute PATCH. The old “twelve direct PATCH matches” claim is not supported by the wire inventory. AppService also has one PUT with 400/404; these are the only two original multi-code operation groups. Seventy-one operations overlap the GET member, and those original checks must not be merged.

_Comparison limits (non-additive):_ source/latest-emitted scope, Search/deploymentStacks source-only claims, compound policy/return-target messages and member overlap. The recorded 302 non-GET owner subtotal is 122 explicit-code + 180 PATCH warnings, not a complete NoErrorCodeResponses counterpart total.

## Function-level coverage

| Swagger behavior                              | TypeSpec outcome and limit                                                                                                                                                                                                             |
| --------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Explicit code outside 200/201/202/204/default | **Source predicate covered** — default loop reports disallowed code/range; GET/PATCH set branches must be checked for the exact same violation. Complete event attribution pending.                                                    |
| Two invalid codes at one operation            | **Granularity differs** — actual AppService source/schema example retains both original checks; a single policy warning is not an automatic per-code bijection.                                                                        |
| PATCH explicit errors                         | **Required source/Swagger evidence must remain** — BillingBenefits' original check is confirmed; its documented TypeSpec event is pending recovery. AppService's two wire checks cannot be replaced by eleven inferred source matches. |
| Broader PATCH sets/body requirement           | **Separate requirement** — source implementation does not approve retiring the original explicit-code policy or counting unrelated checks as coverage.                                                                                 |

## Notes

- **Count basis:** 155 independent valid original code keys at 153 operations; TypeSpec valid relevant groups bounded 0–398 pending exact target/check filtering and independent event adjudication. Distinct codes remain separate.
- **TypeSpec impact and files:** 78 recorded full-owner diagnostic-bearing projects out of 490, not member-specific source-owning impact. The 4,338 unique project-source snapshot `.tsp` paths cover all inputs, not installed/generated or exhaustive compiler closure.
- **Percentage:** not assessed; all-project overlap is not original-code recall.
- **Difference:** valid grouped difference bounded 155 − 398 through 155 − 0 = −243 to +155; not an exact scope-complete gap.
- **Raw difference:** complete same-check difference not assessed. Known explicit-code subtotal 155 − 122 = +33 omits relevant GET/PATCH contributions; old 155 − 302 = −147 is an unfiltered non-GET comparison, not member attribution.
- **Population scope:** shared 490/490 ARM production capture, zero failures/exclusions/suppressed findings.
- **Revisions and run policy:** source `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, compiler 1.18.1, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`; report-only saved-data recount, no rerun.
- **Validation:** actual source/tests inspected; historical source/control/suppression scope preserved. Named caches contain candidate raw events, but completed driver/worker-option and source/package payload binding to the reported target-only capture are missing. Unknown-profile events are not imported.
- **Evidence:** [source/schema and corrected PATCH audit](../../report-refresh-assessment.md), [recount](../../report-refresh-counts.json), [main report](../../migration.md), [historical project analysis](../../evidence-details.md).
