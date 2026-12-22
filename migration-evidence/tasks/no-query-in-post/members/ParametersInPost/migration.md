# ParametersInPost member evidence

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/no-query-in-post` is assessed against Swagger linter [ParametersInPost](https://github.com/Azure/azure-openapi-validator/blob/55717c46eebaa1e25b403510c9f131f3aaa395e9/docs/parameters-in-post.md). Original migration linter PR: [Azure/typespec-azure#5281](https://github.com/Azure/typespec-azure/pull/5281).

## 2. Coverage

Both fresh before and fixed executions assessed **490 / 490** frozen ARM projects with **zero unassessed projects**. The comparison includes every target finding: **0 configured + 474 captured suppressed** TypeSpec diagnostics. No target check or project is excluded.

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |            726 |             474 |

**Assessed coverage:** All **474 / 474** named POST/query contexts have an actual matching TypeSpec operation/query finding across **34 / 34** affected projects. Two AppService path-placeholder labels are explicitly bound by frozen source declarations and actual path/query metadata, without changing literal URI segments, query names, targets or counts ([correspondence](../../evidence-details.md#operation-and-query-correspondence)).

**Analysis:** The **252** excess Swagger observations are repeated validations of the same retained declarations in Network. The repair removes exactly **2** unexposed template-source findings (**476 → 474**), retaining every eligible concrete endpoint and independently actionable parameter. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ). Source versus latest-emitted scope remains a limit; these observations are not a blanket emission-equivalence or migration-acceptance verdict.

## 3. Why diagnostic counts differ

Grouping retains project, selected comparison version, actual retained document, POST route and serialized query declaration. Compiled operation/query metadata establishes correspondence; only the two source-proven route-label pairs are aligned. Raw occurrences remain unchanged.

| Difference (with evidence)                                                                                     | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | analysis                                                                                                                                                                                                                                    |
| -------------------------------------------------------------------------------------------------------------- | ----------------------------------: | --------------------------------------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Network repeated validation observations](../../evidence-details.md#network-repeated-validation-observations) |                            286 / 34 |                                      34 | The same 34 declared POST/query checks are observed through multiple validation inputs, producing 252 repeated observations. Coverage is supported on these inputs; retain provenance rather than changing the rule to equalize raw totals. |

All other projects contribute **440 / 440** diagnostics. **Raw-count reconciliation:** **726 - 474 = (286 - 34) + (440 - 440) = +252**. Swagger-higher excess is 252, TypeSpec-higher excess is 0, and total absolute difference is 252. The two route-label mappings have zero count contribution; no context remains unmatched after their verified binding ([full accounting](../../analysis/query-correspondence.json)).

## 4. Function-level coverage

| Behavior                                                                                      | Result                     | analysis                                                                                                                                                                                                                                                 |
| --------------------------------------------------------------------------------------------- | -------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Invalid query parameters on ARM POST actions and other ARM POST operations                    | Covered on assessed inputs | All 474 observed operation/query contexts are linked to actual retained query declarations and compiled TypeSpec metadata ([support](../../evidence-details.md#operation-and-query-correspondence)).                                                     |
| Project-defined operation templates                                                           | Repaired                   | Two HybridConnectivity source-template findings are removed; their concrete aliases remain diagnosed, with exact source-chain and warning-multiset reconciliation ([repair](../../evidence-details.md#template-source-repair)).                          |
| Per-parameter and per-endpoint multiplicity, including inherited generic-interface operations | Preserved                  | Six discriminating regressions and actual injected-package controls retain two shared-property endpoints and inherited endpoints; two invalid parameters produce two findings, not four ([tests](../../evidence-details.md#validation-and-test-claims)). |
| Exact case-sensitive `api-version` exemption                                                  | Preserved                  | Exact `api-version` is compliant; `API-Version` still warns in canonical and injected controls.                                                                                                                                                          |
| ARM provider audience and POST-only applicability                                             | Preserved                  | Existing namespace predicate, messages, authored parameter targets, severity and enablement are unchanged; non-ARM and non-POST controls remain compliant.                                                                                               |

## NOTES

- **Inputs:** Frozen specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`; validated snapshot `5095842868a8ba0083cb4fdd16ad7c9bbe5f395f`, tree `d0dbd3f85c767ed0297db5c723b1fa16f948e6f6`, core `0c32d530fe090044ad1361ab6bc032e042c2b27a`, compiler 1.19.0. Canonical source commit: `620c969016b6b053e399266f6ccdb6d8b31e674d`. The saved Swagger producer context is preserved separately and is not relabeled as the current closure ([provenance](../../evidence-details.md#provenance-and-recovery)).
- **Counting evidence:** [before](../../runs/cycle-0-before/coverage.json), [fixed](../../runs/cycle-0-fixed/coverage.json), [accounting](../../analysis/query-correspondence.json), [actual declarations](../../analysis/swagger-declaration-proof.json), and [member evidence](../../migration.md). Suppression capture is exhaustive across all 490 programs, with zero unmatched configured findings.
- **Validation:** Required package, rulesets, docs/examples, artifact controls and both full-population gates pass. The retained independent reviewer accepted the complete development scope; the canonical local commit matches the tested tree. Publication, A/B GitHub reviews, current external CI and recovery remain pending ([validation](../../receipts/native-validation-summary.json), [local acceptance](../../receipts/final-local-development-review.json), [source binding](../../receipts/native-source-commit.json)).
- **Follow-ups:** For [Azure/typespec-azure#6468](https://github.com/Azure/typespec-azure/issues/6468), related with [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438). Private consumer diagnostics were not authorized or dispatched; no companion is guessed.
