# Migration report: OperationsApiResponseSchema

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [OperationsApiResponseSchema](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/packages/rulesets/src/spectral/functions/operations-api-schema.ts).
- **TypeSpec rules:** [use-standard-operations-response](https://github.com/Azure/typespec-azure/blob/d38fce3a4eba573615eaa2e78bb739c588a8f1f7/packages/typespec-azure-resource-manager/src/rules/use-standard-operations-response.ts), actual shape-violation subset only.
- **Implementation PR:**

Member of the completed [full-2 group](../../migration.md). This is not the
historical configured-run attribution.

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |                                  Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | ------------------------------------------: | -------------------------: | ---------------------------: |
|                             36 |                              36 | 100% (proposed observed shape-check recall) |                         36 |                           36 |

## Why diagnostic counts differ

Groups use actual project/version/GET endpoint and material result-body shape
check. The shared source rule's 50 identity-only findings are excluded from this
member slice, not declared false positives or silently dropped from the group.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                                                   |
| -------------------------------- | ------: | -------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |      36 |       36 | Exact source/selected named body and retained-schema missing-field relation; canonical library shape is independently verified.                               |
| Swagger False positives          |       2 |        - | Two scoped suffix endpoint groups outside tenant operations.                                                                                                  |
| TypeSpec False Positives         |       - |        0 | All 36 scoped source findings have actual matching material shape violations.                                                                                 |
| Functional issues                |       0 |        0 | No confirmed affected group in this observed slice; broader override and identity limits remain in the group.                                                 |
| TypeSpec Improvements            |       - |        0 | Identity-only findings are another check slice, not 50 shape improvements.                                                                                    |
| Grouped cases (all observations) |      38 |       36 | 36 shared tenant groups plus two scoped Swagger groups.                                                                                                       |
| Raw diagnostics                  |      38 |       36 | Member-attributed TypeSpec subset 36, versus unfiltered shared-rule 86; 50 identity-only warnings excluded here and retained in the reference/group evidence. |

Matching totals do not prove raw bijection or coverage outside these actual checks.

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

Advisor and Network's actual page items lack direct `isDataAction`. Their
project-interface warnings, library operations, selected bodies and exact
retained schemas are linked in the [source/case evidence](../../evidence-details.md).
All 36 relations retain distinct semantic Type IDs and source owners; one AST
location is never used as a Type identity.

## Function-level coverage

| Swagger behavior                                             | TypeSpec outcome and limit                                                                                                                                                                                                                                         |
| ------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Value/items and required item/display property presence      | **Observed 36-group coverage.** Original getProperty/allOf and truthiness branches are reproduced against retained bytes. Source/selected encoded-property shapes share the material missing field. This checks presence, not JSON required flags or scalar types. |
| Canonical model supplies correct shape                       | **Related enforcement, not a separate literal-field predicate.** The source rule requires Model name/namespace; the actual library model's shape is verified. Shape-valid custom bodies belong to the identity slice.                                              |
| Missing/empty 200, mixed unions and status ranges            | **Executed source controls; original selector limits separate.** Absent original schema selection is not automatically a shape diagnostic. Ambiguous body relationships are not matched.                                                                           |
| Canonical reference overrides or transformed-common payloads | **Broader limit retained.** Source kind/name/namespace alone does not inspect every emitted shape/reference mutation; no full functional parity or retirement is claimed.                                                                                          |

## Notes

- **Count basis:** 36 valid and matched shape groups; shared source warnings overlap the reference member and count once in the group.
- **TypeSpec impact and files:** 36 compiling projects have scoped observed configured or captured suppressed diagnostics; 36 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4342` is retained only as historical assessment provenance, not as an impacted-file count.
- **Percentage:** proposed observed shape-check recall `36 / (36 + 0) = 100%`; does not establish every authorable branch.
- **Difference:** valid groups `36 - 36 = 0`.
- **Raw difference:** `38 - 36 = +2`, the two scoped reports; unfiltered shared-rule 86 is not used as this member's denominator.
- **Population scope:** full-2 490/490 ARM programs, no TypeSpec/metadata failures; same source/selected-version and reference policy as the group.
- **Revisions and run policy:** exact d38/core c2/specs 6eee new target-only suppression capture; no retrospective configured-run seal.
- **Validation:** exact actual diagnostic/body/check subset and deterministic full-population matcher pass. Coordinator packet audit/publication, defaults, whole-PR CI and acceptance remain separate.
- **Evidence:** [complete ledger](../../full-2-case-ledger.json), [member matrix](../../assessment.md), [group](../../migration.md) and existing [Azure/typespec-azure#6207](https://github.com/Azure/typespec-azure/issues/6207).
