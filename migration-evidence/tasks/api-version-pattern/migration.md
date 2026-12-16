# APIVersionPattern migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/arm-resource-invalid-version-format` is assessed against Swagger linter [`APIVersionPattern`](https://github.com/Azure/azure-openapi-validator/blob/main/docs/api-version-pattern.md).

## 2. Coverage

All **490 / 490** frozen ARM projects were assessed with zero compilation failures or exclusions against pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99`. Reported diagnostics are individual occurrences within the unprojected source comparison scope, with exhaustive pre-suppression capture across all 490 programs (`0` configured + `0` suppressed TypeSpec diagnostics; `0` unmatched configured findings).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |              3 |               0 |

**Assessed coverage:** All **490 / 490** projects were evaluated (`487 / 490` equal at `0`; `3` Swagger-only projects; `0` TypeSpec-only projects). All 3 Swagger linter hits are external shared-file false positives (`common.json`, `info.version: "1.0"`), leaving `0` real ARM service violations in the frozen corpus. Because corpus recall on genuine violations is unassessed in the frozen baseline, recall and regex boundaries are verified directly through 8 executed synthetic controls in section 4.

**Analysis:** `@azure-tools/typespec-azure-resource-manager/arm-resource-invalid-version-format` rejects malformed version strings (`"1.0"`, `"v1"`) while intentionally allowing versioned suffixes (e.g., `-alpha.1`) and using a broader date regex than the Swagger linter (accepting out-of-range calendar dates and non-`20xx` years). See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Both columns use the section 2 source scope and exhaustive pre-suppression policy. No grouping is needed because all 3 Swagger findings are distinct per-project observations.

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [External `common.json` (`info.version: "1.0"`) false positives](evidence-details.md#detailed-causal-notes-and-witnesses) | 3 | 0 | All 3 Swagger linter findings (`Microsoft.Authorization/policy`, `Microsoft.Compute/Compute/Compute`, `Microsoft.SecurityInsights/SecurityInsights`) come from referenced external `common.json` files (`info.version: "1.0"`), not the services' own API versions. **Coverage status:** confirmed Swagger linter false positive. **Proposed action:** no TypeSpec linter change recommended. |

**Raw-count reconciliation:** **`3 - 0 = +3`** (`487 / 490` projects equal at `0`; Swagger-higher excess `+3`; TypeSpec-higher excess `0`; `0` unresolved residual; [evidence-details.md](evidence-details.md)).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Valid `YYYY-MM-DD` and `YYYY-MM-DD-preview` versions | Compliant | Executed synthetic controls (`2026-01-01`, `2026-01-01-preview`) emit `0` warnings on `@azure-tools/typespec-azure-resource-manager` (`216ccf8e69`). |
| Malformed version strings (`"1.0"`, `"v1"`, non-date) | Covered | Executed synthetic controls (`"1.0"`, `"v1"`) emit `arm-resource-invalid-version-format`. |
| Calendar date bounds (`01-12` month, `01-31` day) and `20xx` year | Narrower check in TypeSpec linter | Rule regex `/^[\d]{4}-[\d]{2}-[\d]{2}(-[\w]+(\.\d+)?)?$/` accepts controls `2026-13-45` and `1842-07-04` (`0` warnings), whereas Swagger linter regex rejects them; no code change recommended without reviewer direction. |
| Non-`-preview` suffixes (e.g., `-publicpreview`, `-alpha.1`) | Reviewed policy difference | Control `2026-01-01-publicpreview` emits `0` warnings; the TypeSpec linter explicitly allows versioned suffixes such as `-alpha.1`. |
| Unversioned ARM namespaces | Delegated to `require-versioned` | Control without `@versioned(...)` emits `0` warnings from this rule because it checks `getVersion(program, namespace)`; `@versioned` enforcement is owned by `@azure-tools/typespec-azure-core/require-versioned`. |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `216ccf8e69` (rule identical on `origin/main` `38067df8fc`; core `c2b1bf6297`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`).
- **Counting evidence:** [evidence-details.md](evidence-details.md), [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json), [`runs/batch-20261215/manifest.json`](runs/batch-20261215/manifest.json).
- **Validation:** 490/490 projects assessed with exhaustive pre-suppression reconciliation (`0` unmatched); rule enabled in `@azure-tools/typespec-azure-rulesets/resource-manager`; 8 synthetic controls executed directly against built package.
