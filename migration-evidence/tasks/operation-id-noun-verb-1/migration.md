# OperationIdNounVerb migration

## 1. Scope

- **TypeSpec linter:** `@azure-tools/typespec-client-generator-core/no-repeated-client-name`
- **Original Swagger linter:** [`OperationIdNounVerb`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/operation-id-noun-verb.md) (`az-common.ts:150-160`, ARM + Data Plane)
- **Original migration PR:** [Azure/typespec-azure#5955](https://github.com/Azure/typespec-azure/pull/5955)

## 2. Coverage

Refreshed across **490 / 490 frozen ARM projects** (`0` failures/exclusions) against pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99` with exhaustive pre-suppression capture (`123` configured + `0` suppressed = **`123`**; `0` unmatched configured findings).

| Count | Swagger linter (raw / file-indep) | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics | 264 / 121 | 123 |

**Assessed coverage:** **34 / 34 (100.0%)** exact ARM project overlap (`0` Swagger-only projects, `3` TypeSpec-only projects, `483 / 490` exact 1:1 equal counts). Every differing project (`7` projects total) is fully reconciled below.

## 3. Why diagnostic counts differ

| Difference (with evidence) | Swagger raw (file-indep) | TypeSpec | Analysis |
| --- | ---: | ---: | --- |
| [`Network` multi-file Swagger duplication](evidence-details.md) | 154 (`11`) | 11 | Pure multi-file duplication across `19` Network Swagger files (`+143` raw excess); file-independent counts match **11 vs. 11**. |
| [AutoRest-only `@@clientLocation` / capitalization differences (`Vmss`, `Billing`, `resources`)](evidence-details.md) | 14 (`14`) | 10 | Net `+4`: `Vmss` (`5` vs. `3`, `+2` from AutoRest-only `@@clientLocation` relocation), `Billing` (`5` vs. `4`, `+1` case-sensitive capitalization), and `resources` (`4` vs. `3`, `+1` capitalization/grouping). |
| [Explicit `@operationId` overrides & source-only operations (`FileShares`, `DesktopVirtualization`, `DocumentDB`)](evidence-details.md) | 0 (`0`) | 6 | Net `-6`: `FileShares` (`0` vs. `4`), `DesktopVirtualization` (`0` vs. `1`), and `DocumentDB` (`0` vs. `1`) — Swagger checks emitted `operationId` (overridden by `@operationId`), while TypeSpec checks TCGC client/method names. |

**Raw-count reconciliation:** **`264 - 123 = +143 + 4 - 6 = +141`** (file-independent: `121 - 123 = -2`; `+147` Swagger-higher excess, `-6` TypeSpec-higher excess, `483 / 490` equal, `0` unresolved residual).

## 4. Function-level coverage

| Behavior | Result | Analysis |
| --- | --- | --- |
| Flag client methods repeating the parent client noun (singular/plural trailing `s` stripped, case-sensitive) | Covered (`no-repeated-client-name`) | Matches `34 / 34` violating ARM projects + `45` unit tests + `7` installed packed-package controls and `37` portable controls. |
| Honor common `@clientName` overrides and exempt root/unowned clients | Covered | Resolves `AllScopes` `@clientName` before `client.name` and skips `!client?.parent`. |
| Dynamic regex (`${noun}?`) vs. literal substring (`methodName.includes(noun)`) | Intentional TypeSpec improvement | Avoids regex-metacharacter edge cases while preserving singular/plural `s` stripping. |
| Data Plane specs (`OperationIdNounVerb` is in `az-common.ts`) | **ARM-only assessed here** | Corpus run covers `490 / 490` ARM specs; Data Plane specs are not corpus-assessed in this baseline. |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `216ccf8e69` (rule identical on `origin/main` `38067df8fc`; core `c2b1bf6297`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`).
- **Ruleset status:** Opt-in rule (`@azure-tools/typespec-client-generator-core/no-repeated-client-name`); currently disabled by default in presets.
- **Receipts:** [evidence-details.md](evidence-details.md), [`runs/wave1-20261216/manifest.json`](runs/wave1-20261216/manifest.json).
