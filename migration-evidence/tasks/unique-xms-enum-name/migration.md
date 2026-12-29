# Migration report: UniqueXmsEnumName

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [UniqueXmsEnumName / R4005](https://github.com/Azure/azure-openapi-validator/blob/e1b8b207a196cf2fc288593efec22e6e38ab98d5/packages/rulesets/src/native/legacyRules/UniqueXmsEnumName.ts).
- **TypeSpec rules:** [@azure-tools/typespec-client-generator-core/duplicate-client-name](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-client-generator-core/src/validations/types.ts), a library validation diagnostic, alongside compiler `duplicate-symbol` prevention; neither is a `$linter.rules` rule.
- **Implementation PR:**

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |     Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | -------------: | -------------------------: | ---------------------------: |
|                              0 |                               0 | Not applicable |                          0 |                            0 |

Zero corpus findings support no positive recall claim. Missing case-insensitive, cross-namespace and activation behavior remains material despite the empty corpus.

## Why diagnostic counts differ

Groups would identify the conflicting enum contract and project, not all declarations with similar names. The measured corpus contains no diagnostic groups.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                              |
| -------------------------------- | ------: | -------: | ---------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |       0 |        0 | Empty measured overlap; no positive same-check relation or semantic-equivalence conclusion follows.                                      |
| Swagger False positives          |       0 |        - | No observed findings to adjudicate.                                                                                                      |
| TypeSpec False Positives         |       - |        0 | No observed findings to adjudicate. Synthetic exact-name rejection need not match Swagger's identical-enum exception.                    |
| Functional issues                |       0 |        0 | Zero affected corpus groups, not zero missing predicates. Case, namespace, identical-enum exemptions and activation limits remain below. |
| TypeSpec Improvements            |       - |        0 | No additional corpus findings; compiler prevention is separate evidence.                                                                 |
| Grouped cases (all observations) |       0 |        0 | All 490 project receipts contain zero occurrences.                                                                                       |
| Raw diagnostics                  |       0 |        0 | Zero configured and zero captured suppressed TypeSpec diagnostics; diagnostic is an error, not a suppressible lint warning.              |

Matching grouped totals do not imply individual diagnostics pair, and shared keys do not establish operation-level, path-level, or API-version-level parity.

## One-sided cases

There are zero Swagger-only, zero TypeSpec-only and zero shared observed groups.

| Disposition                       | Swagger-only | TypeSpec-only |
| --------------------------------- | -----------: | ------------: |
| **Swagger False positives**       |            0 |             0 |
| **TypeSpec False Positives**      |            0 |             0 |
| **Functional issues - Swagger**   |            0 |             0 |
| **Functional issues - TypeSpec**  |            0 |             0 |
| **TypeSpec Improvements**         |            0 |             0 |
| **Needs investigation**           |            0 |             0 |
| **Outside comparison scope**      |            0 |             0 |
| **Total (unique observed cases)** |            0 |             0 |

_Comparison limit (overlapping, not additional cases):_ an empty corpus cannot settle incompatible-enum comparison, identical-enum acceptance, inline literal naming or cross-namespace composition. These are behavior/control gaps, not observed one-sided cases.

## Function-level coverage

| Swagger behavior                                                                                                              | TypeSpec outcome and limit                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| ----------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Composed same-version definition traversal, case-folded `x-ms-enum.name`, incompatible type/modelAsString/values/order checks | **Partial/different.** [Swagger source](https://github.com/Azure/azure-openapi-validator/blob/e1b8b207a196cf2fc288593efec22e6e38ab98d5/packages/rulesets/src/native/legacyRules/UniqueXmsEnumName.ts) compares enum contracts and allows matching contracts; its conditional-expression precedence must be respected, not paraphrased as an independently tested ideal predicate. [Swagger violating/compliant tests](https://github.com/Azure/azure-openapi-validator/blob/e1b8b207a196cf2fc288593efec22e6e38ab98d5/packages/rulesets/src/native/tests/composite-azure-tests.ts#L39-L49) remain retained source controls, not new execution. |
| Exact duplicate declarations in one namespace                                                                                 | **Compiler-prevented authoring shape.** `duplicate-symbol` prevents exact declarations. This does not implement case-insensitive serialized-name comparison or preserve Swagger's matching-enum exception.                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| Exact duplicate client names in one namespace                                                                                 | **Covered narrower diagnostic.** [TypeSpec namespace/core traversal](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-client-generator-core/src/validations/types.ts#L245-L345) uses case-sensitive duplicate tracking. [Model/enum/union controls](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-client-generator-core/test/decorators/client-name.test.ts#L318-L351) prove exact collisions, not full Swagger parity.                                                                                                      |
| `Status` versus `status`, with or without other client-name annotations                                                       | **Missing Swagger scope.** [Language-scope gate](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-client-generator-core/src/validations/types.ts#L47-L51) and [scope discovery](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-client-generator-core/src/validations/types.ts#L210-L223) explain the two retained zero-diagnostic controls; exact-name tracking is case-sensitive. No approval to retire this behavior is evidenced.                                                                                          |
| Same client enum name across namespaces; inline/generated enum contracts                                                      | **Missing/unassessed.** The retained `A.ColorA`/`B.ColorB` control is clean because namespaces are checked independently. Inline contract comparison and identical-enum exceptions need separate retained violating/compliant controls before any full-coverage conclusion.                                                                                                                                                                                                                                                                                                                                                                   |
| Normal compilation without importing TCGC                                                                                     | **Activation boundary.** Saved capture used normal imported validation for 464 projects and explicit `$onValidate` for 26. The latter is measurement activation, not proof normal compilation activates the library.                                                                                                                                                                                                                                                                                                                                                                                                                          |

## Notes

- **Count basis:** independently recounted 490 zero-finding receipts. Empty observed/valid groups must not be presented as 100% recall.
- **TypeSpec impact and files:** 0 compiling projects have scoped observed configured or captured suppressed diagnostics; 0 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4338` is retained only as historical assessment provenance, not as an impacted-file count.
- **Percentage:** Not applicable: `M + S = 0`.
- **Difference:** valid groups `0 - 0 = 0`; only an empty-corpus bookkeeping result.
- **Raw difference:** `0 - 0 = 0`, 490 equal projects and zero directional excesses. [Recount](refresh-recount.json).
- **Population scope:** frozen 490-project ARM corpus, zero recorded failures. Data-plane and composed cross-file enum cases are not positively exercised by this population.
- **Revisions and run policy:** candidate `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`, baseline `swagger-arm-20261117-6eeeaa99`, `frozen-reference`; source scope and target-only explicit diagnostic invocation. Inspected upstream source is not a newly executed Swagger runtime.
- **Validation:** retain the four previously reported synthetic controls: case-different names without annotations, case-different names with annotations elsewhere, exact `@clientName("Status")` collision, and cross-namespace `@clientName("Color")`. Separate standalone receipts are not in this report tree. Source tests are inspected, not executed now. Do not use the four controls as exhaustive coverage of all material Swagger branches.
- **Bounded cached TypeSpec evidence:** the authorized `all9-native`, `all9-presupp`, `run-7-presupp` folders contain no selected duplicate-client-name event capture with completed exact source/core/profile/package binding. Zeroes in unrelated selections are not new validation or evidence for the four material controls. No unknown-scope local records are imported. [Admission audit](native-cache-audit.json).
- **Evidence:** [saved provenance and activation split](evidence-details.md), [coverage](runs/batch-20261215/coverage.json), [manifest](runs/batch-20261215/manifest.json), [recount](refresh-recount.json), [shared-baseline index and snapshot inventory](baseline-recovery.json). The index has no positive UniqueXmsEnumName shard; that absence does not independently establish activation. Existing execution/registration evidence remains necessary. Frozen source report `704612a158923be40267d22794444dda51c3b07d`. No new issues, production changes or policy retirement are proposed by this report refresh.
