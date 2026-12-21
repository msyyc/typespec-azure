# Standard ARM error coverage

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/use-standard-error` is assessed against Swagger linters
[`DefaultErrorResponseSchema`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/default-error-response-schema.md) and [`LroErrorContent`](https://github.com/Azure/azure-openapi-validator/blob/a970d991d2785184d2786b85e0a345dc3f37bc25/docs/lro-error-content.md).
Original implementation: [Azure/typespec-azure#5451](https://github.com/Azure/typespec-azure/pull/5451);
additional mapping: [Azure/typespec-azure#6178](https://github.com/Azure/typespec-azure/pull/6178).

## 2. Coverage

All **490 / 490** frozen ARM projects compiled successfully; none failed or were excluded.
The single fresh source-program run explicitly enabled the selected TypeSpec rule and captured
pre-suppression diagnostics across all 490 projects. Its `5,161` emitted warnings contain
`4,674` warnings for the combined assessed checks; `450` missing-marked-response warnings and
`37` explicit-only payload warnings outside the comparison profile are excluded.
There were **0 captured suppressed warnings**. Shared warnings are counted once, not once per mapping.

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |          4,940 |           4,674 |

**Assessed coverage:** All **273 / 273** malformed-default project/path/method contexts now have
predicate-backed TypeSpec findings, covering **19 / 19** Swagger-bearing projects.
For LRO error references, **990 / 999** project/path/method/response-status contexts are matched;
the remaining **9** are unmarked explicit 400/404 payloads. These are context observations,
not equivalent-defect percentages. See the separate
[default-schema](members/DefaultErrorResponseSchema/migration.md) and
[LRO-reference](members/LroErrorContent/migration.md) assessments.

**Analysis:** The repair retains **42 additional warnings across 42 projects**, with no historical
warning removed: five close the previously observed structural-default misses, while 37 enforce
the already-existing standard-model policy on inherited provider operations with structurally
valid custom errors. Source/latest-version, marked-error and model-identity boundaries remain;
no full equivalence or Swagger-linter retirement is established.
See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Grouped checks use `(Swagger rule, project, path, method, response status)`.
Both columns retain individual diagnostic occurrences within section 2's scope.
The [complete project/group ledger](runs/issue-6446-20261221/difference-groups.md) preserves every differing project
and both count directions.

| Difference (with evidence)                                                                         | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | analysis                                                                                                                                                                                                                 |
| -------------------------------------------------------------------------------------------------- | ----------------------------------: | --------------------------------------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [Repeated observations and shared authored checks](evidence-details.md#matched-check-multiplicity) |                       4,931 / 1,263 |                                   1,199 | Predicate-backed contexts are covered. Raw repetition contributes +3,668; 65 cross-member overlaps share a warning, while one context has an extra authored warning. Keep all raw observations; no code change proposed. |
| [Unmarked explicit LRO payloads](evidence-details.md#unmarked-explicit-payloads)                   |                               9 / 9 |                                       0 | Missing original check scope: eight 400 validation results and one 404 wrapper are unmarked. Keep the approved policy unchanged in this repair; any broader policy or retirement decision remains with guideline owners. |
| [Stricter standard-model identity](evidence-details.md#standard-model-identity)                    |                               0 / 0 |                                   3,359 | Saved checks pass but custom payload types still violate TypeSpec's existing identity requirement. Retain the TypeSpec authoring requirement.                                                                            |
| [SDK-only source declarations](evidence-details.md#source-population)                              |                               0 / 0 |                                      47 | Source-program population difference, including one explicit-only SDK customization. Retain source checking; do not treat these as emitted Swagger counterparts.                                                         |
| [Unavailable latest-version declarations](evidence-details.md#source-population)                   |                               0 / 0 |                                      67 | Older/removed source declarations are absent from selected latest Swagger. Retain the declared source-mode boundary.                                                                                                     |
| [Bodyless marked LRO errors](evidence-details.md#bodyless-errors-and-lro-metadata)                 |                               0 / 0 |                                       2 | TypeSpec requires a standard marked payload; the reference-only Swagger selector skips responses without `schema.$ref`. Retain the existing TypeSpec policy.                                                             |

**Raw-count reconciliation:** `4,940 - 4,674 = (4,931 - 1,199) + 9 - 3,359 - 47 - 67 - 2 = 266`.
Equivalently: `3,668 + 65 - 1 + 9 - 3,359 - 47 - 67 - 2 = 266`.
Per-project Swagger-higher excess is **3,256**, TypeSpec-higher excess **2,990**, and total absolute
difference **6,246**; the net 266 does not cancel those opposing differences.
There are no unexplained accounting residuals.

## 4. Function-level coverage

| Behavior                                                                                      | Result                                     | analysis                                                                                                                                                               |
| --------------------------------------------------------------------------------------------- | ------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Authored interface customizes an inherited provider operation with a nonstandard marked error | Repaired                                   | [Current source and 42-warning delta](evidence-details.md#inherited-provider-repair); all five previously missed malformed defaults now report at authored interfaces. |
| Marked malformed default schema                                                               | Covered in observed contexts               | All 273 frozen contexts match current payload predicates; HEAD and unmarked-response exceptions are not waived.                                                        |
| Marked LRO default/explicit payload must use standard error                                   | Covered within the recorded source profile | 990 matched response contexts; source LRO metadata and emitted-reference selection remain different profiles.                                                          |
| Unmarked explicit LRO error payload                                                           | Missing original check scope               | Nine observed 400/404 checks remain outside this rule's marked-error predicate; default warnings on the same operation are not credited for them.                      |
| Standard error, aliases and nullable standard payloads                                        | Compliant                                  | Canonical tests, injected controls and final documentation examples pass.                                                                                              |
| Structurally valid custom error or marked bodyless error                                      | Stricter TypeSpec requirement              | Existing standard-model/body policy is retained, not newly introduced by this repair.                                                                                  |
| HEAD, unmarked malformed defaults and historical source versions                              | Explicit limits                            | [Discriminating controls and population receipts](evidence-details.md#validation-and-claim-map); no full Swagger parity claim.                                         |

## NOTES

- **Inputs:** [Candidate/source/artifact identities](runs/issue-6446-20261221/candidate.json), [run and baseline](runs/issue-6446-20261221/manifest.json): specs `6eeeaa99`, core `0c32d530`, immutable source tree `777b0fec`. This is a fresh TypeSpec run against saved Swagger, not Swagger regeneration.
- **Counting evidence:** [Assessment](runs/issue-6446-20261221/assessment.json), [full project CSV](runs/issue-6446-20261221/project-accounting.csv), [investigation](runs/issue-6446-20261221/investigation-summary.json), and [portable assets](runs/issue-6446-20261221/assets.json). Suppression capture covers all 490 projects; default activation does not.
- **Validation:** [Checks, reviews and CI scope](runs/issue-6446-20261221/validation.json). Resource-manager remains disabled by default; library `all` remains enabled. Existing/default users can still be affected when they explicitly enable the rule.
- **Follow-up:** For [Azure/typespec-azure#6446](https://github.com/Azure/typespec-azure/issues/6446). Verified follow-up draft: [Azure/typespec-azure#6478](https://github.com/Azure/typespec-azure/pull/6478). Public External Integration passed at the reviewed head (612 validations and validate:clean); this is separate from frozen forced-rule coverage. No public companion was justified; private diagnostics remain unassessed without execution authorization.
