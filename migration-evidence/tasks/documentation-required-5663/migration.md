# Documentation quality and parameter description migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-core/documentation-required` is assessed against [ParameterDescriptionRequired](https://github.com/Azure/azure-openapi-validator/blob/main/docs/parameter-description-required.md), [DescriptionMustNotBeNodeName](https://github.com/Azure/azure-openapi-validator/blob/main/docs/description-must-not-be-node-name.md), and [DescriptiveDescriptionRequired](https://github.com/Azure/azure-openapi-validator/blob/main/docs/descriptive-description-required.md). Original migration PR for quality checks: [Azure/typespec-azure#5663](https://github.com/Azure/typespec-azure/pull/5663).

## 2. Coverage

Assessed **490 / 490 frozen ARM projects** (`0` failures/exclusions) against shared Swagger baseline `swagger-arm-20261117-6eeeaa99` with exhaustive pre-suppression capture (`7,852` configured + `11,795` suppressed = **`19,647`**; `0` unmatched configured findings):

| Count | Swagger linter | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics (all 3 families) | 88,500 | 19,647 |

- **Name-check (`uninformative` -> `DescriptionMustNotBeNodeName`):** **8,355** TypeSpec (`7,852` configured + `503` suppressed across `149` projects) vs. **88,500** Swagger across `107` projects (**107 / 107** Swagger project overlap; `0` Swagger-only projects).
- **Blank-check (`empty` -> `DescriptiveDescriptionRequired`):** **32** TypeSpec (`0` configured + `32` suppressed across `4` projects) vs. **0** Swagger.
- **Missing-doc (`default` -> `ParameterDescriptionRequired` + broader targets):** **11,260** TypeSpec (`0` configured + `11,260` suppressed: `2,788` `ModelProperty`, `6,745` `UnionVariant`, `976` `Model`, `370` `Union`, `325` `Operation`, `40` `EnumMember`, `16` `Enum`) vs. **0** Swagger (`$.parameters.*`).

Per-member assessments: [ParameterDescriptionRequired](members/ParameterDescriptionRequired/migration.md), [DescriptionMustNotBeNodeName](members/DescriptionMustNotBeNodeName/migration.md), [DescriptiveDescriptionRequired](members/DescriptiveDescriptionRequired/migration.md).

## 3. Why diagnostic counts differ

| Difference (with evidence) | Swagger raw (unique JSONPaths) | TypeSpec | Analysis |
| --- | ---: | ---: | --- |
| [`SQL` name checks: multi-file expansion](evidence-details.md#current-count-investigation) | 65,199 (`849` unique across `120` files) | 613 | **`76.8×` Swagger multi-file duplication** across `120` Swagger files (`65,199 / 849`). Remaining unique-path delta (`849` vs. `613`) reflects Swagger schema/enum expansion vs. single TypeSpec source declarations (e.g., `ColumnDataType`: `3,774` SW vs. `34` TS). |
| [`Network` name checks: multi-file expansion](evidence-details.md#current-count-investigation) | 17,221 (`912` unique across `19` files) | 936 | **`18.9×` Swagger multi-file duplication** across `19` Swagger files. On unique JSONPaths (`912`), TypeSpec (`936`) actually catches **more** findings than Swagger (`+24`). |
| [All other `105` name-check projects](runs/native-20261118/per-project-counts.json) | 6,080 | 6,806 | Net `-726`: imported/common declarations, removed versions, client compatibility types, and authored-vs-emitted naming differences. |
| [Blank descriptions (`DescriptiveDescriptionRequired`)](members/DescriptiveDescriptionRequired/migration.md#3-why-diagnostic-counts-differ) | 0 | 32 | Spectral's truthy `@.description` selector skips empty `""` strings; TypeSpec catches all `32` blank/whitespace docs (`0` configured + `32` suppressed). |
| [Missing documentation (`ParameterDescriptionRequired` + broader targets)](members/ParameterDescriptionRequired/migration.md#3-why-diagnostic-counts-differ) | 0 | 11,260 | Swagger inspects only top-level `$.parameters.*` (`0` hits); TypeSpec enforces docs on all operation parameters and model/enum/union declarations (`11,260` suppressed). |

**Raw-count reconciliation:** **`88,500 - 19,647 = (65,199 - 613) + (17,221 - 936) + (6,080 - 6,806) + (0 - 32) + (0 - 11,260) = +68,853`** (Swagger-higher excess `80,825`; TypeSpec-higher excess `11,972`; `270 / 490` equal). Name-check only: `88,500 - 8,355 = +80,145`, of which `99.9%+` of the `SQL`+`Network` raw excess (`80,871`) is directly explained by multi-file Swagger duplication (`82,420` raw -> `1,761` unique JSONPaths vs. `1,549` TypeSpec).

## 4. Function-level coverage

| Behavior | Result | Analysis |
| --- | --- | --- |
| Operation parameter missing or blank description (`ParameterDescriptionRequired`) | Covered (`default` + `empty`) | `require-docs.ts:224-230` checks every `operation.parameters.properties` entry; strictly broader than Swagger's `$.parameters.*`. |
| Uninformative name-matching descriptions (`DescriptionMustNotBeNodeName`) | Covered (`uninformative`) | Matches normalization across scalars, properties, variants, enums, operations, models, and unions (`107 / 107` project overlap + canonical tests). |
| Blank / whitespace-only descriptions (`DescriptiveDescriptionRequired`) | Covered (`empty`) | Catches `doc.trim().length === 0` (`32` corpus findings missed by Spectral's truthy selector). |
| JSON `@encodedName` properties | Reviewed policy difference | Checks authored identifier / HTTP param name (`Controls`: [documentation-control-results.json](runs/native-20261118/documentation-control-results.json)). |
| Discriminated model siblings after discriminator property (`require-docs.ts:261`) | **Known accepted boundary** | `isExcludedDiscriminator(...)` executes `return` instead of `continue`, skipping missing-doc checks on later sibling properties of discriminated models. Triaged and closed as `not planned` in [Azure/typespec-azure#6440](https://github.com/Azure/typespec-azure/issues/6440) (`0` migration gap for PR `#5663`'s 3 rules; enabled by default with high specs-CI churn). |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `216ccf8e69` (rule identical on `origin/main` `38067df8fc`; core `c2b1bf6297`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`).
- **Ruleset status:** Enabled by default in `@azure-tools/typespec-azure-rulesets/resource-manager`.
- **Receipts:** [evidence-details.md](evidence-details.md), [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json), [`runs/batch-20261215/manifest.json`](runs/batch-20261215/manifest.json).
