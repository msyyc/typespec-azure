# Migration report: `OperationsAPIImplementation`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`OperationsAPIImplementation`](https://github.com/Azure/azure-openapi-validator/blob/e1b8b207a196cf2fc288593efec22e6e38ab98d5/docs/operations-api-implementation.md).
- **TypeSpec rules:** [`missing-operations-endpoint`](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/operations-interface-missing.ts).
- **Implementation PR:**

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings | Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| ------------------------------ | ------------------------------- | ---------- | -------------------------- | ---------------------------- |
| 244                            | 250                             | 100%       | 250                        | 250                          |

All 244 valid Swagger absence groups have the same provider-service/version absence and TypeSpec namespace/helper witnesses. TypeSpec independently has 250 valid source-policy groups: 244 corresponding absence groups and six real endpoints that fail its stronger name/list/segment requirement. The percentage concerns the original valid absence denominator only.

## Why diagnostic counts differ

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                     |
| -------------------------------- | ------- | -------- | ------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 | 244     | 244      | Exact provider-service and selected-version path absence plus actual namespace/helper evidence, not project intersection alone. |
| Swagger False positives          | 2       | -        | SQL/Network endpoints exist; 159 sibling-file observations reduce to two invalid absence groups.                                |
| TypeSpec False Positives         | -       | 0        | All 250 satisfy the source helper; wire-only acceptance of custom interfaces is a separate policy decision.                     |
| Functional issues                | 0       | 0        | No confirmed missing absence check. The source helper does not itself inspect HTTP method/body.                                 |
| TypeSpec Improvements            | -       | 6        | Six valid stronger source-policy findings; their custom GET endpoints already satisfy the Swagger path check.                   |
| Grouped cases (all observations) | 246     | 250      | 244 corresponding groups, two Swagger false positives, six additional source-policy groups.                                     |
| Raw diagnostics                  | 404     | 250      | Complete raw source channels; retain configured/suppressed split in the packet.                                                 |

## One-sided cases

| Disposition                                                                      | Swagger-only | TypeSpec-only |
| -------------------------------------------------------------------------------- | ------------ | ------------- |
| **Swagger False positives**                                                      | 2            | 0             |
| &nbsp;&nbsp;SQL/Network qualifying route exists only in some sibling files       | 2            | 0             |
| **TypeSpec False Positives**                                                     | 0            | 0             |
| **Functional issues - Swagger**                                                  | 0            | 0             |
| **Functional issues - TypeSpec**                                                 | 0            | 0             |
| **TypeSpec Improvements**                                                        | 0            | 6             |
| &nbsp;&nbsp;Custom GET endpoint fails actual Operations/list/segment recognition | 0            | 6             |
| **Needs investigation**                                                          | 0            | 0             |
| **Outside comparison scope**                                                     | 0            | 0             |
| **Total (unique observed cases)**                                                | 2            | 6             |

DeveloperHub, DevTestLabs, Quota, Reservations, ResourceHealth and ServiceFabricManagedClusters have actual selected GET operations endpoints, but lack a recognized `Operations.list` with segment `operations`. Their source warnings are valid under that stronger policy. Applying the stronger requirement to legacy custom services still needs ARM-owner approval; it is not six missing wire endpoints.

SQL's 141 and Network's eighteen sibling-file observations are false positives. BatchPricingsAPI has two raw observations for one real absence group. Every differing project and the 244 matched absence cases are retained in [current case ledger](current-case-ledger.json).

## Function-level coverage

| Swagger behavior                                            | TypeSpec outcome and limit                                                                                                                                                                                                                                                                                                                   |
| ----------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| ARM provider must implement its operations API              | **Related but not identical.** The rule visits service namespaces with provider metadata, then searches for interface `Operations` with operation `list` whose segment is `operations`. Canonical template inheritance is not an identity predicate. The rule does not inspect actual HTTP method/path/body.                                 |
| Original Global root/path inventory                         | **Verified predicate, not reconstructed execution.** Rulesets 2.2.6 calls getOperationApi over inventory documents' paths/x-ms-paths with anchored tenant regex. Any matching path supplies a result even without GET/200/schema. Actual per-root inventories still need attribution; do not infer a missing GET from this original warning. |
| Multi-file services                                         | **Avoids the demonstrated Swagger false positives.** Namespace-level inspection does not require `/operations` in every emitted file.                                                                                                                                                                                                        |
| Standard Operations interface and missing-interface control | **Covered by canonical controls.** The assessed tests include a standard interface that passes and absence of the standard interface that warns. Custom-interface behavior follows the source predicate, not a universal wire-compatibility claim.                                                                                           |

## Notes

- **Population scope:** 490/490 successful ARM source programs; zero metadata failures. Source `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, compiler 1.18.1, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`. The source program is not a version projection; selected-version Swagger and source-only findings remain distinct.
- **TypeSpec impact and files:** 250 compiling projects have scoped observed configured or captured suppressed diagnostics; 250 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4342` is retained only as historical assessment provenance, not as an impacted-file count.
- **Revisions and run policy:** completed historical-216 full-3 supplies these results. Canonical diagnostic multisets reconcile with observational metadata, including configured and suppressed channels. All fifteen package payloads/2,965 members and immutable baseline before/after passed. No production source changed and no Swagger was regenerated.
- **Recovery:** [https://github.com/msyyc/typespec-azure/releases/tag/migration-unassessed-20261229-native](https://github.com/msyyc/typespec-azure/releases/tag/migration-unassessed-20261229-native) and [complete shared packet](https://github.com/msyyc/typespec-azure/releases/download/migration-unassessed-20261229-native/historical-216-native-semantic.zip); fresh download hash, safe extraction and all 1,637 indexed files/490 project channels passed. Twenty representative downloaded common controls passed; these are saved-packet audits and representative controls, not a regenerated corpus.
- **Acceptance:** target-rule evidence does not establish default activation, green CI, approval of stronger policy, or migration acceptance.
- **Count basis:** `244 - 250 = -6` is a stronger-policy difference. Raw `404 - 250 = 154 = 159 + 1 - 6`; 481 equal projects, Swagger excess 160 and TypeSpec excess six. No opposite project differences are cancelled.
- **Actual source policy:** the helper checks literal interface name `Operations`, operation `list`, and segment `operations`; canonical inheritance is not its identity predicate. Original rulesets 2.2.6 calls the Global path inventory with an anchored provider pattern. A qualifying path is sufficient even without GET/200/schema; missing GET is not inferred from a Swagger warning.
- **Evidence:** [current assessment](current-assessment.json), [case ledger](current-case-ledger.json), [code-backed witnesses](evidence-details.md). No code change is justified by totals. The stronger-source policy remains an explicit owner decision.

- **Percentage:**100%=244/244exactoriginalvalidabsencegroups;not approvalofstrongerinterfacepolicy.
- **Difference:**244-250=-6;stronger-sourcepolicy,not missingwireendpointcount.
- **Raw difference:**404-250=154=160-6;481 equalprojects.
