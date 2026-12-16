# OperationIdNounVerb migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-client-generator-core/no-repeated-client-name` is assessed against Swagger linter [`OperationIdNounVerb`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/operation-id-noun-verb.md). Original migration linter PR: [Azure/typespec-azure#5955](https://github.com/Azure/typespec-azure/pull/5955).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed with zero compilation failures or exclusions against pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99`. Reported diagnostics are individual occurrences within the unprojected source comparison scope, with exhaustive pre-suppression capture across all 490 programs (`123` configured + `0` suppressed = `123`; `0` unmatched configured findings).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |            264 |             123 |

**Assessed coverage:** **34 / 34 (100.0%)** exact ARM project overlap (`0` Swagger-only projects; `3` TypeSpec-only projects; `483 / 490` exact 1:1 equal counts). Data Plane specs (`az-common.ts`) are unassessed in this ARM-only baseline.

**Analysis:** `143` of the `+141` net raw count difference comes from multi-file Swagger duplication in `Network` (`154` raw -> `11` file-independent vs. `11` TypeSpec), and all 6 remaining differing projects reflect expected TCGC client-name vs. emitted `operationId` semantics. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Both columns use the section 2 source scope and exhaustive pre-suppression policy. Grouped Swagger counts show **file-independent JSONPaths** (`raw / file-independent`).

| Difference (with evidence) | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [`Network` multi-file Swagger duplication](evidence-details.md) | 154 / 11 | 11 | Pure multi-file duplication across `19` Network Swagger files (`+143` raw excess); file-independent counts match `11` vs. `11`. **Coverage status:** covered. **Proposed action:** no code change recommended. |
| [AutoRest-only `@@clientLocation` & capitalization differences (`Vmss`, `Billing`, `resources`)](evidence-details.md) | 14 / 14 | 10 | `Vmss` (`5` vs. `3`, `+2` from AutoRest-only `@@clientLocation` relocation), `Billing` (`5` vs. `4`, `+1` case-sensitive capitalization), and `resources` (`4` vs. `3`, `+1`). **Coverage status:** intentional TCGC client-name semantics. **Proposed action:** retain current check. |
| [Explicit `@operationId` overrides & source-only ops (`FileShares`, `DesktopVirtualization`, `DocumentDB`)](evidence-details.md) | 0 / 0 | 6 | `FileShares` (`0` vs. `4`), `DesktopVirtualization` (`0` vs. `1`), and `DocumentDB` (`0` vs. `1`) override emitted `operationId` while retaining repeated TCGC client/method names. **Coverage status:** intentional TCGC client-name semantics. **Proposed action:** retain current check. |

**Raw-count reconciliation:** **`264 - 123 = (154 - 11) + (14 - 10) + (0 - 6) = +143 + 4 - 6 = +141`** (file-independent: `121 - 123 = -2`; Swagger-higher excess `+147`; TypeSpec-higher excess `6`; `483 / 490` equal; `0` unresolved residual; [evidence-details.md](evidence-details.md)).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Flag client methods repeating the parent client noun (trailing singular/plural `s` stripped, case-sensitive) | Covered | Matches `34 / 34` violating ARM projects, `45` unit tests, `7` installed packed-package controls, and `37` portable controls. |
| Honor common `@clientName` overrides and exempt root/unowned clients | Covered | Resolves `AllScopes` `@clientName` before `client.name` and skips `!client?.parent`. |
| Dynamic regex (`${noun}?`) vs. literal substring (`methodName.includes(noun)`) | Reviewed improvement | Avoids regex-metacharacter hazards while preserving singular/plural `s` stripping. |
| Data Plane specs (`OperationIdNounVerb` lives in `az-common.ts`) | Unassessed in ARM corpus | Corpus run covers `490 / 490` ARM specs only. |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `216ccf8e69` (rule identical on `origin/main` `38067df8fc`; core `c2b1bf6297`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`).
- **Counting evidence:** [evidence-details.md](evidence-details.md), [`runs/wave1-20261216/manifest.json`](runs/wave1-20261216/manifest.json).
- **Validation:** 490/490 projects assessed with exhaustive pre-suppression reconciliation (`0` unmatched); opt-in rule currently disabled by default in presets.
