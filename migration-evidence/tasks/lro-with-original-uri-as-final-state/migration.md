# Migration report: `LroWithOriginalUriAsFinalState`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [LroWithOriginalUriAsFinalState](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/packages/rulesets/src/spectral/az-arm.ts), [sibling-GET function](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/packages/rulesets/src/spectral/functions/lro-original-uri.ts).
- **TypeSpec rules:** [no-operation-at-original-uri](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-core/src/lro-helpers.ts#L480-L497), [invalid-final-state](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-core/src/state/final-state.ts#L40-L48).
- **Implementation PR:**

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |     Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | -------------: | -------------------------: | ---------------------------: |
|                              0 |                               1 | Not applicable |                          1 |                            1 |

The one valid TypeSpec source-policy finding is an explicit **POST**, outside the original Swagger rule's PUT/PATCH/DELETE selector. Zero Swagger positives cannot measure recall or establish full semantic coverage.

## Why diagnostic counts differ

Groups are project/operation/explicit-original-URI sibling-GET checks.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                                                                              |
| -------------------------------- | ------: | -------: | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |       0 |        0 | The captured POST is outside the original selector; there is no observed comparable overlap. Zero is not a recall result.                                                                |
| Swagger False positives          |       0 |        - | No captured original Swagger observations.                                                                                                                                               |
| TypeSpec False Positives         |       - |        0 | The explicit POST has no sibling GET and violates the TypeSpec explicit-original-URI requirement; suppression does not make it invalid.                                                  |
| Functional issues                |       0 |        0 | No captured original-rule finding exposes the documented implicit/raw-extension gaps. Source-proven missing branches remain in Function-level coverage, not invented corpus case counts. |
| TypeSpec Improvements            |       - |        0 | No extra finding inside the original PUT/PATCH/DELETE comparison; the observed POST is classified outside scope.                                                                         |
| Grouped cases (all observations) |       0 |        1 | Zero Swagger groups; one TypeSpec-only POST source-policy group.                                                                                                                         |
| Raw diagnostics                  |       0 |        1 | TypeSpec 0 configured + 1 captured suppressed at AlertsAPI `routes.tsp:55`. This is not a configured-zero compliance result.                                                             |

Matching grouped totals do not imply individual diagnostics pair, and shared keys do not establish operation-level, path-level, or API-version-level parity.

## One-sided cases

There are **0 Swagger-only**, **1 TypeSpec-only** and **0 shared** observed groups.

| Disposition                                                                                                                                                   | Swagger-only | TypeSpec-only |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------- | -----------: | ------------: |
| **Swagger False positives**                                                                                                                                   |            0 |             0 |
| **TypeSpec False Positives**                                                                                                                                  |            0 |             0 |
| **Functional issues - Swagger**                                                                                                                               |            0 |             0 |
| **Functional issues - TypeSpec**                                                                                                                              |            0 |             0 |
| **TypeSpec Improvements**                                                                                                                                     |            0 |             0 |
| **Needs investigation**                                                                                                                                       |            0 |             0 |
| **Outside comparison scope**                                                                                                                                  |            0 |             1 |
| &nbsp;&nbsp;Explicit POST original-URI override, outside PUT/PATCH/DELETE selector; [source witness](evidence-details.md#detailed-causal-notes-and-witnesses) |            0 |             1 |
| **Total (unique observed cases)**                                                                                                                             |        **0** |         **1** |

Security AlertsAPI's `simulate` uses `@post @useFinalStateVia("original-uri")` at `routes.tsp:55`; its authored suppression is at line 50. The saved Swagger selector only visits PUT/PATCH/DELETE. The TypeSpec explicit-override branch requires a sibling GET and therefore produces the captured suppressed warning. Preserve the valid source-policy finding without calling it an original-rule match.

_Comparison limits (non-additive):_ implicit/computed original-uri PUTs, raw OpenAPI overrides and invocations that never resolve `getLroMetadata` remain missing execution/semantic branches. The old phrase “accepted boundary” had no policy-approval evidence and is not retained as approval.

## Function-level coverage

| Swagger behavior                                                       | TypeSpec outcome and limit                                                                                                                                                                                                                  |
| ---------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Explicit original-uri on PUT/PATCH without sibling GET                 | **Predicate covered when metadata resolves** — source tests both final state and explicit override before querying the actual same-path GET. Recorded synthetic compliant/violating controls support this narrow branch, not corpus recall. |
| Explicit original-uri with sibling GET                                 | **Compliant branch** — actual [protocol tests](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-core/test/lro-protocol.test.ts) test sibling presence/absence.                 |
| Explicit original-uri DELETE                                           | **Rejected upstream by `invalid-final-state`** — actual source permits only PUT/PATCH/POST. Do not attribute DELETE to `no-operation-at-original-uri`.                                                                                      |
| Implicit/computed original-uri PUT without an explicit override        | **Missing original check scope** — helper requires `finalStateOverride === originalUri`; emitted original-uri alone can be insufficient. No captured original positive measures this branch.                                                |
| Raw OpenAPI options or `--no-emit` without a metadata-resolving caller | **Not covered by this invocation path** — neither raw extension parsing nor unconditional lint activation exists here. These remain gaps/limits, not approved retirement.                                                                   |

## Notes

- **Count basis:** zero valid original observations and one independently valid TypeSpec explicit-POST source finding; the comparable original scope has zero findings on both sides.
- **TypeSpec impact and files:** 1 compiling projects have scoped observed configured or captured suppressed diagnostics; 1 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4,338` is retained only as historical assessment provenance, not as an impacted-file count.
- **Percentage:** not applicable: the valid original Swagger denominator is zero. Four historically reported synthetic controls do not turn this into 100% corpus recall.
- **Difference:** 0 − 1 = −1 valid grouped source-policy findings; in the original PUT/PATCH/DELETE scope it is 0 − 0 = 0.
- **Raw difference:** 0 − 1 = −1 including the captured suppressed POST; Swagger-higher 0, TypeSpec-higher 1; 489/490 project raw counts equal. [Captured accounting](runs/batch-20261215/coverage.json).
- **Population scope:** recorded 490/490 ARM projects, zero failures/exclusions; production baseline `swagger-arm-20261117-6eeeaa99`, not staging or whole data-plane coverage.
- **Revisions and run policy:** assessed source `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, compiler 1.18.1, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`. [Manifest](runs/batch-20261215/manifest.json) retains source/target-only/frozen-reference/exhaustive suppression policy. No new corpus or control was run.
- **Validation:** historical report records four synthetic controls; source/protocol tests were inspected at the assessed revision. The retained report does not include four standalone execution receipts, so this refresh does not upgrade them to independently rerun gates. Missing original branches require guideline/owner decisions and question-driven controls before any full equivalence claim.
- **Evidence:** [provenance and exact POST witness](evidence-details.md), [deterministic refresh recount](report-refresh-counts.json). No implementation/enablement PR or policy approval is invented.
