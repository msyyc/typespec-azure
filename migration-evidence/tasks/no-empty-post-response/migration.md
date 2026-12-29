# Migration report: `PostResponseCodes` across three TypeSpec rules

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`PostResponseCodes / RPC-Async-V1-11, RPC-Async-V1-14, RPC-POST-V1-02, RPC-POST-V1-03`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/packages/rulesets/src/spectral/functions/post-response-codes.ts).
- **TypeSpec rules:** [`no-empty-post-response`](https://github.com/Azure/typespec-azure/blob/71355a5d465defdb0685720b26e732f427cf20f4/packages/typespec-azure-resource-manager/src/rules/no-empty-post-response.ts), [`arm-post-operation-response-codes`](https://github.com/Azure/typespec-azure/blob/71355a5d465defdb0685720b26e732f427cf20f4/packages/typespec-azure-resource-manager/src/rules/arm-post-response-codes.ts), and [`no-response-body`](https://github.com/Azure/typespec-azure/blob/71355a5d465defdb0685720b26e732f427cf20f4/packages/typespec-azure-resource-manager/src/rules/no-response-body.ts), in `@azure-tools/typespec-azure-resource-manager`.
- **Implementation PR:** [Azure/typespec-azure#6466](https://github.com/Azure/typespec-azure/pull/6466)

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |                                      Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | ----------------------------------------------: | -------------------------: | ---------------------------: |
|                            751 |       279 confirmed; 56 pending | 33.56% (Swagger valid-key counterpart coverage) |                         72 |                          154 |

The retained comparison covers **490 successful source programs**, all three rules,
and captured authored suppressions. The shared overlap is **252 exact check
pairs**, not full coverage of the original function or of all TypeSpec linters.
Of the old 627 unmatched keys, **113 now have captured sibling counterparts**;
**330 expose missing required warnings**, **169 have a documented void-LRO
contract difference**, and **15 legacy-marker findings are classified as Swagger
false positives by the review decision for this report**.

The 15 false positives are excluded from the valid Swagger total:
`766 observed - 15 false positives = 751 valid grouped findings`.
The [explicit decision](combined-assessment/adjudications.json) applies to these
exact source-non-LRO marker keys; it is not a new verification of deployed API
behavior or a blanket change to every Swagger async selector.

The observed TypeSpec slice is **335 warnings: 145 configured +
190 captured suppressed**. Validity is confirmed for 279 groups; 56 status
groups need the applicable contract resolved, independently of pairing.
Another **329 unrelated findings** are
excluded from the 664 unfiltered observations. Validity under each declared
contract, selected-version correspondence, and contract acceptance are separate.
See the [count policy and per-rule matrix](combined-assessment/README.md).

## Why diagnostic counts differ

Swagger groups retain project, owning document, API version, POST path and
independent check. TypeSpec groups retain the actual source operation and check,
with every captured warning and source target preserved. All 252 common groups
are one-to-one here; sharing a message or operation alone did not establish a pair.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                                                                                                                                                                                                                                                                                          |
| -------------------------------- | ------: | -------: | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |     252 |      252 | Same selected API operation and check: 139 synchronous `200` body checks, 74 status-set checks, and 39 forbidden `202`/`204` body checks. The 113 sibling counterparts are captured suppressed findings, not source-only predictions. [Matching evidence](combined-assessment/README.md#same-check-correspondence).                                                                                  |
| Swagger False positives          |      15 |        - | The reviewer classifies the legacy marker checks as false positives: a declared 202 alone must not require the async marker for these source-non-LRO cases. Original diagnostics remain captured. The 169 void-LRO contract disagreements are unchanged. [Decision and example](combined-assessment/cases.md#legacy-marker).                                                                         |
| TypeSpec False Positives         |       - |        0 | No false positive is confirmed. Validity of 56 status groups remains contract-pending: 50 current-version and 6 source-population cases. Predicate execution and a conflicting rule document do not settle correctness. [Independent validity](combined-assessment/README.md#independent-validity-and-scope).                                                                                        |
| Functional issues                |     330 |        0 | These Swagger groups expose missing warnings in the assessed TypeSpec collection: 186 library-owned body targets are filtered, 105 body/status checks miss operations outside resource traversal, and 39 payload-result LROs lack a required `200`. The columns count affected findings, not bugs owned by Swagger. [Confirmed coverage gaps](combined-assessment/cases.md#confirmed-coverage-gaps). |
| TypeSpec Improvements            |       - |       13 | Independent valid response checks execute after Swagger's missing-marker early return. A warning for a body or status set is not a counterpart to the marker check. [Early-return example](combined-assessment/cases.md#independent-response-checks).                                                                                                                                                |
| Grouped cases (all observations) |     766 |      335 | Swagger is `252 shared + 330 gaps + 169 contract differences + 15 reviewer-classified false positives`. The valid Swagger total is 751, not this all-observation count. TypeSpec is `252 shared + 13 independent checks + 50 contract differences + 20 population cases`. [Complete ledger](combined-assessment/case-ledger.json.gz).                                                                |
| Raw diagnostics                  |   1,187 |      335 | Swagger has 421 repeat/input occurrences beyond its 766 check keys. TypeSpec has one retained warning per scoped group here; pre-filter library report calls are not retained or suppressed warnings. [Signed accounting](combined-assessment/README.md#raw-and-project-accounting).                                                                                                                 |

Matching grouped totals do not imply individual diagnostics pair, and shared keys
do not establish operation-level, path-level, or API-version-level parity.

## One-sided cases

The following are observed unmatched keys, not 514 implementation bugs.
Bold parent rows are additive; indented rows explain those totals. Cause names
match the linked analysis and the comparison above.

| Disposition                                                                                                                        |                                                    Swagger-only |                                                      TypeSpec-only |
| ---------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------: | -----------------------------------------------------------------: |
| **Swagger False positives**                                                                                                        |            **[15](combined-assessment/cases.md#legacy-marker)** |                                                              **0** |
| &nbsp;&nbsp;Reviewer-selected non-LRO marker classification: 202 alone does not justify requiring the async marker for these cases |                [15](combined-assessment/cases.md#legacy-marker) |                                                                  0 |
| **TypeSpec False Positives**                                                                                                       |                                                           **0** |                                                              **0** |
| **Functional issues - Swagger**                                                                                                    |                                                           **0** |                                                              **0** |
| **Functional issues - TypeSpec**                                                                                                   | **[330](combined-assessment/cases.md#confirmed-coverage-gaps)** |                                                              **0** |
| &nbsp;&nbsp;LRO `200` body diagnostic targets belong to a library and are filtered                                                 |       [186](combined-assessment/cases.md#library-owned-targets) |                                                                  0 |
| &nbsp;&nbsp;LRO `200` body checks omit operations outside registered-resource traversal                                            |              [62](combined-assessment/cases.md#custom-lro-body) |                                                                  0 |
| &nbsp;&nbsp;Status checks omit operations outside registered-resource traversal                                                    |                [43](combined-assessment/cases.md#custom-status) |                                                                  0 |
| &nbsp;&nbsp;Payload-result LROs with only `202 + default` are accepted without a required `200`                                    |     [39](combined-assessment/cases.md#payload-result-condition) |                                                                  0 |
| **TypeSpec Improvements**                                                                                                          |                                                           **0** | **[13](combined-assessment/cases.md#independent-response-checks)** |
| &nbsp;&nbsp;Independent response checks after Swagger's missing-marker early return                                                |                                                               0 |                                                                 13 |
| **Needs investigation**                                                                                                            |                                                         **169** |                                                             **50** |
| &nbsp;&nbsp;Documented void-LRO `202 + default` policy differs from the frozen Swagger contract                                    |             [169](combined-assessment/cases.md#void-lro-policy) |                                                                  0 |
| &nbsp;&nbsp;Documented TypeSpec async-status constraints reject combinations permitted by Swagger                                  |                                                               0 |          [50](combined-assessment/cases.md#opposing-status-policy) |
| **Outside comparison scope**                                                                                                       |                                                           **0** |                                                             **20** |
| &nbsp;&nbsp;Source findings are absent or not violating in the selected API snapshot                                               |                                                               0 |               [19](combined-assessment/cases.md#source-population) |
| &nbsp;&nbsp;SDK-only C# scoped operation is absent from emitted Swagger                                                            |                                                               0 |               [1](combined-assessment/cases.md#sdk-only-operation) |
| **Total (unique observed cases)**                                                                                                  |                                                         **514** |                                                             **83** |

No execution, missing-location or unsupported pairing bucket remains in this
ledger. **Needs investigation now means a specific contract/disposition decision**:
align the void-LRO/status policies. The legacy-marker disposition is now applied:
the 15 exact keys are Swagger false positives under the review decision, not
unimplemented TypeSpec marker checks. These are not unexecuted sibling rules. Prior
[void-LRO guidance](https://github.com/Azure/typespec-azure/issues/857#issuecomment-2138277638)
helps explain the difference but does not approve retiring the complete frozen
Swagger requirement. The [response-rule redesign issue](https://github.com/Azure/typespec-azure/issues/6149)
is relevant context, not a claim that the gaps are fixed.

## Function-level coverage

| Swagger behavior                                                         | TypeSpec outcome and limit                                                                                                                                                                                                                                                                                                             |
| ------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Synchronous ARM POST `200` must have a body                              | **139/139 observed checks paired** at the assessed head. Violating/compliant source suites and injected controls passed.                                                                                                                                                                                                               |
| Async-selector POST `200` must have a schema when present                | **248 observed checks remain uncovered:** 186 actual report calls are discarded at library targets; 62 operations are outside the owning root traversal. A successful predicate call is not a retained diagnostic.                                                                                                                     |
| Forbid POST `202`/`204` schemas                                          | **39/39 observed checks paired** through `no-response-body`, including authored suppressions. Related root-rule report calls can be filtered and are not extra retained counterparts.                                                                                                                                                  |
| Synchronous/asynchronous allowed status sets                             | **74/325 observed checks paired.** Another 82 expose traversal/conditional-payload gaps; 169 reflect the documented void-LRO contract difference. Actual LRO final-result metadata distinguishes payload results from `void`.                                                                                                          |
| Legacy async marker                                                      | **15 reviewer-classified Swagger false positives**, excluded from the valid coverage denominator. Source LRO metadata is absent and the review rejects the marker inference from 202 alone for these keys. Other valid body/status warnings remain distinct; no new deployed-service verification is claimed.                          |
| Empty response collection                                                | **No baseline hit; no recall or compiler-prevention claim.** The three-rule assessment is already incomplete; this unobserved branch is not credited without its own distinguishing control.                                                                                                                                           |
| Compliant payload/bodyless responses, source activation and suppressions | **57 focused source tests passed.** Fresh injected positive/compliant fixtures produced `1 / 0` forced findings and zero default findings under an explicit disable; four real-project canonical/instrumented comparisons preserved all diagnostic fields. These controls do not establish normal activation for every corpus project. |

## Notes

- **Count basis:** Swagger has 766 observed keys, of which 15 are reviewer-classified false positives and 751 remain valid for this assessment. The 335 observed TypeSpec source groups contain 279 confirmed valid and 56 contract-pending groups; 20 observations are outside the selected emitted population, including 6 pending status groups. Validity and pairing are separate. [Definitions and matrix](combined-assessment/README.md).
- **TypeSpec impact and files:** 72 compiling projects have scoped observed configured or captured suppressed diagnostics; 154 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4,338` is retained only as historical assessment provenance, not as an impacted-file count.
- **Percentage:** `252 / 751 = 33.56%` measures valid Swagger keys with captured same-check counterparts after the 15 false-positive exclusions. The 252 matches did not change. It is not raw-count similarity, project coverage, defect recall, or acceptance of the three-rule mapping.
- **Difference:** The valid grouped TypeSpec total is bounded by `279-335`; valid Swagger minus TypeSpec is therefore `416-472`. The all-observation group difference remains exactly `766 - 335 = 431`. Neither is a count of TypeSpec bugs.
- **Raw difference:** Original observations remain `1,187 - 335 = 852 = 197 + 723 + 15 - 83`: matched-input multiplicity, other unmatched Swagger occurrences, the 15 false-positive occurrences, and unmatched TypeSpec occurrences. Across projects, opposing raw excesses remain `+891 - 39`, absolute `930`; 388 projects have equal raw counts. [All project rows](combined-assessment/project-counts.json).
- **Population scope:** 490/490 source executions succeeded, with zero suppression-reconciliation mismatches and zero selected HTTP projection errors. This is target-forced source linting, not a lint rerun on projected types or corpus-wide normal/default activation.
- **Revisions and run policy:** Retained three-rule capture at [candidate `71355a5d465d`](https://github.com/Azure/typespec-azure/commit/71355a5d465defdb0685720b26e732f427cf20f4), core `b2a2faf41ffe`, compiler 1.19.0, frozen specs `6eeeaa99a3a7`, and baseline `swagger-arm-20261117-6eeeaa99`. This update applies the 2026-12-28 reviewer decision and replays saved observations only; no compiler/linter/corpus execution or Swagger generation was repeated. The original prepared-runtime backend and post-diagnostic metadata hook are not a top-level analyzer seal.
- **Validation:** The retained candidate/core build, 57 owning-rule tests, 15 injected package payloads, 12 preflight compilations, all 490 source/metadata receipts, and before/after integrity checks passed at the captured revision. That full capture took 1,580.65 seconds and was not repeated. This update adds focused reviewer-override regressions, deterministic replay and unchanged-warning/edge checks. PR-wide CI, historical supplemental typecheck failures and workflow checkpoints are not relabeled as current passes. [Current receipts](combined-assessment/validation.json).
- **Evidence:** [Current method and counts](combined-assessment/README.md), [complete ledger](combined-assessment/case-ledger.json.gz), [review decision](combined-assessment/adjudications.json), [code-backed cases](combined-assessment/cases.md), [assets](combined-assessment/assets.json), and [portable recovery](combined-assessment/RECOVER.md). [Skill PR #6500](https://github.com/Azure/typespec-azure/pull/6500) supplies merged authoring guidance. The earlier C `55820832` singleton run remains [historical evidence](report-authoring/README.md). No production linter fix, general policy retirement or migration acceptance is claimed.
