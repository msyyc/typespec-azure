# AvoidAdditionalProperties migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/arm-no-record` is assessed against Swagger linter [`AvoidAdditionalProperties`](https://github.com/Azure/azure-openapi-validator/blob/55717c46eebaa1e25b403510c9f131f3aaa395e9/packages/rulesets/src/spectral/az-arm.ts#L304-L321).

## 2. Coverage

Fresh `full-native-003` assessed all 490 frozen ARM projects with zero worker failures or unmatched configured diagnostics. Its manifest completed on December 21, 2026. Individual diagnostics are counted within the original Swagger check's policy; the TypeSpec linter's full comparable subset remains unassessed.

| Count | Swagger linter | TypeSpec linter |
| --- | ---: | --- |
| Reported diagnostics | 1,535 | Unassessed |

**Assessed coverage:** All 275 Swagger-affected projects have a TypeSpec rule-ID finding, but BatchPricings' unrelated warning demonstrates why this is not same-check coverage. The 99 TypeSpec-only projects remain in the evidence; no comparable-defect percentage is asserted.

**Analysis:** Exhaustive capture contains 131 configured plus 1,833 suppressed findings. The [scope ledger](evidence-data-003/scoped-accounting.json) retains 62 included, three excluded and 1,899 unassessed findings. [Exact 002→003 comparison](evidence-data-003/comparison-002-to-003.json) found no project-level diagnostic multiset, ordering, target-coordinate, message, capture or multiplicity changes. This independently executed run is not relabeled C1 data. Two additional semantic regressions require controls despite unchanged corpus observations.

See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Both columns retain captured suppressed findings for the same check. Distinct warnings sharing source locations are not merged. [Grouped evidence](evidence-details.md#differing-project-groups) preserves the complete opposing differences and inclusion limits.

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | --- | --- |
| [SQL repeated input occurrences](evidence-details.md#multi-file-attribution-limit) | 341 | Unassessed | 330 input-fallback occurrences do not establish exact source multiplicity; preserve the unresolved comparison. |
| [Network repeated input occurrences](evidence-details.md#multi-file-attribution-limit) | 94 | Unassessed | 83 input-fallback occurrences; file-independent paths are not actionable identities. |
| [DeviceRegistry update/copy multiplicity](evidence-details.md#deviceregistry) | 31 | 26 | 21 dictionary sites plus ten Swagger Update occurrences versus 21 source sites plus five distinct copied-source warnings. Two unrelated warnings remain excluded, not erased. |
| [SecurityInsights selector collision](evidence-details.md#selector-collision) | 35 | 33 | Two literal additionalProperties fields also select their containing maps. Do not duplicate source warnings to reproduce selector artifacts. |
| [HCP PATCH multiplicity](evidence-details.md#patch-multiplicity) | 4 | 2 | Two authored operator dictionaries appear in both normal and Update schemas. |
| [BatchPricings external schema](evidence-details.md#external-reference) | 2 | 0 | An empty external-schema placeholder supplies no authored dictionary check; its unrelated warning is not credited. |
| [Remaining source/policy targets](evidence-details.md#source-scope-and-unattributed-findings) | 1,028 | Unassessed | Includes the confirmed Chaos resource-body check. Exact source/version/policy attribution remains unassessed, not approved retirement. |

**Raw-count reconciliation:** Investigated groups including matching Chaos give `73 - 62 = +11`. If `U` is the original-policy subset of the remaining 1,899 findings, the complete difference is `1,535 - (62 + U) = +11 + (1,462 - U)`. `U` remains unassessed; no balancing bucket is invented. [Unfiltered arithmetic](evidence-details.md#unfiltered-count-accounting) separately retains `+387 - 816 = -429`.

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Direct, spread, nullable, nested and array-wrapped dictionaries | Covered in executed controls and captured examples | [Actual source/schema witnesses](evidence-details.md#repaired-dictionary-shapes) remain applicable by exact diagnostic/source identity comparison. |
| Spread-only generic inheritance chain | Covered in the new discriminating regression/control | [Two semantic repairs](evidence-details.md#c2-semantic-regressions) verify base-model traversal and one authored owner warning, not a corpus-derived prevalence claim. |
| Anonymous copy of a named dictionary | Covered in the new ownership regression/control | [Owner-preserving evidence](evidence-details.md#c2-semantic-regressions) avoids duplicate copy warnings while preserving direct anonymous dictionaries. |
| Resource-template dictionary body; ordinary models named Record; library-managed tags/identity | Violating and compliant controls passed | [Validation mapping](evidence-details.md#validation-and-test-mapping) retains narrow fallback and compliant shapes. |
| Swagger immediate-key exemptions, selector artifacts and external-only schemas | Different policy or unassessed authored counterpart | [Policy evidence](evidence-details.md#immediate-name-exemption) and [external references](evidence-details.md#external-reference) prevent blanket equivalence or retirement claims. |

## NOTES

- **Inputs:** Actual C2 [`5c78ca491d81`](https://github.com/Azure/typespec-azure/commit/5c78ca491d810a3fbefbcd8e4fc43b76031c82a4) is assessed by independently executed003, preserved at [E3](https://github.com/msyyc/typespec-azure/blob/654ddae6f8bd8fb915ef291ffb60763ac656385b/migration-evidence/tasks/avoid-additional-properties/migration.md). [Provenance and C1 history](evidence-details.md#assessed-inputs-and-history) retain the frozen baseline, source/tree/payload and prior immutable assessment.
- **Counting evidence:** [Original-observation archive index](evidence-data-003/swagger-member-observations.json), [full source-target archive index](evidence-data-003/source-excerpts.json), [scope ledger](evidence-data-003/scoped-accounting.json) and [002→003 applicability proof](evidence-data-003/comparison-002-to-003.json). Shared locations never replace raw occurrences.
- **Validation:** [003 checks](evidence-details.md#validation-and-test-mapping) passed; [fresh saved-evidence recovery](runs/full-native-003/recovery.json) now has direct records and first exact cleanup. The [failed administrative wrapper](runs/full-native-003/administrative-reconciliation.json) remains failed, not rerun. [A remains procedurally paused4/3](evidence-data-003/review-audit-003.json), not clean; B and consumer outcomes remain incomplete.
- **Follow-up:** [Azure/azure-rest-api-specs#49184](https://github.com/Azure/azure-rest-api-specs/pull/49184) is a verified draft annotation-only proposal; [public C2 causality](consumer-evidence/public-c2/causality.md) is separate from frozen counts. No local consumer validation or green-CI claim. [Azure/typespec-azure#6460](https://github.com/Azure/typespec-azure/pull/6460) retains its release base. Private acquisition was limited before candidate build; no usable diagnostics or proposal.
