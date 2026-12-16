# GetCollectionOnlyHasValueAndNextLink migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/list-response-envelope` (`invalidEnvelope`) is assessed against Swagger linter [`GetCollectionOnlyHasValueAndNextLink`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/get-collection-only-has-value-and-next-link.md). Member of [list-response-envelope migration](../../migration.md).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed against baseline `swagger-arm-20261117-6eeeaa99` with exhaustive pre-suppression capture (`612` combined `list-response-envelope` diagnostics across all 3 mapped members; per-member TypeSpec total is not separated from shared envelope diagnostics).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |            436 |             612 |

**Assessed coverage:** **62 / 65 (95.4%)** raw project overlap (`3` Swagger-only projects). All `30` observations across the `3` Swagger-only projects are verified Swagger linter false positives (`28` `allOf` inheritance + `2` external sibling file), yielding **62 / 62 (100.0%)** project overlap on genuine ARM violations.

**Analysis:** `invalidEnvelope` avoids Swagger's `allOf` false positives by flattening inherited TypeSpec model properties. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Swagger counts reflect `GetCollectionOnlyHasValueAndNextLink` alone (`436`); the TypeSpec column shows the shared `list-response-envelope` total (`612`) because member-isolated counts are unassessed.

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [`DataProtection` (`15`) & `RecoveryServicesBackup` (`13`) `allOf` inheritance FPs](../../migration.md#3-why-diagnostic-counts-differ) | 28 | 0 | `BackupVaultResourceList extends DppResourceList` (`models.tsp:595, 1075`) and `BackupEngineBaseResourceList extends ResourceList` (`models.tsp:2854, 1913`) inherit `@nextLink nextLink?: string`. **Coverage status:** confirmed Swagger linter false positive. **Proposed action:** no code change recommended. |
| [`BatchPricingsAPI` external `pricings.json` FP](../../migration.md#3-why-diagnostic-counts-differ) | 2 | 0 | Referenced external sibling file via `@useRef("./pricings.json#/definitions/PricingProperties")` (`models.tsp:11`). **Coverage status:** external-file false positive. **Proposed action:** no code change recommended. |
| [Shared-rule & multi-file differences (`Network` + shared member diagnostics)](../../evidence-details.md) | 406 | 612 | Includes `Network` multi-file expansion and shared `list-response-envelope` diagnostics across all 3 mapped checks. **Coverage status:** covered (group-level attribution in umbrella report). **Proposed action:** no code change recommended. |

**Raw-count reconciliation:** **`436 - 612 = (28 - 0) + (2 - 0) + (406 - 612) = +28 + 2 - 206 = -176`** (see combined 3-member reconciliation in [umbrella report](../../migration.md#3-why-diagnostic-counts-differ)).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Collection GET `200` schema contains only `value` and `nextLink` | Covered | Flattens TypeSpec model inheritance cleanly (`62 / 62` genuine violating ARM projects covered). |
| Path-suffix exemptions (`/operations` vs. `/default`) | Minor boundary difference | `isCollectionPath` checks `endsWith("/default")` rather than `endsWith("default")` and does not exclude `/operations`. |

## NOTES

- **Inputs:** Shared 490/490 pre-suppression assessment on `216ccf8e69` / `6eeeaa99` — see [umbrella NOTES](../../migration.md#notes).
