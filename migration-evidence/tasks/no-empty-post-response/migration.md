# Migration report: `no-empty-post-response`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/afaa195c7e9fb9a5ec5175e6ee1ce214d4f72456/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`PostResponseCodes / RPC-Async-V1-11, RPC-Async-V1-14, RPC-POST-V1-02, RPC-POST-V1-03`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/packages/rulesets/src/spectral/functions/post-response-codes.ts).
- **TypeSpec rule:** [`@azure-tools/typespec-azure-resource-manager/no-empty-post-response`](https://github.com/Azure/typespec-azure/blob/55820832e75f11c63c12a12469c6d4a15b561b47/packages/typespec-azure-resource-manager/src/rules/no-empty-post-response.ts).
- **Implementation PR:** [Azure/typespec-azure#6466](https://github.com/Azure/typespec-azure/pull/6466)

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |                          Percentage | TypeSpec impacted projects | TypeSpec spec files |
| -----------------------------: | ------------------------------: | ----------------------------------: | -------------------------: | ------------------: |
|                            766 |                             145 | 18.15% (selected-rule key coverage) |                         42 |               4,338 |

## Why diagnostic counts differ

The [saved-evidence reassessment](report-authoring/README.md) checks validity before
matching. Swagger groups preserve project, exact owning document, API version,
operation JSON path and full check message: **766 independent checks at 726
operation sites**, not 726 interchangeable violations. TypeSpec groups preserve
project, source target, rule and message. All 145 are valid under the retained
source-program body policy; five do not exist in the selected Swagger version.
Equivalent cases counts the same 139 proven operation/body-check pairs in both
columns. Other rows retain their declared per-engine grouping units.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                                                                                                                                                                                                                  |
| -------------------------------- | ------: | -------: | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |     139 |      139 | Every saved synchronous missing-`200`-body check has one captured counterpart at the same project, selected API, POST path and original operation/interface AST identity. The selected branch is 139/139; that is not full `PostResponseCodes` coverage.                                                                     |
| Swagger False positives          |       0 |        - | No false-positive-only key was established under the frozen published Swagger contract. Every saved observation was checked against its exact retained operation; no response-object `$ref` obscures the body test. Different sibling status policies are not treated as an approved retirement of the original requirement. |
| TypeSpec False Positives         |       - |        0 | All 145 captured source targets satisfy the body predicate, ARM scope and LRO exclusion. Earlier-version findings are valid source findings with a population mismatch, not false positives.                                                                                                                                 |
| Functional issues                |       0 |        0 | No confirmed defect remains in the assessed synchronous body slice. The 627 other Swagger checks require broader-rule attribution and policy assessment; they are not automatically 627 bugs in this selected TypeSpec rule. The later PR guard changes have no new full-run claim here.                                     |
| TypeSpec Improvements            |       - |        1 | DomainRegistration has a valid independent body warning. Swagger emits a missing-async-marker diagnostic and returns before its body check; the marker warning is not the body's counterpart. This is additional check execution, not an approved claim that the upstream priority is a bug.                                 |
| Grouped cases (all observations) |     766 |      145 | Swagger is `139 paired + 627 unpaired`; TypeSpec is `139 paired + 1 additional body check + 5 version-population cases`. All original independent checks and source warnings remain.                                                                                                                                         |
| Raw diagnostics                  |   1,187 |      145 | The Swagger total includes 421 repeat/input occurrences beyond its 766 check keys. TypeSpec has 145 configured + 0 captured suppressed occurrences, with exhaustive target-rule suppression reconciliation across all 490 source programs.                                                                                   |

Matching grouped totals do not imply individual diagnostics pair, and shared keys
do not establish operation-level, path-level, or API-version-level parity.
The percentage is confirmed matching of this **selected rule** against all
original-rule check keys, not a result for the whole TypeSpec linter collection.

## One-sided cases

These are unpaired observed keys. The parent identifies cause/responsibility;
the numeric columns identify which linter emitted a finding. Bold parent totals
sum to the final row; indented mechanisms are breakdowns, not additional cases.

| Disposition                                                                                                                                                                                                         |                                                       Swagger-only |                                                                      TypeSpec-only |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -----------------------------------------------------------------: | ---------------------------------------------------------------------------------: |
| **Swagger False positives**                                                                                                                                                                                         |                                                              **0** |                                                                              **0** |
| **TypeSpec False Positives**                                                                                                                                                                                        |                                                              **0** |                                                                              **0** |
| **Functional issues - Swagger**                                                                                                                                                                                     |                                                              **0** |                                                                              **0** |
| **Functional issues - TypeSpec**                                                                                                                                                                                    |                                                              **0** |                                                                              **0** |
| **TypeSpec Improvements**                                                                                                                                                                                           |                                                              **0** | **[1](evidence-details.md#domainregistration-independent-checks-at-equal-counts)** |
| &nbsp;&nbsp;DomainRegistration: independent missing-`200`-body finding after Swagger's missing-marker early return; one source warning, not a second marker match                                                   |                                                                  0 |                                                                                  1 |
| **Needs investigation**                                                                                                                                                                                             | **[627](report-authoring/README.md#broader-checks-and-ownership)** |                                                                              **0** |
| &nbsp;&nbsp;Async-selector `200` schemas: related ARM POST validation exists, but selected-rule exclusion and different LRO selectors do not prove sibling coverage                                                 |                                                                248 |                                                                                  0 |
| &nbsp;&nbsp;Async allowed status sets: resource-scoped sibling validation has different allowed sets; original-contract and replacement-policy alignment needs review                                               |                                                                291 |                                                                                  0 |
| &nbsp;&nbsp;Sync allowed status sets: related sibling traversal is resource-scoped; no captured sibling corpus findings are credited                                                                                |                                                                 34 |                                                                                  0 |
| &nbsp;&nbsp;Legacy async marker: a representation/metadata requirement, not a body warning; no direct marker-parity claim                                                                                           |                                                                 15 |                                                                                  0 |
| &nbsp;&nbsp;Forbidden `202` schemas: `no-response-body` has related responsibility, but its captured target-level coverage was not measured here                                                                    |                                                                 38 |                                                                                  0 |
| &nbsp;&nbsp;Forbidden `204` schema: the same unexecuted sibling-coverage limit, with one distinct original check                                                                                                    |                                                                  1 |                                                                                  0 |
| **Outside comparison scope**                                                                                                                                                                                        |                                                              **0** |                       **[5](evidence-details.md#earlier-version-source-warnings)** |
| &nbsp;&nbsp;Earlier-version source entities absent from the selected snapshot: Advisor 3, ContainerApps 1, Service Fabric 1; retained as valid source-program findings, not counted as current-version counterparts |                                                                  0 |                                                                                  5 |
| **Total (unique observed cases)**                                                                                                                                                                                   |                                                            **627** |                                                                              **6** |

The **627** is a precise broader-coverage attribution limit, not 627 running jobs,
unreadable diagnostics or unknown source locations. Every check is located and
predicate-confirmed. What is missing is an explicitly assessed multi-rule
TypeSpec mapping and captured sibling findings, with policy differences resolved.
Do not silently expand this singleton mapping or port legacy JSON checks to force
equal totals. Existing [#6414](https://github.com/Azure/typespec-azure/issues/6414)
is closed historical audit context; [#6443](https://github.com/Azure/typespec-azure/issues/6443)
tracks the narrow custom-POST repair, not proof of all broader branches.

**Raw reconciliation:** `1,187 - 145 = (139 - 139) + 401 + 647 - 5 - 1 = 1,042`.
Equivalently, the per-engine group-key difference is `766 - 145 = 621`, plus
421 Swagger repeat/input occurrences. The 401 async body observations occupy
248 keys; the 647 status/marker/other-body observations occupy 379 keys.
Opposing project differences remain **+1,044 - 2**, absolute **1,046** in
the [all-project ledger](report-authoring/project-counts.json). Equal counts at
DomainRegistration still represent different checks, not a valid match.

## Function-level coverage

| Swagger behavior                                                                         | TypeSpec outcome and limit                                                                                                                                                                                                                                         |
| ---------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Synchronous ARM `POST 200` must have a body                                              | **139 exact real-service counterparts at the assessed revision.** Headers-only and explicit-void bodies, custom/provider routes, payload compliance and independent source targets are supported by the retained rule tests and actual-package controls.           |
| Permit a payload-bearing `200`, bodyless `204`, other verbs and non-ARM services         | **Retained compliant controls passed.** The selected rule checks the body predicate after ARM applicability and recognized-LRO exclusions; it does not independently enforce allowed response-code sets.                                                           |
| Recognized LRO exclusion versus Swagger's legacy async selector                          | **Different scope.** `getLroMetadata` is not assumed equivalent to `202`, the literal marker, or options. The 248 async-selector body keys do not become synchronous matches merely because their message mentions `200`.                                          |
| Async/sync allowed status combinations, legacy marker, and forbidden `202`/`204` schemas | **Not supplied by this selected rule; broader collection coverage unassessed.** Actual sibling source and traversal are inspected, but no unexecuted sibling warning or blanket custom/provider coverage is credited. Six exact cause groups remain visible above. |
| Empty response collection                                                                | **No baseline hit; no recall claim.** It is an original Swagger branch, not an executed positive corpus case or a proven compiler-prevented shape.                                                                                                                 |
| Independent body check after a missing marker                                            | **One valid additional source finding.** DomainRegistration's selected operation has bodyless `200` and no recognized LRO metadata. Swagger's marker early return prevents its body branch from executing.                                                         |
| Earlier-version declarations                                                             | **Five valid source findings, not selected-version matches.** Actual original-entity/containing-interface AST linkage excludes them; shared route names do not merge Service Fabric's two independently versioned operations.                                      |
| Later PR-head namespace/interface guards                                                 | **Not revalidated by these saved counts.** The PR head differs from the measured source and core closure. The refresh does not certify current-head corpus behavior or rerun the paused implementation workflow.                                                   |

## Notes

- **Count basis:** **766** Swagger check keys are valid under the frozen published original-rule contract. **145** TypeSpec source keys are valid under the original unprojected source policy, including five earlier-version entities; 140 remain represented in the selected snapshot. Independent per-linter validity, common-scope matching and raw counts are separate measurements. No policy or source warning was discarded to improve coverage.
- **TypeSpec impact and files:** **42 of 490** successful compiled project identities have configured target-rule findings. **4,338** unique `.tsp` files are measured from the complete frozen project-source snapshot manifest, excluding installed libraries and generator-excluded output directories; this is not the full shared-import/compiler closure. [Inventory](report-authoring/input-files.json.gz).
- **Percentage:** **18.15% selected-rule key coverage**, `139 / 766`, rounded to two decimals. The narrower synchronous body branch is 139/139. Neither percentage measures the complete TypeSpec collection, project overlap, current-head acceptance or a ratio of raw diagnostic totals.
- **Difference:** The per-engine valid group-key difference is `766 - 145 = 621`. Different key domains and source/version populations mean this is bookkeeping, not 621 independent implementation defects.
- **Raw difference:** All original occurrences remain `1,187 - (145 + 0) = 1,042`, with the complete signed reconciliation above. Forty additional independent checks share operation sites and are not deleted; 421 repeat/input occurrences remain separate.
- **Population scope:** All 490 saved source executions succeeded with no failed/unassessed execution project and no target suppression mismatch. Broader sibling coverage and per-project default activation were not measured by this target-only run. The 627 unpaired original checks retain explicit broader-attribution limits, not false zeroes.
- **Revisions and run policy:** Counts remain bound to assessed [C `55820832e75f`](https://github.com/Azure/typespec-azure/commit/55820832e75f11c63c12a12469c6d4a15b561b47), core `0c32d530fe09`, compiler 1.19.0, specs [`6eeeaa99a3a7`](https://github.com/Azure/azure-rest-api-specs/commit/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc) and baseline `swagger-arm-20261117-6eeeaa99`. The inspected later PR head `71355a5d465d` uses core `b2a2faf41ffe` and changes namespace/interface guards. It is not relabeled as the measured candidate. This is saved-evidence reanalysis, not new compiler/linter/corpus execution, Swagger regeneration, consumer CI or a source fix.
- **Validation:** [Current replay and publication checks](report-authoring/README.md#validation-and-recovery) are distinct from historical 54 coupled tests, 1,483 package tests, 24 canonical cases, eight example controls, eight target controls and 41 portable passes. The 30 unchanged supplemental typecheck errors remain a failed historical gate. Original source recovery and asset checks completed after the old draft; current-head validation/review and distinct workflow checkpoints are not waived.
- **Evidence:** [Current method and counts](report-authoring/README.md), [summary](report-authoring/summary.json), [complete key/edge ledger](report-authoring/case-ledger.json.gz), [one-sided membership](report-authoring/one-sided.json), [published bytes](report-authoring/published-receipt.json), [retained detailed examples](evidence-details.md), and [portable recovery](RECOVER.md). The merged authoring skill is pinned at [`afaa195c7e9f`](https://github.com/Azure/typespec-azure/commit/afaa195c7e9fb9a5ec5175e6ee1ce214d4f72456). No blanket equivalence, policy retirement or migration acceptance is claimed.
- **Follow-ups:** Original migration [#5638](https://github.com/Azure/typespec-azure/pull/5638), narrow repair [#6443](https://github.com/Azure/typespec-azure/issues/6443), and closed historical audit [#6414](https://github.com/Azure/typespec-azure/issues/6414) have different roles. No enablement PR is inferred from implementation or suppression controls.
