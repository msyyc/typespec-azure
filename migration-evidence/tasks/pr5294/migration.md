# Migration report: consolidated ARM PATCH body checks

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/9e03f00be50eb31a81c14cd9a86315883698bde5/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`PatchBodyParametersSchema`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/patch-body-parameters-schema.md), [`ConsistentPatchProperties`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/consistent-patch-properties.md), [`UnSupportedPatchProperties`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/un-supported-patch-properties.md), [`PatchPropertiesCorrespondToPutProperties`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/patch-properties-correspond-to-put-properties.md).
- **TypeSpec rules:** [`no-unsafe-patch-body-properties`](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/no-unsafe-patch-body-properties.ts).
- **Implementation PR:** [Azure/typespec-azure#5294](https://github.com/Azure/typespec-azure/pull/5294)

Members: [required/default](members/PatchBodyParametersSchema/migration.md),
[layout](members/ConsistentPatchProperties/migration.md),
[immutable input](members/UnSupportedPatchProperties/migration.md), and
[historical staging comparison](members/PatchPropertiesCorrespondToPutProperties/migration.md).

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |   Percentage | TypeSpec impacted projects | TypeSpec spec files |
| -----------------------------: | ------------------------------: | -----------: | -------------------------: | ------------------: |
|                        683-981 |                          0-1422 | Not assessed |                        134 |                4338 |

## Why diagnostic counts differ

This table is **production-only, 490 projects, three Swagger members**. Grouping
must preserve `(member/check, project, PATCH route, property path)` before
normalizing proven overlap. Read-only recovery of the retained Swagger/source
baseline establishes 623 distinct required/default/visibility field groups and
60 writable immutable-field groups independently. Another 46 immutable groups
have reference-sibling exemption annotations requiring interpretation; they
are not automatically valid or false positive. Other Swagger groups remain pending.
The 431 file-independent JSON locations collapse different checks/fields and
cannot bound this finer group count. The saved latest manifest has no per-check
TypeSpec diagnostic ledger with its required producer/closure binding. Individual
rows exist in local `run-7-presupp`, but its own source/core and complete loaded
payload binding is missing. Historic 487-project attribution and an adjacent
unfinished setup manifest cannot fill that gap.

| Comparison                       |      Swagger |     TypeSpec | Explanation                                                                                                                                                                                                                                      |
| -------------------------------- | -----------: | -----------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Equivalent cases                 | Not assessed | Not assessed | 114 shared affected projects do not prove same-check or per-property correspondence. Historic shared callbacks are separately scoped.                                                                                                            |
| Swagger False positives          |            0 |            - | Zero confirmed subtotal in the recovered predicate witnesses; 98 required/default raw occurrences still lack unambiguous exact fields, and layout checks remain pending.                                                                         |
| TypeSpec False Positives         |            - | Not assessed | Current per-check targets are missing; source implementation and passing tests do not adjudicate every captured occurrence.                                                                                                                      |
| Functional issues                | Not assessed | Not assessed | Effective-input, synthetic-field and property-layout decisions remain distinct; no current grouped affected-case count can be manufactured.                                                                                                      |
| TypeSpec Improvements            |            - | Not assessed | Falsy defaults and generic immutability have historic evidence, not current independently grouped subtotals.                                                                                                                                     |
| Grouped cases (all observations) | Not assessed | Not assessed | 431 JSON locations, 709 provisional safety-field keys and 106 immutable keys are known; 86 unresolved safety keys and layout grouping prevent a complete total. Potential individual TypeSpec rows lack admissible source/core/payload binding.  |
| Raw diagnostics                  |          981 | Not assessed | Swagger total 721 + 154 + 106. TypeSpec unfiltered 1,422 includes extra body/type checks; its original-member subset is not established from admissibly bound rows. Potential local rows found, not imported. Zero captured suppressed recorded. |

Matching grouped totals do not imply individual diagnostics pair, and shared keys
do not establish operation-level, path-level, or API-version-level parity.

## One-sided cases

The recorded project sets have eight Swagger-only and 20 TypeSpec-only projects.
Those are population guards, not known numbers of one-sided property/check groups.

| Disposition                                                                  |     Swagger-only |    TypeSpec-only |
| ---------------------------------------------------------------------------- | ---------------: | ---------------: |
| **Swagger False positives**                                                  |                0 |                0 |
| **TypeSpec False Positives**                                                 |                0 |     Not assessed |
| **Functional issues - Swagger**                                              |     Not assessed |     Not assessed |
| **Functional issues - TypeSpec**                                             |     Not assessed |     Not assessed |
| **TypeSpec Improvements**                                                    |                0 |     Not assessed |
| **Needs investigation**                                                      |     Not assessed |     Not assessed |
| &nbsp;&nbsp;Effective-input and synthetic discriminator ownership decisions  |     Not assessed |     Not assessed |
| &nbsp;&nbsp;Leaf/parent correspondence and independent source validity       |     Not assessed |     Not assessed |
| **Outside comparison scope**                                                 |     Not assessed |     Not assessed |
| &nbsp;&nbsp;Client and removed-version declarations, unfiltered owner checks |     Not assessed |     Not assessed |
| **Total (unique observed cases)**                                            | **Not assessed** | **Not assessed** |

The latest record identifies four Swagger observations in the three
`PatchBodyParametersSchema`-only projects and eight in the five
`UnSupportedPatchProperties`-only projects. These are **raw subtotals**, not 12
confirmed functional cases. Read/Create-only fields are filtered by
`metadata.isPayloadProperty` before the TypeSpec checks. Whether the original
wire requirement must cover such fields remains an ARM/API-owner decision;
implementation intent is not approval.

An additional source-backed uncertainty is **46 reserved-field keys with
readOnly or non-Update mutability annotations adjacent to `$ref`**. Dropping those
annotations during reference resolution would change the original predicate.
The retained wire annotations are confirmed, but the applicable reference-sibling
contract and resolution policy need an ARM/Swagger-owner decision. Keep these
keys pending rather than count them as 46 missing TypeSpec checks or automatically
subtract them as false positives. [The predicate ledger](predicate-recount.json)
retains every group and both annotation-preserving and unresolved qualifications.

The retained [historical exact-route examples](https://github.com/msyyc/typespec-azure/blob/50e67cd1d5e4a85064822d4977e0257767aee3fc/migration-evidence/tasks/pr5294/scoped-assessment.md)
explain different mechanisms: source `= false`, `= 0`, `= ""` defaults are missed
by Swagger truthiness; one missing parent can become several missing leaves;
recursive references limit inspection; renamed/removed client inputs coexist in
an unprojected program. For example, old Workbench source uses
`@removed(Versions.v2026_09_01)` on `updateLegacy` with the full Workbench body,
while the selected operation uses optional `WorkbenchUpdate`. This is a
historical source/version exclusion, not a current linter false positive.

The 487-project consolidated run records MachineLearningServices
`identity.userAssignedIdentities` incompatibility, ProviderHub/Quota missing
bodies, MachineLearningServices/OffAzure non-object bodies and NetApp empty body.
Those checks have specific predicates and controls; none permits assigning all
1,422 current owner warnings to each production member.

## Function-level coverage

| Swagger behavior                                                        | TypeSpec outcome and limit                                                                                                                                                                                                                                                                                                                                                                                                                              |
| ----------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Required/default PATCH properties                                       | **Supported source predicate and controls.** TypeSpec tests effective request optionality and any defined default, including falsy/array values. Read/Create-only payload exclusions need a policy decision, not blanket equivalence.                                                                                                                                                                                                                   |
| Top-level identity exemption in PatchBodyParametersSchema               | **Scoped exemption.** Swagger skips the top-level identity subtree. TypeSpec disables required/default/visibility safety checks there while retaining separate layout/type checks; nested non-root identity fields are not a universal exemption.                                                                                                                                                                                                       |
| PATCH properties correspond to resource/response layout                 | **Partial.** Uses associated resource, readable 200/201 response or same-route GET fallback; reports missing leaves. Parent/leaf normalization, encoded names and unsupported unions/collections require exact correspondence.                                                                                                                                                                                                                          |
| Original id/name/type/location and writable provisioningState checks    | **Scoped source predicates.** `isImmutablePath` reserves only root id/name/type/location and `properties.provisioningState`. There is no dedicated systemData prohibition in this rule. Generic lifecycle immutability requires enabled safety traversal and an actual matched resource counterpart without Update visibility. Other reserved-property rules are not this measured member. [Exact production/staging predicates](predicate-scope.json). |
| Body shape and type compatibility                                       | **Extra source checks, not three-member totals.** Missing/non-object/empty body warnings require a recognized associated ARM resource PATCH. RFC 7396 null/type handling is not a complete JSON Schema constraint solver.                                                                                                                                                                                                                               |
| Staging whole-schema equality, format/bounds, Record object descendants | **Separately assessed/deferred.** Historical staging member retains 1,314 observations on 487 projects. [Azure/typespec-azure#6445](https://github.com/Azure/typespec-azure/issues/6445) is closed not planned; that status does not establish full original-rule equivalence.                                                                                                                                                                          |

## Notes

- **Count basis:** Saved-schema recovery confirms 623 safety-field plus 60 writable immutable-field groups. Another 46 immutable keys have reference-sibling exemptions requiring a decision; 98 safety occurrences (86 provisional keys) and layout findings remain pending. Exact route/check/field identity differs from 431 raw locations. Swagger bounds `683-981`; TypeSpec bounds `0-1422` because individual rows lack admissible producer/closure binding, not because no local rows exist. Zero is a lower bound, not zero observations. See [recount](report-recount.json).
- **TypeSpec impact and files:** `114 + 20 = 134` impacted TypeSpec projects; `114 + 8 = 122` Swagger projects, on the 490-project production population. [4,338 unique production snapshot `.tsp` files](report-recount.json), including captured client/back-compat inputs, excluding installed libraries/outside-snapshot imports. Separate historical staging snapshot count is 4,251 on 487 projects. Neither is complete compiler-input closure or a diagnostic-file count.
- **Percentage:** Not assessed. No complete cross-member normalization, current validity ledger or original-check TypeSpec raw slice.
- **Difference:** Supported valid-group bound `683 - 1422 .. 981 - 0 = -739 .. +981`; not an exact defect gap.
- **Raw difference:** Same-policy difference not assessed. The unfiltered bookkeeping difference is `981 - 1422 = -441 = +100 - 541`, with 392 equal project counts. Those opposing unfiltered excesses explain arithmetic only, not a complete semantic classification or original-check comparison.
- **Population scope:** Production baseline `swagger-arm-20261117-6eeeaa99`, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`, 490 successful programs. The separate staging supplement is on specs `2cd3c5dd6d00a5f53214fe594afd2aef3f44d3f9`, 487 projects; do not sum populations, missing observations or diagnostic totals.
- **Revisions and run policy:** Production candidate `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, compiler `1.18.1`, `frozen-reference`, source, target-only with exhaustive suppression capture. Historical consolidation/source/core identities remain in its own summary; matching rule bytes alone does not equate closures.
- **Measured predicate limit:** Both assessed production and staging sources have the same four reserved roots and `properties.provisioningState` path. A systemData-named property can be subject only to a separately satisfied generic lifecycle condition here; its name alone and another rule's policy supply no measured coverage. [Source-scope receipt](predicate-scope.json).
- **Validation:** Source/tests inspected; historical 138 cases and prior controls/reviews retained, not rerun. The bounded [named-cache audit](named-cache-audit.json) found 490 successful potential `run-7-presupp` rows. Its own immutable source/core/complete-payload binding is absent; another folder's `run-8` setup manifest cannot certify these outputs. No cache diagnostics imported or new capture. Member attribution/decisions remain incomplete; [Azure/typespec-azure#5875](https://github.com/Azure/typespec-azure/issues/5875) remains relevant, with no fixes or approvals.
- **Evidence:** [Latest manifest](https://github.com/msyyc/typespec-azure/blob/50e67cd1d5e4a85064822d4977e0257767aee3fc/migration-evidence/tasks/pr5294/runs/wave1-20261216/manifest.json), [historical scoped source/validity analysis](https://github.com/msyyc/typespec-azure/blob/50e67cd1d5e4a85064822d4977e0257767aee3fc/migration-evidence/tasks/pr5294/scoped-assessment.md), [487-project consolidation summary](https://github.com/msyyc/typespec-azure/blob/50e67cd1d5e4a85064822d4977e0257767aee3fc/migration-evidence/tasks/pr5294/runs/20261204-consolidated-4-rules/summary.json), and [canonical tests](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/test/rules/no-unsafe-patch-body-properties.test.ts). The older combined 2,289 Swagger figure mixes production/staging and is not a current production score.
