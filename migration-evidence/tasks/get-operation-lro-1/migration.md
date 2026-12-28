# Migration report: `GetOperationMustNotBeLongRunning`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/9e03f00be50eb31a81c14cd9a86315883698bde5/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [GetOperationMustNotBeLongRunning](https://github.com/Azure/azure-openapi-validator/blob/55717c46eebaa1e25b403510c9f131f3aaa395e9/packages/rulesets/src/spectral/az-arm.ts#L439-L453).
- **TypeSpec rules:** [no-get-lro](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-client-generator-core/src/rules/no-get-lro.ts).
- **Implementation PR:** [Azure/typespec-azure#5889](https://github.com/Azure/typespec-azure/pull/5889)

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |   Percentage | TypeSpec impacted projects | TypeSpec spec files |
| -----------------------------: | ------------------------------: | -----------: | -------------------------: | ------------------: |
|                              4 |                             0-4 | Not assessed |                          2 |               4,338 |

This is the frozen report's **490-project TCGC Legacy-marker capture**, not the older 487-project ARM declared-LRO capture also stored in this evidence tree. The four Swagger true flags and corresponding authored GET declarations are independently recoverable. The current capture retains only its manifest, not per-target TypeSpec events; do not borrow a different source/specs/owner's exact pairing.

## Why diagnostic counts differ

Groups retain project/selected-version/GET-path/original flag-or-options check. The source rule checks accepted SDK markers, not arbitrary raw OpenAPI extensions.

| Comparison                       |      Swagger |     TypeSpec | Explanation                                                                                                                                                                                            |
| -------------------------------- | -----------: | -----------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Equivalent cases                 | Not assessed | Not assessed | Four original GET true-flag checks and four TypeSpec warnings are recorded, but exact current-source warning targets are not retained. Older ARM-owner pairs use different specs, source and compiler. |
| Swagger False positives          |            0 |            - | All four actual selected GET operations have a true saved flag and authored Legacy-marked source witness.                                                                                              |
| TypeSpec False Positives         |            - | Not assessed | The current SDK-marker predicate is source-backed; complete captured target validity cannot be reconstructed from aggregate counts alone.                                                              |
| Functional issues                | Not assessed | Not assessed | Current per-case required coverage needs the missing target ledger. Raw-extension source gaps remain explicit but have no captured case count.                                                         |
| TypeSpec Improvements            |            - | Not assessed | Current unmatched/valid TypeSpec target groups are not recoverable from the aggregate alone.                                                                                                           |
| Grouped cases (all observations) |            4 | Not assessed | Four complete original check keys; TypeSpec operation-group identities unavailable in the current manifest.                                                                                            |
| Raw diagnostics                  |            4 |            4 | Current manifest: four configured + zero suppressed, 490 equal-count projects and two shared projects. Equality is not exact correspondence.                                                           |

Matching grouped totals do not imply individual diagnostics pair, and shared keys do not establish operation-level, path-level, or API-version-level parity.

## One-sided cases

The recorded current **project** sets have two shared and zero one-sided projects. Exact current **case** one-sided/shared sets are not assessed because the TypeSpec events are missing.

| Disposition                                                                                                              |     Swagger-only |    TypeSpec-only |
| ------------------------------------------------------------------------------------------------------------------------ | ---------------: | ---------------: |
| **Swagger False positives**                                                                                              |                0 |                0 |
| **TypeSpec False Positives**                                                                                             |                0 |     Not assessed |
| **Functional issues - Swagger**                                                                                          |                0 |                0 |
| **Functional issues - TypeSpec**                                                                                         |                0 |                0 |
| **TypeSpec Improvements**                                                                                                |                0 |                0 |
| **Needs investigation**                                                                                                  |     Not assessed |     Not assessed |
| &nbsp;&nbsp;Current 490-project per-operation warning events are not retained; older pairs use a different owner/closure |     Not assessed |     Not assessed |
| **Outside comparison scope**                                                                                             |                0 |     Not assessed |
| **Total (unique observed cases)**                                                                                        | **Not assessed** | **Not assessed** |

**Representative original witness:** CostManagement `GenerateDetailedCostReportOperationResults.get` is the GET at `/{scope}/providers/Microsoft.CostManagement/operationResults/{operationId}` in `2026-06-01`. The saved flag is true; the authored source is `GenerateDetailedCostReportOperationResult.tsp:34`. The other CostManagement result GET is at `routes.tsp:1187`. AppService has two Legacy-marked CsmDeploymentStatus GETs at lines 70 and 133, in selected `2026-09-01` Swagger. All four original checks are retained; the current TypeSpec target identities are not inferred.

The actual CostManagement source includes:

```typespec
@Azure.ClientGenerator.Core.Legacy.markAsLro
get is Extension.Read<
  Extension.ScopeParameter,
  GenerateDetailedCostReportOperationResult,
  Response =
    | ArmResponse<GenerateDetailedCostReportOperationResult>
    | ArmAcceptedResponse,
  Error = ErrorResponse
>;
```

The selected operation has `"x-ms-long-running-operation": true`. These source/wire witnesses establish the original violation, not the current SDK accepted-state map. The other CostManagement GET also suppresses `mark-as-lro-ineffective`; a directive alone proves neither accepted state nor retained warning.

**Historical evidence, separate scope:** the [487-project audit](proof/full487-audit.json) and [exact four pairs](proof/gap-correspondence.json) use ARM `no-get-lro`, source `03238b8a39e7cc85f8e493667c848d544ba46678`, specs `2cd3c5dd6d00a5f53214fe594afd2aef3f44d3f9`, core `cefb035e7721a6fdcb6de605b5f469b93055a880` and compiler 1.17.0. Those four valid pairs and 19 explained rejected historical locations remain useful **only there**: 11 SDK helpers outside the HTTP graph and eight polling GET locations, including four removed-version pollers. Their raw-extension precedence and activation controls do not certify the 490-project TCGC rule.

_Comparison limits (non-additive):_ any accepted SDK scope versus selected AutoRest wire flags; raw-only OpenAPI flags/options; source/latest-version projection; helper/service boundaries. Source-marker correctness and old exact pairs do not establish a current per-target join.

## Function-level coverage

| Swagger behavior                                                        | TypeSpec outcome and limit                                                                                                                                                                                                                                                                                                                                    |
| ----------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| GET with true LRO flag or truthy options                                | **Legacy-marker subset implemented; observed pairing pending** — actual [source](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-client-generator-core/src/rules/no-get-lro.ts#L21-L38) reads accepted `markAsLroKey` scope state and HTTP GET; four original source/Swagger witnesses are recovered. |
| Raw-only OpenAPI flag/options without Legacy SDK state                  | **Missing original check branch** — source never reads these extensions. No corpus hit or policy retirement is invented. A future owning-rule change needs violating raw-only flag/options and compliant unmarked GET controls, plus the existing SDK-scope controls.                                                                                         |
| Polling GET metadata without an accepted Legacy mark                    | **Not a warning under this source policy** — actual tests preserve TypeSpec-only polling GETs and rejected/ineffective markers; that is not broad emitted-marker equivalence.                                                                                                                                                                                 |
| Accepted scopes, concrete template endpoints, helpers and HTTP services | **Source/tests verified** — [actual 17-case suite](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-client-generator-core/test/rules/no-get-lro.test.ts) covers scopes, non-GET verbs, unmarked GET, rejected targets, concrete aliases, global fallback and helper exclusions. None is rerun here.    |
| Default activation and authored suppression                             | **Separate controls/rollout boundary** — current rule is TCGC-owned and disabled by the client-sdk preset; absent from resource-manager. Older ARM activation controls are not reused.                                                                                                                                                                        |

## Notes

- **Count basis:** four independently valid original GET true-flag keys. Current TypeSpec valid operation groups are bounded 0–4; four raw events cap groups, but the current target/validity ledger is missing. The older four exact ARM pairs retain their own scope.
- **TypeSpec impact and files:** current manifest reports two diagnostic-bearing compiling projects out of 490. Shared baseline metadata supplies 4,338 unique project-source `.tsp` paths across all 490 inputs; installed/generated libraries are excluded. This is not a transitive compiler closure and is not the old 487-project inventory.
- **Percentage:** not assessed. Four equal raw totals and old-closure correspondence do not prove a current same-check numerator.
- **Difference:** current valid grouped difference bounded 4 − 4 through 4 − 0 = 0 to +4.
- **Raw difference:** current manifest 4 − 4 = 0; 490/490 equal raw counts, Swagger-higher 0 and TypeSpec-higher 0. Exact case attribution remains separate.
- **Population scope:** current recorded 490/490 ARM projects succeeded with zero failures/exclusions; production shared baseline `swagger-arm-20261117-6eeeaa99`. Older 487/specs2cd3 evidence is not added or relabeled.
- **Revisions and run policy:** current source `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, compiler 1.18.1, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`; [current manifest](runs/wave1-20261216/manifest.json). The evidence branch retains only its current manifest. Bounded named-cache inspection found candidate raw files, but available preparation manifests say configured/running and do not bind the completed driver/worker options and full source/package payload to this declared target-only capture. Unknown-profile events are not imported; raw-file absence is no longer the only limit. No new capture/control was run.
- **Validation:** current source/tests were inspected; the source report records 17 unit cases and 50 controls, but individual current execution receipts are not retained here. Old [reviews](proof/review-summary.json), [cold recovery](proof/cold-recovery.json) and [source/build binding](proof/source-build-provenance.json) apply only to source032/487. Do not call them current-source gates.
- **Evidence:** [current manifest](runs/wave1-20261216/manifest.json), [deterministic source/Swagger recount](report-refresh-counts.json), [historical scope and analysis](evidence-details.md), [older exact pairs](proof/gap-correspondence.json). Full equivalence, raw-extension retirement and migration acceptance remain unestablished.
