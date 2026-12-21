# AvoidAdditionalProperties migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/arm-no-record` is assessed against Swagger linter [`AvoidAdditionalProperties`](https://github.com/Azure/azure-openapi-validator/blob/55717c46eebaa1e25b403510c9f131f3aaa395e9/packages/rulesets/src/spectral/az-arm.ts#L304-L321).

## 2. Coverage

All 490 selected ARM projects have successful worker receipts, with zero worker failures or unmatched configured diagnostics. **The final manifest completed on December 18, 2026; post-verification passed.** The scorecard counts individual diagnostics within the original Swagger check's policy; the TypeSpec linter's full comparable subset is unassessed, not zero.

| Count | Swagger linter | TypeSpec linter |
| --- | ---: | --- |
| Reported diagnostics | 1,535 | Unassessed |

**Assessed coverage:** Every one of the 275 Swagger-affected projects has a TypeSpec rule-ID finding, but that is not same-check coverage: BatchPricings' sole finding is unrelated. There are 99 TypeSpec-only projects. No comparable-defect percentage is asserted.

**Analysis:** Exhaustive worker capture contains 131 configured plus 1,833 suppressed findings. The [inclusion/exclusion ledger](evidence-data/scoped-accounting.json) confirms 62 original-check findings in investigated groups, excludes three unrelated findings, and leaves 1,899 unassessed. The repaired shapes have executed controls and real-source witnesses; external-schema checks and full original-policy attribution are not established by project overlap. No unmatched finding is excluded merely because Swagger did not report it.

See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Both columns retain captured suppressed findings for the same check. Counts are individual diagnostics, not equivalent defects; shared source locations do not merge distinct warnings. [Grouped evidence](evidence-details.md#differing-project-groups) preserves the complete opposing differences and unfiltered observations.

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | --- | --- |
| [SQL repeated input occurrences](evidence-details.md#multi-file-attribution-limit) | 341 | Unassessed | 330 occurrences use input-fallback attribution; exact source multiplicity remains unassessed. Preserve the residual, not an inferred normalization. |
| [Network repeated input occurrences](evidence-details.md#multi-file-attribution-limit) | 94 | Unassessed | 83 occurrences use input-fallback attribution. File-independent locations do not prove actionable identity. |
| [DeviceRegistry update/copy multiplicity](evidence-details.md#deviceregistry) | 31 | 26 | Twenty-one dictionary sites plus ten Swagger update occurrences versus 21 source sites plus five copied-source warnings. Two unrelated findings are excluded, not erased from the ledger. No additional missing authored dictionary check was found. |
| [SecurityInsights selector collision](evidence-details.md#selector-collision) | 35 | 33 | Two literal `additionalProperties` fields also make the Swagger selector hit their containing maps. Do not duplicate the TypeSpec check to reproduce this selector artifact. |
| [HCP PATCH multiplicity](evidence-details.md#patch-multiplicity) | 4 | 2 | Two authored dictionaries appear in both normal and Update schemas; source diagnostics are preserved rather than doubled. |
| [BatchPricings external schema](evidence-details.md#external-reference) | 2 | 0 | Both findings concern an external dictionary behind an empty `@useRef` placeholder. No corresponding authored dictionary check is demonstrated; do not credit the unrelated warning. |
| [Remaining targets and source scope](evidence-details.md#source-scope-and-unattributed-findings) | 1,028 | Unassessed | Includes the confirmed Chaos resource-body repair. Full source/version and immediate-key-policy attribution remains unassessed; this is not an approved policy retirement. |

**Raw-count reconciliation:** The investigated groups, including matching Chaos, contain `73 - 62 = +11`. If `U` is the original-policy subset of the remaining 1,899 captured findings, the complete difference is `1,535 - (62 + U) = +11 + (1,462 - U)`. `U` is unassessed: no balancing category or unfiltered total is substituted. [Configured-count arithmetic](evidence-details.md#unfiltered-count-accounting) is retained separately.

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Direct, spread, nullable, nested and array-wrapped dictionaries | Covered in controls and captured examples | [Actual authored source/schema examples](evidence-details.md#repaired-dictionary-shapes) distinguish the repair from ordinary-object controls. |
| Generic sources and library-located resource `properties` | Covered in controls; captured resource-body witnesses | [Narrow source traversal and fallback](evidence-details.md#resource-properties-fallback) retain named owners, independent targets and ordinary defined-resource controls. |
| Ordinary models named `Record`, object arrays/unions, library-managed tags and identity | Compliant controls passed | [Test mapping](evidence-details.md#validation-and-test-mapping) verifies type identity and avoids blanket authored-name exemptions. |
| Swagger exact-name exceptions and selector collisions | Different policy/selector behavior | [Immediate-key evidence](evidence-details.md#immediate-name-exemption) excludes only the immediate node, not its complete subtree; no blanket Swagger-equivalence claim follows. |
| External `@useRef`-only dictionary and remaining original-policy attribution | Unassessed or absent authored counterpart | [External-reference](evidence-details.md#external-reference) and [source-scope](evidence-details.md#source-scope-and-unattributed-findings) evidence preserve the limit; acceptance and policy decisions remain with reviewers. |

## NOTES

- **Inputs:** Assessed source [`5afcb971e768`](https://github.com/Azure/typespec-azure/commit/5afcb971e768ad8e5fc5dd5e4b91530a73412fa2) matches the tested tree. [Published E1](https://github.com/msyyc/typespec-azure/blob/9add5707a63e55630509e05a5be53f6a03413d7d/migration-evidence/tasks/avoid-additional-properties/migration.md) preserves the completed-run assessment; [source/artifact identities](evidence-details.md#assessed-inputs-and-history) and frozen Swagger are unchanged.
- **Counting evidence:** [original-observation archive index](evidence-data/swagger-member-observations.json), [full source-target archive index](evidence-data/source-excerpts.json), [scope ledger](evidence-data/scoped-accounting.json) and [complete differing-project audit](evidence-data/differing-projects.md). No location summary replaces raw diagnostics.
- **Validation:** C1 was fully run and [freshly recovered](runs/full-native-002/recovery.json); [A round 1](https://github.com/Azure/typespec-azure/pull/6460#pullrequestreview-6434109146) recommends changes, with three [mapped comments](runs/full-native-002/review-A-round1.json) awaiting local fixer assessment—not declared valid or fixed. Applicable A/B and consumer gates remain incomplete. A future changed source requires fresh coverage, not relabeled C1 observations.
- **Follow-up:** [Azure/typespec-azure#6460](https://github.com/Azure/typespec-azure/pull/6460) repairs the existing rule on the user-required `release/december-2026` base; no merge or consumer outcome is credited here.
