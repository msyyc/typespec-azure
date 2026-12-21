# DefaultErrorResponseSchema coverage

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/use-standard-error` is assessed against Swagger linter
[`DefaultErrorResponseSchema`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/default-error-response-schema.md).
Original implementation: [Azure/typespec-azure#5451](https://github.com/Azure/typespec-azure/pull/5451);
mapping: [Azure/typespec-azure#6178](https://github.com/Azure/typespec-azure/pull/6178).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed with no failures or exclusions.
The shared rule emitted `5,161` warnings; this member includes `4,671` marked-default payload
warnings and excludes `450` missing-marked-response and `40` explicit-only payload warnings.
Captured suppression was **0 across all 490 projects**.

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |            762 |           4,671 |

**Assessed coverage:** The 762 Swagger observations occupy **273** project/path/method contexts;
all **273 / 273** now have structural-default TypeSpec counterparts across **19 / 19** projects.
The five historical inherited-operation misses are observed as repaired, not added arithmetically.

**Analysis:** Model identity remains stricter than property presence, and source programs include
SDK-only and non-latest declarations. HEAD and unmarked defaults remain policy limits.
See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Contexts group exact `(project, path, method)` values. Counts retain individual diagnostics and
the complete suppression policy in section 2.

| Difference (with evidence)                                                                  | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | analysis                                                                                                                                      |
| ------------------------------------------------------------------------------------------- | ----------------------------------: | --------------------------------------: | --------------------------------------------------------------------------------------------------------------------------------------------- |
| [Network input-associated repetition](../../evidence-details.md#matched-check-multiplicity) |                            528 / 39 |                                      39 | All 39 contexts are covered; +489 observations are count multiplicity. Keep raw receipts and attribution limits.                              |
| [Standard-model identity](../../evidence-details.md#standard-model-identity)                |                               0 / 0 |                                   4,285 | Saved default schemas have `error.code`/`error.message`, but custom types violate the existing TypeSpec requirement. Retain that requirement. |
| [SDK overrides](../../evidence-details.md#source-population)                                |                               0 / 0 |                                      46 | Source-only declarations are not emitted HTTP counterparts; retain source-mode checking.                                                      |
| [Version availability](../../evidence-details.md#source-population)                         |                               0 / 0 |                                      67 | Declarations absent from the latest selected API version remain checked in source mode.                                                       |

Another 234 matching contexts contribute equally to both totals.
**Raw-count reconciliation:** `762 - 4,671 = (528 - 39) + (234 - 234) - 4,285 - 46 - 67 = -3,909`.
Per-project Swagger-higher excess is **0**, TypeSpec-higher excess **3,909**; 375 projects have equal counts.
The [complete ledger](../../runs/issue-6446-20261221/project-accounting.csv) retains every project.

## 4. Function-level coverage

| Behavior                                                          | Result                           | analysis                                                                                                              |
| ----------------------------------------------------------------- | -------------------------------- | --------------------------------------------------------------------------------------------------------------------- |
| Existing marked default lacks schema or nested error/code/message | Covered in all observed contexts | 273 predicate-backed matches; [saved schemas and source evidence](../../evidence-details.md#standard-model-identity). |
| Inherited provider operation with malformed default               | Repaired                         | Five actual misses now warn at authored interfaces; 37 additional identity warnings are kept separate.                |
| Standard error, aliases and nullable standard payloads            | Compliant                        | Owning tests and injected standard controls pass.                                                                     |
| Custom shape contains all required properties                     | Stricter TypeSpec policy         | 4,285 latest-version findings are retained, not excluded as unmatched noise.                                          |
| HEAD or unmarked malformed default                                | Missing original scope           | Discriminating controls retain the approved exceptions; no retirement approval is inferred.                           |

## NOTES

- **Inputs:** [Shared candidate](../../runs/issue-6446-20261221/candidate.json), [baseline/run](../../runs/issue-6446-20261221/manifest.json); source/latest-version populations are not identical.
- **Counting evidence:** [Shared investigation](../../runs/issue-6446-20261221/investigation-summary.json) and full retained observations in [assets](../../runs/issue-6446-20261221/assets.json); source annotation reuse is hash-verified against current diagnostics.
- **Validation:** [Current package, artifact, example and review status](../../runs/issue-6446-20261221/validation.json). These member counts must not be added to the shared rule's LRO counts.
