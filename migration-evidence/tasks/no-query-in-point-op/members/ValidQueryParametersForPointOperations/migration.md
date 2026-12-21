# ValidQueryParametersForPointOperations evidence

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/no-query-in-point-op` is assessed against Swagger linter [ValidQueryParametersForPointOperations](https://github.com/Azure/azure-openapi-validator/blob/55717c46eebaa1e25b403510c9f131f3aaa395e9/docs/valid-query-parameters-for-point-operations.md). Original migration linter PR: [Azure/typespec-azure#5273](https://github.com/Azure/typespec-azure/pull/5273).

## 2. Coverage

The TypeSpec execution successfully assessed 490 / 490 frozen projects, with zero unassessed compilations. The selected production Swagger baseline does not evaluate this staging-only member, and no matching sealed supplement is available. Its quantitative Swagger comparison and overlap are **unassessed**, not zero. The same shared TypeSpec run observed 395 configured + 0 captured suppressed findings: GET218, DELETE138, PUT30, PATCH9. These overlap the production member and must not be summed with it.

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |     Unassessed |             395 |

**Assessed coverage:** Supported-verb semantic tests and the complete TypeSpec source findings are verified. Member-specific quantitative Swagger coverage remains unassessed.

**Analysis:** No equivalence is inferred from absent production observations. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

| Difference (with evidence)                                                        | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis                                                                                                                                                                                                                                            |
| --------------------------------------------------------------------------------- | ------------------: | --------------------------------------: | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Missing staging observations](../../evidence-details.md#member-matrix-and-scope) |          Unassessed |                            395 observed | The production registration intentionally excludes this member. **Coverage status:** quantitative comparison unassessed. **Proposed action:** retain the boundary; only a separately authorized producer may publish a matching staging supplement. |

**Raw-count reconciliation:** Unassessed - 395 is unassessed; no numerical zero or raw difference is manufactured.

## 4. Function-level coverage

| Behavior                                            | Result                           | analysis                                                                                                                              |
| --------------------------------------------------- | -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| Point GET/PUT/PATCH/DELETE beyond `api-version`     | TypeSpec semantics verified      | Existing verb/path controls and installed-package four-verb control pass; original broader Swagger predicate is separately inspected. |
| One finding per invalid query per concrete endpoint | Repaired                         | Template source instances excluded; exposed inherited endpoints and distinct endpoints sharing a property remain checked.             |
| `api-version` name comparison                       | Intentional difference preserved | TypeSpec is case-insensitive; Swagger is case-sensitive.                                                                              |
| Full member-specific Swagger counts                 | Unassessed                       | No supplement, no staging execution, no implied equivalence.                                                                          |

## NOTES

- **Inputs:** Same pinned specs/snapshot/current closure as [the main report](../../migration.md); no Swagger regenerated.
- **Counting evidence:** [full fixed observations](../../runs/cycle-0-fixed/coverage.json), [shared analysis](../../evidence-details.md), and [production member](../ParametersInPointGet/migration.md). Shared findings are counted once, not once per member.
- **Validation:** Required package, rulesets, docs/examples and both full-population gates pass. Development and separate readiness local reviews, plus independent A/B Balanced reviews, are clean on the unchanged tested head ([reviews](../../receipts/review-checkpoints.json)). Fresh published-checkout recovery is complete ([receipt](../../receipts/fresh-recovery.json)). Current repository and public external CI passed at the recorded head ([CI](../../receipts/ci-assessment.json)); it does not relabel the frozen counts or assess private consumers.

- **Follow-ups:** Canonical repair draft [Azure/typespec-azure#6482](https://github.com/Azure/typespec-azure/pull/6482); private validation was not authorized or dispatched.
