# Migration report: OperationsApiSchemaUsesCommonTypes

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [OperationsApiSchemaUsesCommonTypes](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/packages/rulesets/src/spectral/az-arm.ts#L1071-L1085).
- **TypeSpec rules:** [use-standard-operations-response](https://github.com/Azure/typespec-azure/blob/d38fce3a4eba573615eaa2e78bb739c588a8f1f7/packages/typespec-azure-resource-manager/src/rules/use-standard-operations-response.ts), observed named result-body/reference scope.
- **Implementation PR:**

Member of the completed [full-2 group](../../migration.md), not an old run2 seal.

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |                                        Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | ------------------------------------------------: | -------------------------: | ---------------------------: |
|                             86 |                              86 | 100% (proposed named result-body baseline recall) |                         86 |                           86 |

## Why diagnostic counts differ

The source policy and literal pattern are different predicates. Matching uses
the actual returned named model and its retained reference under the guarded
producer contract, not literal-to-Type identity.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                                                                 |
| -------------------------------- | ------: | -------: | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |      86 |       86 | Actual operation/version/body binding, named source/selected ownership, no reference/common-definition override, exact naming and retained local-reference/check witnesses. |
| Swagger False positives          |       2 |        - | Scoped suffix endpoints outside the tenant requirement.                                                                                                                     |
| TypeSpec False Positives         |       - |        0 | All 86 captured custom single 200 bodies violate the documented kind/name/namespace source policy.                                                                          |
| Functional issues                |       0 |        0 | No confirmed corpus affected group; arbitrary reference/transformation boundaries remain unassessed policy/functionality limits.                                            |
| TypeSpec Improvements            |       - |        0 | No unmatched additional group in this observed reference scope.                                                                                                             |
| Grouped cases (all observations) |      88 |       86 | 86 shared tenant result-body groups plus two scoped Swagger groups.                                                                                                         |
| Raw diagnostics                  |      88 |       86 | One original reference report per endpoint; all 86 shared source warnings are attributed in this member scope, without duplicating them in the group.                       |

Matching totals do not establish complete literal-reference syntax or arbitrary
source override equivalence.

## One-sided cases

| Disposition                                                     |                                   Swagger-only | TypeSpec-only |
| --------------------------------------------------------------- | ---------------------------------------------: | ------------: |
| **Swagger False positives**                                     |                                              2 |             0 |
| &nbsp;&nbsp;Scoped suffix paths admitted by unanchored selector | [2](../../assessment.md#scoped-swagger-groups) |             0 |
| **TypeSpec False Positives**                                    |                                              0 |             0 |
| **Functional issues - Swagger**                                 |                                              0 |             0 |
| **Functional issues - TypeSpec**                                |                                              0 |             0 |
| **TypeSpec Improvements**                                       |                                              0 |             0 |
| **Needs investigation**                                         |                                              0 |             0 |
| **Outside comparison scope**                                    |                                              0 |             0 |
| **Total (unique observed cases)**                               |                                          **2** |         **0** |

Of the 86 tenant endpoints, 50 have valid custom shapes and 36 also violate the
shape member. All return actual custom named models through a captured body
property or direct response. Their local named references violate the original
pattern. ResourceConnector's exact common `@clientName("applianceOperationsList")`
explains its retained spelling; no case-folding bridge is used.

## Function-level coverage

| Swagger behavior                                       | TypeSpec outcome and limit                                                                                                                                                                                                              |
| ------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Literal common-types OperationListResult reference     | **Observed named-body relation confirmed for 86 groups.** The actual custom body is independently identified before the retained reference is checked. Source policy rejects that returned model; it does not parse the literal string. |
| Canonical Model kind/name/full namespace               | **Implemented source policy.** Actual library origin is checked in analysis. The production predicate does not compare canonical pointers.                                                                                              |
| Body-property/direct-return and naming relationships   | **Guarded and tested.** Swagger-producer/TypeSpec-source return/body templates are byte-identical; actual type binding and source/selected owners agree. Naming overrides are exact captured common/autorest values, not guessed names. |
| useRef/external-type-ref and transformed common models | **Not independently checked.** These can decouple emitted references from the accepted semantic namespace/name. Focused controls and owning-library/emitter policy review remain needed; no original-syntax retirement is approved.     |
| Paths/x-ms-paths and tenant/method boundaries          | **Scoped difference.** The original unresolved literal selector includes x-ms-paths and unanchored suffixes; the source rule anchors tenant GET paths. Preserve these limits outside observed direct named bodies.                      |

## Notes

- **Count basis:** 86 independently valid and related named result-body groups. The 36 shape-overlap warnings are not added again; group source total remains 86.
- **TypeSpec impact and files:** 86 compiling projects have scoped observed configured or captured suppressed diagnostics; 86 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4342` is retained only as historical assessment provenance, not as an impacted-file count.
- **Percentage:** proposed named result-body baseline recall `86 / (86 + 0) = 100%`; no universal literal-pattern or functional equivalence claim.
- **Difference:** valid grouped findings `86 - 86 = 0`.
- **Raw difference:** `88 - 86 = +2`, the two scoped reports. This member count is reconstructed from actual body/reference relations, not copied from equal totals.
- **Population scope:** completed full-2 490/490 ARM programs, zero TypeSpec/metadata failures; actual source/selected-version relationships retained.
- **Revisions and run policy:** exact d38/core c2/specs 6eee new source/target-only/frozen-reference suppression capture; original configured run2 remains historical.
- **Validation:** exact body/diagnostic guards and deterministic reference matcher pass. Coordinator large-packet audit/publication, defaults, whole-PR CI and acceptance remain outside this conclusion.
- **Evidence:** [complete ledger and bridge receipts](../../full-2-case-ledger.json), [analysis/member matrix](../../assessment.md), [source examples](../../evidence-details.md), [group](../../migration.md), and [Azure/typespec-azure#6207](https://github.com/Azure/typespec-azure/issues/6207).
