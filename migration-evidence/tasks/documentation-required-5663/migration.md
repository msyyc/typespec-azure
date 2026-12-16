# Documentation quality and parameter description migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-core/documentation-required` is assessed against Swagger linters [`ParameterDescriptionRequired`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/parameter-description-required.md), [`DescriptionMustNotBeNodeName`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/description-must-not-be-node-name.md), and [`DescriptiveDescriptionRequired`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/descriptive-description-required.md). Original migration linter PR: [Azure/typespec-azure#5663](https://github.com/Azure/typespec-azure/pull/5663).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed with zero compilation failures or exclusions against pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99`. Reported diagnostics are individual occurrences across all three mapped Swagger members and all three `documentation-required` message families, with exhaustive pre-suppression capture across all 490 programs (`7,852` configured + `11,795` suppressed = `19,647`; `0` unmatched configured findings):
- `uninformative` (`DescriptionMustNotBeNodeName`): `8,355` (`7,852` configured + `503` suppressed across `149` projects) vs. `88,500` Swagger linter across `107` projects.
- `empty` (`DescriptiveDescriptionRequired`): `32` (`0` configured + `32` suppressed across `4` projects) vs. `0` Swagger linter.
- `default` (`ParameterDescriptionRequired` plus missing docs on models/operations/enums/unions): `11,260` (`0` configured + `11,260` suppressed: `2,788` `ModelProperty`, `6,745` `UnionVariant`, `976` `Model`, `370` `Union`, `325` `Operation`, `40` `EnumMember`, `16` `Enum`) vs. `0` Swagger linter (`$.parameters.*`).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |         88,500 |          19,647 |

**Assessed coverage:** **107 / 107 (100.0%)** Swagger project overlap across all 490 projects (`0` Swagger-only projects; `117` TypeSpec-only projects across all families; `270 / 490` equal). Per-member assessments are preserved in [ParameterDescriptionRequired](members/ParameterDescriptionRequired/migration.md), [DescriptionMustNotBeNodeName](members/DescriptionMustNotBeNodeName/migration.md), and [DescriptiveDescriptionRequired](members/DescriptiveDescriptionRequired/migration.md). Exact comparable-defect correspondence remains unassessed because Swagger occurrences expand across multi-file schemas and `ModelProperty` missing-doc findings combine operation parameters and model properties.

**Analysis:** `@azure-tools/typespec-azure-core/documentation-required` covers all three mapped checks, with unique-JSONPath inspection confirming that `SQL` (`65,199` raw -> `849` unique JSONPaths across `120` files) and `Network` (`17,221` raw -> `912` unique JSONPaths across `19` files vs. `936` TypeSpec diagnostics) drive `99.9%+` of the name-check raw excess. One known traversal limit (`require-docs.ts:261` returning after a discriminator property) was triaged and closed as `not planned` in [Azure/typespec-azure#6440](https://github.com/Azure/typespec-azure/issues/6440). See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Both columns use the section 2 three-member scope and exhaustive pre-suppression policy. Grouped Swagger counts in the first two rows show **unique JSONPaths** across emitted Swagger files (`raw / unique JSONPaths`) to separate multi-file repetition from distinct schema locations.

| Difference (with evidence) | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [`SQL` name checks: multi-file expansion](evidence-details.md#current-count-investigation) | 65,199 / 849 | 613 | **`76.8×` multi-file expansion** across `120` Swagger files (`65,199 / 849`). Remaining unique-path difference (`849` vs. `613`) reflects schema/enum expansion from single TypeSpec declarations (e.g., `ColumnDataType`: `3,774` Swagger vs. `34` TypeSpec). **Coverage status:** covered (multiplicity + unallocated unique-path residual). **Proposed action:** no code change recommended. |
| [`Network` name checks: multi-file expansion](evidence-details.md#current-count-investigation) | 17,221 / 912 | 936 | **`18.9×` multi-file expansion** across `19` Swagger files. On unique JSONPaths (`912`), the TypeSpec linter (`936`) flags more occurrences than the Swagger linter. **Coverage status:** covered. **Proposed action:** no code change recommended. |
| [All other `105` name-check projects](runs/native-20261118/per-project-counts.json) | 6,080 / — | 6,806 | Net `-726` from imported/common declarations, removed versions, client compatibility types, and authored/emitted naming differences. **Coverage status:** covered / source scope. **Proposed action:** retain current checks. |
| [Blank descriptions (`DescriptiveDescriptionRequired`)](members/DescriptiveDescriptionRequired/migration.md#3-why-diagnostic-counts-differ) | 0 / 0 | 32 | Spectral's truthy `@.description` selector skips empty `""` strings; the TypeSpec linter captures all `32` blank/whitespace docs (`0` configured + `32` suppressed). **Coverage status:** stricter TypeSpec check. **Proposed action:** retain blank checks. |
| [Missing documentation (`ParameterDescriptionRequired` + broader targets)](members/ParameterDescriptionRequired/migration.md#3-why-diagnostic-counts-differ) | 0 / 0 | 11,260 | Swagger linter inspects only top-level `$.parameters.*` (`0` hits); TypeSpec linter enforces docs on all operation parameters (`2,788` `ModelProperty` combined with model properties) plus `8,472` model/enum/union/operation declarations (`11,260` suppressed). **Coverage status:** broader TypeSpec scope. **Proposed action:** retain current checks. |

**Raw-count reconciliation:** **`88,500 - 19,647 = (65,199 - 613) + (17,221 - 936) + (6,080 - 6,806) + (0 - 32) + (0 - 11,260) = +64,586 + 16,285 - 726 - 32 - 11,260 = +68,853`** (Swagger-higher excess `+80,825`; TypeSpec-higher excess `11,972`; `270 / 490` equal; exact per-cause allocation within the `SQL` `849`-vs-`613` unique-path delta and `2,788` `ModelProperty` split remains unassessed; [evidence-details.md](evidence-details.md)).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Operation parameter missing or blank description (`ParameterDescriptionRequired`) | Covered | `require-docs.ts:224-230` checks every `operation.parameters.properties` entry for missing (`default`) and blank (`empty`) docs ([member note](members/ParameterDescriptionRequired/migration.md)). |
| Uninformative name-matching descriptions (`DescriptionMustNotBeNodeName`) | Covered | Matches normalization across scalars, properties, variants, enums, operations, models, and unions (`107 / 107` project overlap + canonical tests; [member note](members/DescriptionMustNotBeNodeName/migration.md)). |
| Blank / whitespace-only descriptions (`DescriptiveDescriptionRequired`) | Covered | Catches `doc.trim().length === 0` (`32` captured suppressed findings missed by Spectral; [member note](members/DescriptiveDescriptionRequired/migration.md)). |
| JSON `@encodedName` properties | Reviewed policy difference | Checks authored identifier / HTTP parameter name ([Controls](runs/native-20261118/documentation-control-results.json)). |
| Sibling properties after a discriminator property (`require-docs.ts:261`) | Deferred limitation | `isExcludedDiscriminator(...)` executes `return` instead of `continue`, skipping missing-doc checks on later siblings of discriminated models; triaged and closed as `not planned` in [Azure/typespec-azure#6440](https://github.com/Azure/typespec-azure/issues/6440) (`0` migration gap for PR `#5663`'s 3 rules; enabled by default with high CI churn). |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `216ccf8e69` (rule identical on `origin/main` `38067df8fc`; core `c2b1bf6297`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`).
- **Counting evidence:** [evidence-details.md](evidence-details.md), [ParameterDescriptionRequired](members/ParameterDescriptionRequired/migration.md), [DescriptionMustNotBeNodeName](members/DescriptionMustNotBeNodeName/migration.md), [DescriptiveDescriptionRequired](members/DescriptiveDescriptionRequired/migration.md), [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json), [`runs/batch-20261215/manifest.json`](runs/batch-20261215/manifest.json).
- **Validation:** 490/490 projects assessed with exhaustive pre-suppression reconciliation (`0` unmatched); rule enabled by default in `@azure-tools/typespec-azure-rulesets/resource-manager`.
- **Follow-ups:** Discriminator traversal follow-up [Azure/typespec-azure#6440](https://github.com/Azure/typespec-azure/issues/6440) closed as `not planned`.
