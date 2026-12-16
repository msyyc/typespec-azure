# XmsPageableForListCalls migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/list-response-envelope` (`missingList`, `pagingMetadata`) is assessed against Swagger linter [`XmsPageableForListCalls`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/xms-pageable-for-list-calls.md). Member of [list-response-envelope migration](../../migration.md).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed against baseline `swagger-arm-20261117-6eeeaa99` with exhaustive pre-suppression capture (`612` combined `list-response-envelope` diagnostics across all 3 mapped members).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |            461 |             612 |

**Assessed coverage:** **76 / 77 (98.7%)** raw project overlap (`1` Swagger-only project: `BatchPricingsAPI`, `2` external-file hits), yielding **76 / 76 (100.0%)** project overlap on genuine ARM violations.

**Analysis:** `missingList` and `pagingMetadata` cover all real `XmsPageableForListCalls` projects and additionally catch client-scope collection GETs missing `@list`. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Swagger counts reflect `XmsPageableForListCalls` alone (`461`); the TypeSpec column shows the shared `list-response-envelope` total (`612`).

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [`BatchPricingsAPI` external `pricings.json` FP](../../migration.md#3-why-diagnostic-counts-differ) | 2 | 0 | External sibling file referenced via `@useRef("./pricings.json#/definitions/PricingProperties")` (`models.tsp:11`). **Coverage status:** external-file false positive. **Proposed action:** no code change recommended. |
| [Shared-rule & multi-file differences (`Network` + client-scope GETs + other members)](../../evidence-details.md) | 459 | 612 | Includes `Network` multi-file expansion, client-scope GETs (`Search/client.tsp:167, 404, 534, 595`), and shared diagnostics across the 3 mapped checks. **Coverage status:** covered (group-level attribution in umbrella report). **Proposed action:** no code change recommended. |

**Raw-count reconciliation:** **`461 - 612 = (2 - 0) + (459 - 612) = +2 - 153 = -151`** (see combined 3-member reconciliation in [umbrella report](../../migration.md#3-why-diagnostic-counts-differ)).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Collection GET operations declare `@list` / `x-ms-pageable` and paging metadata | Covered | Matches `76 / 76` genuine violating ARM projects; catches unemitted client-scope collection GETs as well. |

## NOTES

- **Inputs:** Shared 490/490 pre-suppression assessment on `216ccf8e69` / `6eeeaa99` — see [umbrella NOTES](../../migration.md#notes).
