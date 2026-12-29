# Migration report: `LroLocationHeader`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [LroLocationHeader / RPC-Async-V1-07](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/packages/rulesets/src/spectral/az-arm.ts#L164-L178), [case-insensitive header predicate](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/packages/rulesets/src/spectral/functions/has-header.ts).
- **TypeSpec rules:** [lro-location-header](https://github.com/Azure/typespec-azure/blob/903e34ac784620601691e3341ef47d93afded981/packages/typespec-azure-resource-manager/src/rules/lro-location-header.ts).
- **Implementation PR:** [Azure/typespec-azure#6485](https://github.com/Azure/typespec-azure/pull/6485)

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |                                      Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | ----------------------------------------------: | -------------------------: | ---------------------------: |
|                            156 |                             166 | 100% (proposed Swagger baseline context recall) |                         48 |                          111 |

Each Swagger group is a project/path/method/numeric-202 missing-Location context. Each TypeSpec group is a distinct captured operation target with a bad numeric-202 response variant. Independent header predicates establish validity before pairing. All 166 TypeSpec findings are captured suppressed events; configured zero is not compliance.

## Why diagnostic counts differ

The common overlap is the **156 valid original response contexts**. Actual event-operation identity, source and selected HTTP route/verb, numeric 202, missing Location and retained wire witnesses establish each pair. An AST association or a shared project alone does not count.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                                                                   |
| -------------------------------- | ------: | -------: | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |     156 |      156 | Every original context has one actual TypeSpec event with the same source/selected/wire check. [Complete accounting](runs/refresh-20261228-pr6485/accounting.json).           |
| Swagger False positives          |       0 |        - | All 156 retained original contexts independently lack Location on 202, case-insensitively. Repeated input observations remain raw occurrences, not false positives.           |
| TypeSpec False Positives         |       - |        0 | All 166 actual source operations have a numeric 202 variant without Location. Source-only/removed-version cases remain valid under the stated source-program policy.          |
| Functional issues                |       0 |        0 | No confirmed missing required check among the 156 captured original contexts. This is not a universal template/range or migration-acceptance claim.                           |
| TypeSpec Improvements            |       - |        1 | Kusto's selected `@sharedRoute` response is emitted under `x-ms-paths`, outside Swagger's `paths` selector. [Exact example](report-refresh-assessment.md#kusto-x-ms-paths).   |
| Grouped cases (all observations) |     156 |      166 | Swagger 156 shared + 0 one-sided; TypeSpec 156 corresponding + 10 one-sided operation targets. Distinct SDK override operations are not merged merely because paths coincide. |
| Raw diagnostics                  |     235 |      166 | Swagger repeats Network's 12 contexts as 91 observations; all other 144 contexts occur once. TypeSpec is 0 configured + 166 captured suppressed, counted once each.           |

Matching grouped totals do not imply individual diagnostics pair, and shared keys do not establish operation-level, path-level, or API-version-level parity outside the explicitly proven contexts.

## One-sided cases

There are **0 Swagger-only**, **10 TypeSpec-only** and **156 shared** groups.

| Disposition                                                                                                                                      | Swagger-only | TypeSpec-only |
| ------------------------------------------------------------------------------------------------------------------------------------------------ | -----------: | ------------: |
| **Swagger False positives**                                                                                                                      |            0 |             0 |
| **TypeSpec False Positives**                                                                                                                     |            0 |             0 |
| **Functional issues - Swagger**                                                                                                                  |            0 |             0 |
| **Functional issues - TypeSpec**                                                                                                                 |            0 |             0 |
| **TypeSpec Improvements**                                                                                                                        |            0 |             1 |
| &nbsp;&nbsp;Selected Kusto shared-route 202 is under `x-ms-paths`; [example](report-refresh-assessment.md#kusto-x-ms-paths)                      |            0 |             1 |
| **Needs investigation**                                                                                                                          |            0 |             0 |
| **Outside comparison scope**                                                                                                                     |            0 |             9 |
| &nbsp;&nbsp;SDK override declarations absent from the selected HTTP graph; [five exact targets](report-refresh-assessment.md#sdk-only-overrides) |            0 |             5 |
| &nbsp;&nbsp;Removed-version NetApp/Network declarations; [four exact targets](report-refresh-assessment.md#removed-version-declarations)         |            0 |             4 |
| **Total (unique observed cases)**                                                                                                                |        **0** |        **10** |

Network contributes **91 Swagger observations / 12 original contexts / 13 TypeSpec events**. Its +79 input multiplicity is offset by one old `BastionHosts.updateTags` source event removed before the selected `2026-03-01` version. This is +78 raw, not another missing-Location defect.

The five SDK-only targets are DataBoxEdge's feasibility override, two Search shared-private-link overrides and two AppService network-trace slot overrides. Each has a real bad 202 source response and an explicit SDK override annotation, but no selected-service counterpart. NetApp's three SubvolumeInfo operations were removed in `2026-09-01`; Network's old updateTags was removed in `2026-01-01`. Their source warnings remain valid, not additional original matches.

_Comparison limits (non-additive):_ source programs are unprojected while Swagger and the selected HTTP view use the recorded service version. The TypeSpec rule also traverses SDK declarations and `x-ms-paths` routes. A suppression explains configured absence, not policy retirement. For [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438).

## Function-level coverage

| Swagger behavior                                                            | TypeSpec outcome and limit                                                                                                                                                                                                                                                                                                                                                                                                                |
| --------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Numeric 202 response must include Location, irrespective of header case     | **Covered in all 156 captured original contexts** — actual source, selected operation and wire response predicates match. [Source](https://github.com/Azure/typespec-azure/blob/903e34ac784620601691e3341ef47d93afded981/packages/typespec-azure-resource-manager/src/rules/lro-location-header.ts) scans every 202 variant and compares header names case-insensitively.                                                                 |
| Project template aliases and concrete inherited generic-interface endpoints | **Discriminating controls passed** — [eight owning tests](https://github.com/Azure/typespec-azure/blob/903e34ac784620601691e3341ef47d93afded981/packages/typespec-azure-resource-manager/test/rules/lro-location-header.test.ts) include one exposed alias, inherited endpoint, two independent aliases and mixed-case compliant Location. Declaration/source-template guards do not establish general parity for every authorable shape. |
| Non-202 responses and multiple 202 variants                                 | **Source boundary retained** — non-202 control is compliant; implementation checks each variant and reports once per operation. Numeric status ranges are not handled by the strict `statusCodes === 202` branch; observed matches all use numeric 202, not ranges.                                                                                                                                                                       |
| Selected shared routes and SDK-only/removed declarations                    | **Different scope, not false positives** — one Kusto selected-route improvement and nine valid source-policy findings remain separate from original recall.                                                                                                                                                                                                                                                                               |
| Authored suppression and default activation                                 | **Suppression capture verified across 490 programs** — 166 hidden events reconcile exactly. Target-only capture does not assess normal default activation or an enablement PR.                                                                                                                                                                                                                                                            |

## Notes

- **Count basis:** 156 independent valid original contexts; 166 valid distinct actual operation targets. There are 156 same-check pairs, one selected-route improvement and nine outside-comparison source findings. Grouped keys are not independent-defect counts.
- **TypeSpec impact and files:** 48 compiling projects have scoped observed configured or captured suppressed diagnostics; 111 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4,342` is retained only as historical assessment provenance, not as an impacted-file count.
- **Percentage:** proposed Swagger baseline context recall = 156 / (156 + 0) × 100. It uses independent validity and exact check correspondence, not 47/47 project overlap or 166/235 raw totals. No blanket equivalence or migration acceptance is claimed.
- **Difference:** 156 − 166 = −10 valid grouped source/context findings under the stated different engine populations, not ten Swagger defects.
- **Raw difference:** 235 − 166 = (91 − 13) + (144 − 153) = +78 − 9 = +69; equivalently 79 repeated observations − 10 additional source events. Swagger-higher excess 78, TypeSpec-higher 9, absolute difference 87; 484/490 equal raw-count projects. [Signed project ledger](runs/refresh-20261228-pr6485/project-accounting.csv).
- **Population scope:** fresh frozen PR6485 capture completed 490/490 ARM projects, zero failures/unassessed projects, zero source HTTP/selected-version association errors. The shared production Swagger baseline was read-only; no Swagger generation occurred.
- **Revisions and run policy:** candidate `903e34ac784620601691e3341ef47d93afded981`, core `b2a2faf41ffed43c2cb790c14691709c2b090c2a`, compiler 1.19.0, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`; source/target-only/exhaustive suppression capture. [Manifest](runs/refresh-20261228-pr6485/manifest.json) records 1,882.11 seconds under 3,600 and source/archive/worker identities. The 168→166 old/new aggregate is not isolated code-effect evidence: old source/core/closure and configured-versus-suppressed accounting differ.
- **Validation:** eight focused tests and six canonical/instrumented positive/compliant/suppressed compilations passed; original event/AST/HTTP invariants and all 15 package archives/3,005 payload members were verified. Baseline all 99,960 indexed files passed before/after the first pair. [Validation](runs/refresh-20261228-pr6485/validation.json), [controls](runs/refresh-20261228-pr6485/controls.json). These are the coordinator's completed capture checks, not reruns by this author. Public download replay, large-asset publication, PR-wide CI and acceptance remain pending/unassessed.
- **Evidence:** [current grouped cases and source examples](report-refresh-assessment.md), [complete deterministic accounting](runs/refresh-20261228-pr6485/accounting.json), [sanitized events](runs/refresh-20261228-pr6485/native-results.json.gz), [historical scope only](evidence-details.md). The large semantic stream remains in the sealed coordinator packet for publication; no future release URL/hash or successful public replay is invented.
