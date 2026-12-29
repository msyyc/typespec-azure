# Migration report: standard operations responses

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [OperationsApiResponseSchema](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/packages/rulesets/src/spectral/functions/operations-api-schema.ts), [OperationsApiSchemaUsesCommonTypes](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/packages/rulesets/src/spectral/az-arm.ts#L1071-L1085).
- **TypeSpec rules:** [use-standard-operations-response](https://github.com/Azure/typespec-azure/blob/d38fce3a4eba573615eaa2e78bb739c588a8f1f7/packages/typespec-azure-resource-manager/src/rules/use-standard-operations-response.ts).
- **Implementation PR:**

This is the completed **full-2 source/target-only assessment**, not a
retrospective seal for configured run2. Keep the [shape member](members/OperationsApiResponseSchema/migration.md)
and [reference member](members/OperationsApiSchemaUsesCommonTypes/migration.md) together.

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |                                        Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | ------------------------------------------------: | -------------------------: | ---------------------------: |
|                             86 |                              86 | 100% (proposed named result-body baseline recall) |                         86 |                           86 |

Counts use project, selected version, tenant GET operations path and its actual
named 200 result-body requirement. They do not count one shared warning twice.
This measured recall does not establish complete literal-reference syntax parity.

## Why diagnostic counts differ

Both linters' validity is established before matching. Actual semantic operation,
source/selected body, body-property/direct-return and retained-schema witnesses
establish the relation; equal counts or interface names do not.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                                                                                              |
| -------------------------------- | ------: | -------: | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |      86 |       86 | Guarded named result-body relations: 36 endpoints violate both original checks; 50 violate only the reference check. Each shared source warning counts once. [Complete ledger](full-2-case-ledger.json). |
| Swagger False positives          |       2 |        - | Unanchored suffix selectors admit two scoped endpoints outside the tenant requirement; four original raw reports.                                                                                        |
| TypeSpec False Positives         |       - |        0 | All 86 actual single 200 custom bodies violate the documented Model kind/name/namespace policy. Canonical-library origin is verified separately; pointer inequality is not the predicate.                |
| Functional issues                |       0 |        0 | No confirmed affected group in this observed named-body scope. Reference overrides and transformed-common branches remain source-policy limits, not fabricated corpus defects.                           |
| TypeSpec Improvements            |       - |        0 | No unmatched additional group in this combined comparison. The shape member excludes 50 identity-only source warnings supplied to the reference member.                                                  |
| Grouped cases (all observations) |      88 |       86 | Swagger 86 shared tenant groups plus two scoped groups; TypeSpec 86 shared groups and zero additional groups.                                                                                            |
| Raw diagnostics                  |     126 |       86 | Swagger 38 shape plus 88 reference reports. TypeSpec 86 configured, zero suppressed. Difference 40 is 36 overlapping member reports plus four scoped reports.                                            |

Matching grouped totals do not imply raw diagnostic bijection. These relations
do not establish general many-to-many matching or every authorable reference policy.

## One-sided cases

There are two Swagger-only endpoint groups and zero TypeSpec-only groups.

| Disposition                                                                   |                             Swagger-only | TypeSpec-only |
| ----------------------------------------------------------------------------- | ---------------------------------------: | ------------: |
| **Swagger False positives**                                                   |                                        2 |             0 |
| &nbsp;&nbsp;Scoped suffix matches in SiteRecovery and KubernetesConfiguration | [2](assessment.md#scoped-swagger-groups) |             0 |
| **TypeSpec False Positives**                                                  |                                        0 |             0 |
| **Functional issues - Swagger**                                               |                                        0 |             0 |
| **Functional issues - TypeSpec**                                              |                                        0 |             0 |
| **TypeSpec Improvements**                                                     |                                        0 |             0 |
| **Needs investigation**                                                       |                                        0 |             0 |
| **Outside comparison scope**                                                  |                                        0 |             0 |
| **Total (unique observed cases)**                                             |                                    **2** |         **0** |

SiteRecovery's path includes subscription/resource-group scope.
KubernetesConfiguration's second provider occurs below a cluster resource.
Both original suffix selectors report each endpoint; the TypeSpec anchored
tenant regex excludes them. KubernetesConfiguration's separate tenant endpoint
remains in scope.

The 36 shared-shape cases have an actual material missing-field witness in the
source, selected body and retained schema. Advisor and Network lack
`value.items.isDataAction`; their warning targets a project interface while
the inherited operation belongs to a library. The [source excerpts and all
other cases](evidence-details.md) preserve those relationships.

For the reference member, the retained direct local reference is bound to the
actual named result model, not treated as a canonical Type identity. The
Swagger-producer/TypeSpec-source generic return and body templates are byte-identical, including
sealed producer package members. Actual body/direct-return type binding,
selected-operation mapping, no reference/common-definition override, naming
and check fingerprints are required. ResourceConnector's
`ApplianceOperationsList` → `applianceOperationsList` uses its exact captured
common `@clientName`, never case-insensitive matching.

## Function-level coverage

| Swagger behavior                                                     | TypeSpec outcome and limit                                                                                                                                                                                                                                                             |
| -------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Value/items/name/isDataAction/display and nested display fields      | **Observed coverage confirmed for 36 groups.** The original presence checks and allOf traversal remain distinct from requiredness/scalar types. Actual source/selected bodies and schemas share the material defect; the verified canonical library model supplies the required shape. |
| Common-types 200 schema literal reference                            | **Observed named-body relation confirmed for 86 groups.** Source policy rejects the actual custom result model, and the retained reference encodes that same named body under the guarded producer contract. This is not literal-string-to-Type identity or full syntactic parity.     |
| 200 response alternatives and project-interface fallback             | **Captured and controlled.** All 86 corpus findings have one actual eligible non-error single body. Missing/empty bodies, mixed unions and status ranges remain separate executed control branches; they are not invented corpus members.                                              |
| Canonical namespace/name versus actual library pointer               | **Different identity tests.** The rule checks kind/name/full namespace, not pointer equality. Actual canonical library origin is independently verified for this assessment.                                                                                                           |
| Arbitrary useRef/external-ref overrides or transformed common models | **Not independently enforced by this rule.** Emission can select a reference independently of the accepted semantic name/namespace. Focused authorability/control and owning-library/emitter policy review remain required before full original-syntax equivalence or retirement.      |
| GET/tenant/provider and paths/x-ms-paths boundaries                  | **Scoped difference.** TypeSpec uses an anchored case-insensitive path; the shape member selects paths only, while the reference member also selects x-ms-paths. Multi-dot/provider and other synthetic boundaries remain explicit, not additional corpus matches.                     |

## Notes

- **Count basis:** 86 independently valid named result-body groups on both sides. Member contributions are shape 36 and reference 86, overlapping in 36 warnings: combined 86, never 122. All raw original reports remain retained.
- **TypeSpec impact and files:** 86 compiling projects have scoped observed configured or captured suppressed diagnostics; 86 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4342` is retained only as historical assessment provenance, not as an impacted-file count.
- **Percentage:** proposed named result-body baseline recall `86 / (86 + 0) = 100%`, requiring the guarded operation/body/check relationship. No blanket functional equivalence, literal-syntax parity or acceptance follows.
- **Difference:** complete valid grouped findings `86 - 86 = 0`; observed grouped difference `88 - 86 = 2` is the scoped false-positive set.
- **Raw difference:** `126 - 86 = +40`; 452 equal projects, Swagger-higher excess 40, TypeSpec-higher excess zero. [Signed reconciliation](full-2-case-ledger.json).
- **Population scope:** completed 490/490 frozen ARM projects; zero TypeSpec or metadata failures. Source programs are unprojected, then linked to actual selected-version operations and bodies. No regeneration or extra corpus run by this author.
- **Revisions and run policy:** d38fce3a4eba573615eaa2e78bb739c588a8f1f7/core c2b1bf62972de761df5aefe4337d611dc5e25c34; specs 6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc; baseline identity 7eebd1aed4f40d8305c29be3ecbf6b4ee4585db2f4b3b1b4fe5c800fac7583d8. Full-2 is source/target-only/frozen-reference/suppression-inclusive, elapsed 1,921.279 seconds under 3,600.
- **Validation:** exact callback/diagnostic multisets, original source/HTTP invariants, package overlap, source/selected operation/body guards and deterministic matcher checks pass. Large-packet hash/input/package audit and publication remain coordinator-owned; defaults, whole-PR CI and migration acceptance are not assessed.
- **Evidence:** [full case ledger](full-2-case-ledger.json), [assessment/member matrix](assessment.md), [source-backed mechanisms](evidence-details.md), and the retained [historical missing-ledger receipt](same-run-recovery.json).
- **Gap analysis and decision:** keep the observed source policy; no production correction is justified by these corpus findings. Preserve the unowned literal override/transformation boundary and [Azure/typespec-azure#6207](https://github.com/Azure/typespec-azure/issues/6207). Policy retirement, package availability and enablement approval remain separate.
