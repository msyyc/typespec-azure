# Migration report: standard operations responses

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/9e03f00be50eb31a81c14cd9a86315883698bde5/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`OperationsApiResponseSchema`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/packages/rulesets/src/spectral/functions/operations-api-schema.ts), [`OperationsApiSchemaUsesCommonTypes`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/packages/rulesets/src/spectral/az-arm.ts#L1071-L1085).
- **TypeSpec rules:** [`use-standard-operations-response`](https://github.com/Azure/typespec-azure/blob/d38fce3a4eba573615eaa2e78bb739c588a8f1f7/packages/typespec-azure-resource-manager/src/rules/use-standard-operations-response.ts).
- **Implementation PR:**

Members: [response shape](members/OperationsApiResponseSchema/migration.md) and
[common-types identity](members/OperationsApiSchemaUsesCommonTypes/migration.md).
This report retains run2's source and closure, not a new-head capture.

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |   Percentage | TypeSpec impacted projects | TypeSpec spec files |
| -----------------------------: | ------------------------------: | -----------: | -------------------------: | ------------------: |
|                             86 |                            0-86 | Not assessed |                         86 |                4338 |

## Why diagnostic counts differ

Swagger observations can be grouped by `(project, tenant GET operations path)`.
The raw member paths establish 86 valid tenant groups and two scoped groups.
TypeSpec has 86 reported occurrences in 86 projects, but no admissibly bound
operation/body/diagnostic/version ledger. Those totals do not establish complete
validity, 36/50 member attribution or a common cross-linter overlap count.

| Comparison                       |      Swagger |     TypeSpec | Explanation                                                                                                                                                                                 |
| -------------------------------- | -----------: | -----------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 | Not assessed | Not assessed | No same-run individual TypeSpec path/body/version ledger was recovered. The 86/86 totals and synthetic source controls do not prove corpus pairing.                                         |
| Swagger False positives          |            2 |            - | Two original endpoint groups are resource-group/extension paths admitted by the Swagger suffix regex, not tenant provider operations endpoints.                                             |
| TypeSpec False Positives         |            - | Not assessed | Source controls define the intended predicate, but the actual 86 corpus targets and bodies are not retained.                                                                                |
| Functional issues                | Not assessed | Not assessed | Required-check matching and unexplained one-sided endpoint findings cannot be adjudicated from project counts.                                                                              |
| TypeSpec Improvements            |            - | Not assessed | Additional canonical-model/body checks exist in source; their actual corpus contribution is not attributed.                                                                                 |
| Grouped cases (all observations) |           88 | Not assessed | Swagger endpoint union: 86 tenant plus two scoped groups. TypeSpec's 86 affected projects are not an endpoint/group inventory.                                                              |
| Raw diagnostics                  |          126 |           86 | Swagger 38 shape plus 88 common-types occurrences; recorded selected-rule TypeSpec output 86. Default-configured count is zero; no exhaustive suppression-inclusive capture is established. |

Matching grouped totals do not imply individual diagnostics pair, and shared keys
do not establish operation-level, path-level, or API-version-level parity.

## One-sided cases

Two scoped Swagger endpoint groups are independently identified. Complete
one-sided endpoint sets remain unassessed. The project guard is 86 shared
affected projects, one Swagger-only project and no TypeSpec-only project; it is
not a same-check endpoint comparison.

| Disposition                                                                      |                             Swagger-only |    TypeSpec-only |
| -------------------------------------------------------------------------------- | ---------------------------------------: | ---------------: |
| **Swagger False positives**                                                      |                                        2 |                0 |
| &nbsp;&nbsp;Unanchored suffix admits scoped operations paths                     | [2](assessment.md#scoped-swagger-groups) |                0 |
| **TypeSpec False Positives**                                                     |                                        0 |     Not assessed |
| **Functional issues - Swagger**                                                  |                             Not assessed |     Not assessed |
| **Functional issues - TypeSpec**                                                 |                             Not assessed |     Not assessed |
| **TypeSpec Improvements**                                                        |                                        0 |     Not assessed |
| **Needs investigation**                                                          |                             Not assessed |     Not assessed |
| &nbsp;&nbsp;Same-run TypeSpec paths, 200 bodies, versions and member attribution |                             Not assessed |     Not assessed |
| **Outside comparison scope**                                                     |                                        0 |                0 |
| **Total (unique observed cases)**                                                |                         **Not assessed** | **Not assessed** |

SiteRecovery's scoped path is
`/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.RecoveryServices/operations`.
KubernetesConfiguration's second provider appears below a cluster resource.
Swagger's suffix regex matches both; the assessed TypeSpec source anchors
`^/providers/[^/]+/operations$`. Each Swagger member reports both scoped paths,
giving four raw occurrences and two endpoint groups. The whole
KubernetesConfiguration project is not excluded.

The Swagger-only member inventory has 36 tenant endpoints reported by both
original rules and 50 reported only by the common-types rule. These are
**Swagger membership facts**, not 36/50 attributed TypeSpec warnings. Source tests
distinguish a shape-valid custom model from one missing fields, but do not
identify which corpus TypeSpec operation produced each recorded warning.

## Function-level coverage

| Swagger behavior                                              | TypeSpec outcome and limit                                                                                                                                                                                                                                                  |
| ------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Operations response contains required value-array item fields | **Related implemented predicate; corpus matching not assessed.** Requiring the canonical model supplies its shape, but no retained individual body/operation ledger proves detection of all 36 observed tenant shape groups.                                                |
| Operations API uses common-types result                       | **Implemented source policy.** Canonical type identity is checked; aliases/canonical returns are accepted in the source controls, copies and same-named user models rejected. Actual 86 corpus correspondences and literal emitted-reference equivalence remain unassessed. |
| 200 response selection and wrappers                           | **Defined by source/tests.** Missing/empty 200 bodies, mixed unions and status ranges containing 200 are distinct cases. No measured per-case corpus attribution or new test execution is claimed.                                                                          |
| Inherited operations, path and method boundaries              | **Scoped source behavior.** GET and anchored tenant paths are checked; inherited targets can fall back to the project interface. These controls do not replace missing corpus target identities.                                                                            |

## Notes

- **Count basis:** 86 valid Swagger tenant endpoint groups; TypeSpec valid groups bounded `0-86` by 86 raw occurrences, not 86 automatically valid endpoints. The precise unknown is actual source/body/version/target validity and correspondence. The 36/50 split is retained only as Swagger member co-occurrence.
- **TypeSpec impact and files:** 86 observed impacted projects out of 490; default-configured output zero. [4,338 project-snapshot `.tsp` inputs](report-recount.json), including captured client/back-compat inputs; installed libraries/outside-snapshot imports excluded. Not full compiler-input or diagnostic-source files.
- **Percentage:** Not assessed. No complete same-run correspondence ledger; neither equal 86 totals, project overlap nor synthetic controls establish recall.
- **Difference:** Valid bounds `86 - 86 .. 86 - 0 = 0 .. +86`; no exact complete grouped difference is claimed.
- **Raw difference:** `126 - 86 = +40`. Swagger-only grouping accounts for 36 additional member reports and four scoped reports; the numerical remainder `86 - 86 = 0` is not semantic pairing. 452 project raw counts equal, Swagger-higher excess 40 and TypeSpec-higher excess zero, as bookkeeping only.
- **Population scope:** 490 assessable ARM projects; specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`, selected-version baseline `swagger-arm-20261117-6eeeaa99`, source program/frozen-reference.
- **Revisions and run policy:** Assessed candidate `d38fce3a4eba573615eaa2e78bb739c588a8f1f7`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, compiler `1.18.1`, retained 18-package hashes. Do not relabel another source/closure or cache as this run. The recorded profile has no exhaustive suppression capture.
- **Validation:** Bounded recovery checked this run's committed tree, task/manifest, own baseline structure and one bounded same-family release-metadata lookup. No admissibly bound individual ledger or same-run archive locator was recovered. Source controls remain supporting source evidence, not corpus pairings. No corpus/compilation or new approval. [Recovery receipt](same-run-recovery.json); existing tracking [Azure/typespec-azure#6207](https://github.com/Azure/typespec-azure/issues/6207).
- **Evidence:** Current [assessment and decisions](assessment.md), [recovery](same-run-recovery.json), [recount](report-recount.json), pinned [raw coverage](https://github.com/msyyc/typespec-azure/blob/c21206b0e34c82aed48e622cde4786f263d0fd82/migration-evidence/tasks/use-standard-operations-response/runs/run-2/coverage.json) and [manifest](https://github.com/msyyc/typespec-azure/blob/c21206b0e34c82aed48e622cde4786f263d0fd82/migration-evidence/tasks/use-standard-operations-response/runs/run-2/manifest.json). The pinned historical `evidence-details.md` states stronger pairing conclusions unsupported by its retained individual evidence; it is not this report's acceptance or recall conclusion.
