# Point-operation query migration evidence

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/no-query-in-point-op` is assessed against Swagger linters [ParametersInPointGet](https://github.com/Azure/azure-openapi-validator/blob/55717c46eebaa1e25b403510c9f131f3aaa395e9/docs/parameters-in-point-get.md) and [ValidQueryParametersForPointOperations](https://github.com/Azure/azure-openapi-validator/blob/55717c46eebaa1e25b403510c9f131f3aaa395e9/docs/valid-query-parameters-for-point-operations.md). Original migration linter PR: [Azure/typespec-azure#5273](https://github.com/Azure/typespec-azure/pull/5273).

## 2. Coverage

Both fresh before and fixed executions assessed **490 / 490** frozen ARM projects, with **zero unassessed projects**. The production comparison below includes GET only: **218 configured + 0 captured suppressed** TypeSpec diagnostics. The additional **177** fixed PUT/PATCH/DELETE diagnostics are excluded from this GET-only scorecard. No matching staging supplement exists; the staging-only member's quantitative Swagger comparison is **unassessed**, not zero ([member note](members/ValidQueryParametersForPointOperations/migration.md)).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |            551 |             218 |

**Assessed coverage:** All **218 / 218** named GET-query contexts have an actual matching TypeSpec operation/query finding across **42 / 42** affected projects. This uses compiled HTTP metadata and retained parameter declarations, not equal totals alone. Fourteen DevTestLabs route-slot label differences are explicitly aligned without changing literal segments, query names or reported counts ([correspondence](evidence-details.md#operation-and-query-correspondence)).

**Analysis:** The **333** excess Swagger observations are repeated validation observations in Network. The earlier **161** path-only summary collapses **57 distinct named query checks** and is not a defect count. The repair removes **200 GET** warning occurrences (**418 → 218**) and **482 across all four verbs** (**877 → 395**), with no introduced diagnostic keys. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ). This assessment is scoped to the verified frozen inputs; it is not a blanket acceptance or emission-equivalence claim.

## 3. Why diagnostic counts differ

Grouping uses project, HTTP route template, GET and serialized query name; only route-slot identifiers may be aligned. All original routes, observations and warning multiplicity remain in [the accounting](analysis/query-correspondence.json).

| Difference (with evidence)                                                                               | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | analysis                                                                                                                                                                                                                                 |
| -------------------------------------------------------------------------------------------------------- | ----------------------------------: | --------------------------------------: | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Network repeated validation observations](evidence-details.md#network-repeated-validation-observations) |                            359 / 26 |                                      26 | These are the same 26 query contexts; 333 observations repeat across validation inputs. **Coverage status:** covered on the assessed inputs. **Proposed action:** retain occurrence provenance; no linter change to equalize raw totals. |

All other projects contribute **192 / 192** diagnostics. **Raw-count reconciliation:** **551 - 218 = (359 - 26) + (192 - 192) = +333**. Swagger-higher excess is 333; TypeSpec-higher excess is 0; total absolute difference is 333. The 14 route-label pairs have zero count contribution and are separately evidenced; no residual context remains unmatched after the declared alignment.

## 4. Function-level coverage

| Behavior                                                                             | Result                                        | analysis                                                                                                                                                                            |
| ------------------------------------------------------------------------------------ | --------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Invalid named query parameter on point GET                                           | Covered on assessed inputs                    | 218 matched operation/query contexts; per-query unit and actual schema declarations verified ([details](evidence-details.md#operation-and-query-correspondence)).                   |
| GET/PUT/PATCH/DELETE point-path applicability and collection/providerless exceptions | Preserved                                     | Original eight test declarations retained; no verb/path/enablement change ([test inventory](evidence-details.md#validation-and-test-claims)).                                       |
| Template aliases and exposed generic-interface endpoints                             | Repaired, with endpoint multiplicity retained | Six focused regressions and installed-package controls distinguish source instances from concrete endpoints ([repair example](evidence-details.md#template-source-repair-example)). |
| Only `api-version`, including case variants                                          | Preserved intentional difference              | The TypeSpec check is case-insensitive; both Swagger functions compare case-sensitively. A compliant template control covers this exemption.                                        |
| Staging-only broader Swagger rule                                                    | Quantitative comparison unassessed            | No matching supplement; supported-verb tests and all 395 TypeSpec observations remain available, without adding overlapping member counts.                                          |

## NOTES

- **Inputs:** Specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`; validated snapshot `a77ec5a38b8a3369308117443f723d39748575f9`, tree `4d6d611dd6cb1d48499e24acea8cf84f1f919863`, core `0c32d530fe090044ad1361ab6bc032e042c2b27a`, compiler 1.19.0. Canonical source commit: `c06bde4f3d7dbd6e3a4f913283c257b9f728cab3`. The saved Swagger producer used candidate `42a033215c7512522f4117a71b02dc60b8aff060`, core `683031f809a3394a374c21ed587979277f6dd5c7`, compiler 1.18.0; these are not relabeled as the current closure ([provenance](evidence-details.md#provenance-and-recovery)).
- **Counting evidence:** [before](runs/cycle-0-before/coverage.json), [fixed](runs/cycle-0-fixed/coverage.json), [GET accounting](analysis/query-correspondence.json), [retained declarations](analysis/swagger-declaration-proof.json), and both member notes. Source versus latest-emitted scope and the case exemption remain explicit limits.
- **Validation:** Required package, rulesets, docs/examples and both full-population gates pass. Development and separate readiness local reviews, plus independent A/B Balanced reviews, are clean on the unchanged tested head ([reviews](receipts/review-checkpoints.json)). Fresh published-checkout recovery is complete ([receipt](receipts/fresh-recovery.json)). Current repository and public external CI passed at the recorded head ([CI](receipts/ci-assessment.json)); it does not relabel the frozen counts or assess private consumers.
- **Follow-ups:** Canonical repair draft [Azure/typespec-azure#6482](https://github.com/Azure/typespec-azure/pull/6482). For [Azure/typespec-azure#6467](https://github.com/Azure/typespec-azure/issues/6467), under [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438). Private consumer diagnostics were not authorized or dispatched; no companion is guessed.
