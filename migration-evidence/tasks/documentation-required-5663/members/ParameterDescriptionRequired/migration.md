# ParameterDescriptionRequired member assessment

## 1. Scope

Member rule [ParameterDescriptionRequired](https://github.com/Azure/azure-openapi-validator/blob/main/docs/parameter-description-required.md) mapped to `@azure-tools/typespec-azure-core/documentation-required` (shared M:1 group with [DescriptionMustNotBeNodeName](../DescriptionMustNotBeNodeName/migration.md) and [DescriptiveDescriptionRequired](../DescriptiveDescriptionRequired/migration.md); see [main report](../../migration.md)).

## 2. Coverage

Assessed across **490 / 490 frozen ARM projects** (`0` failures) against shared Swagger baseline `swagger-arm-20261117-6eeeaa99` on canonical `main` (`216ccf8e69`).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |              0 |          11,292 |

TypeSpec counts above include the two `documentation-required` families that enforce parameter description presence and non-emptiness: **11,260** `default` missing-documentation diagnostics (`0` configured + `11,260` suppressed, including **2,788** `ModelProperty` diagnostics covering both operation parameters and model properties) plus **32** `empty` whitespace/blank diagnostics (`0` configured + `32` suppressed). The **8,355** `uninformative` (repeated-name) diagnostics are excluded here and attributed to `DescriptionMustNotBeNodeName`.

**Assessed coverage:** All 490/490 projects were evaluated. Swagger `ParameterDescriptionRequired` reports **0** diagnostics across all 490 projects because its Spectral selector (`given: ["$.parameters.*"]`) checks only top-level global reusable parameters, which AutoRest emits with descriptions from ARM common types. TypeSpec's `documentation-required` checks every operation parameter (`operation.parameters.properties`) for both missing (`default`) and empty/whitespace (`empty`) documentation, in addition to model properties, operations, models, enums, and unions.

**Analysis:** Because Swagger has zero positive corpus observations on `$.parameters.*`, positive defect coverage for missing/blank parameter descriptions is established by `require-docs.ts` source inspection and canonical unit tests (`require-docs.test.ts`), while pre-suppression capture confirms the rule actively runs across the entire 490-project corpus. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

| Difference (with evidence)                                                                                                      | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis                                                                                                                                                                                                                                     |
| ------------------------------------------------------------------------------------------------------------------------------- | ------------------: | --------------------------------------: | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Broader TypeSpec missing-doc targets (`default`: `2,788` `ModelProperty` + `8,472` non-property)](../../runs/batch-20261215/coverage.json) |                   0 |                                  11,260 | Swagger `ParameterDescriptionRequired` inspects only top-level `$.parameters.*` (`0` hits), while TypeSpec `documentation-required` inspects operation parameters, model properties (`2,788` combined `ModelProperty` findings), operations (`325`), models (`976`), enums (`16`/`40`), and unions (`370`/`6,745`). All 11,260 are suppressed in source. |
| [Empty/whitespace descriptions (`empty` family)](../DescriptiveDescriptionRequired/migration.md#3-why-diagnostic-counts-differ) |                   0 |                                      32 | Captures empty/whitespace `@doc("")` declarations across 4 projects (all suppressed); Swagger's `descriptiveDescriptionRequired` on `$.parameters.*` produced `0` hits.                                                                     |

**Raw-count reconciliation:** **`0 - 11,292 = (0 - 11,260) + (0 - 32) = -11,292`**. Exact operation-parameter-only vs model-property-only split within the `2,788` `missing:ModelProperty` findings is unassessed because both emit the same `The ModelProperty named '...'` message template.

## 4. Function-level coverage

| Behavior                                                                         | Result                            | analysis                                                                                                                                                                                             |
| -------------------------------------------------------------------------------- | --------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Operation parameter missing `@doc` / `/** */` comment                            | Covered (`default` message)       | `require-docs.ts` loops over `operation.parameters.properties.values()` and reports `default` when `getDoc(program, param) === undefined` ([source](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-core/src/rules/require-docs.ts)). |
| Operation parameter with empty or whitespace-only description (`@doc("")`)       | Covered (`empty` message)         | `modelProperty` listener runs `checkDocumentation`, reporting `empty` when `doc.trim().length === 0`.                                                                                                |
| Global reusable `$.parameters.*` vs inline operation parameters                  | Broader in TypeSpec (intentional) | Swagger checks only `$.parameters.*`; TypeSpec checks all non-template operation parameters regardless of whether AutoRest hoists them to global `$.parameters`.                                     |
| Production positive-corpus recall on Swagger `$.parameters.*`                    | Unassessed (`0` Swagger hits)     | Zero emitted ARM specs in the 490-project baseline violate `ParameterDescriptionRequired`.                                                                                                           |

## NOTES

- **Inputs:** Shared batch run at canonical `main` `216ccf8e69`, core `c2b1bf6297`, specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`). See [main report](../../migration.md) and [`runs/batch-20261215/coverage.json`](../../runs/batch-20261215/coverage.json).
