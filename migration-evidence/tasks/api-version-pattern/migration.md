# APIVersionPattern migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/arm-resource-invalid-version-format` is assessed against Swagger linter [APIVersionPattern](https://github.com/Azure/azure-openapi-validator/blob/main/docs/api-version-pattern.md).

## 2. Coverage

The frozen ARM comparison assessed **490 / 490 projects** with **zero compilation failures or exclusions**, reusing the pinned shared Swagger baseline `swagger-arm-20261117-6eeeaa99` with pre-suppression capture (`0` unmatched configured findings).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |              3 |               0 |

**Assessed coverage:** All **490 / 490** projects were evaluated (`0` configured + `0` suppressed TypeSpec diagnostics). All 3 Swagger hits are **external shared-file false positives** (`specification/common-types/resource-management/common.json`, `info.version: "1.0"`) referenced by 3 specs, not service API versions (`0` genuine ARM service violations in the frozen corpus). Because real corpus violations are `0`, true-positive defect recall and regex boundaries are established directly by rule source inspection and 8 executed synthetic controls below.

## 3. Why diagnostic counts differ

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics | Analysis |
| --- | ---: | ---: | --- |
| [External `common.json` (`"info.version": "1.0"`) false positives](evidence-details.md#detailed-causal-notes-and-witnesses) | 3 | 0 | All 3 Swagger findings (`Microsoft.Authorization/policy`, `Microsoft.Compute/Compute/Compute`, `Microsoft.SecurityInsights/SecurityInsights`) originate from referenced shared `common.json` files (`info.version: "1.0"`), not the services' own API versions. No TypeSpec rule change needed. |

**Raw-count reconciliation:** **`3 - 0 = +3`** (`487 / 490` projects equal at `0`; `3` Swagger-only external-file FPs; `0` unresolved residual).

## 4. Function-level coverage

Verified against `arm-resource-invalid-version-format.ts` and 8 executed synthetic controls on `@azure-tools/typespec-azure-resource-manager` (`216ccf8e69`, identical to `origin/main` `38067df8fc`):

| Behavior | Result | Control / Source Evidence |
| --- | --- | --- |
| Valid `YYYY-MM-DD` and `YYYY-MM-DD-preview` versions | Compliant (`0` warnings) | Controls `2026-01-01` and `2026-01-01-preview` pass cleanly. |
| Malformed version strings (`"1.0"`, `"v1"`, non-date) | Covered (fires warning) | Controls `"1.0"` and `"v1"` both emit `arm-resource-invalid-version-format`. |
| Calendar date bounds (`01-12` month, `01-31` day) and `20xx` year | Narrower regex in TypeSpec | Rule regex `/^[\d]{4}-[\d]{2}-[\d]{2}(-[\w]+(\.\d+)?)?$/` accepts controls `2026-13-45` and `1842-07-04` (`0` warnings), whereas Swagger's `^(20\d{2})-(0[1-9]\|1[0-2])-((0[1-9])\|[12][0-9]\|3[01])(-(preview))?$` rejects them. |
| Non-`-preview` suffixes (e.g., `-publicpreview`, `-alpha.1`) | Intentional policy difference | Control `2026-01-01-publicpreview` passes (`0` warnings); TypeSpec intentionally permits versioned suffixes (`-alpha.1`), whereas Swagger allows only `-preview`. |
| Unversioned ARM namespaces | Delegated to `require-versioned` | Control without `@versioned(...)` produces `0` warnings from this rule because it iterates `getVersion(program, namespace)`; `@versioned` enforcement is owned by `@azure-tools/typespec-azure-core/require-versioned`. |

## NOTES

- **Inputs:** Candidate `Azure/typespec-azure` `216ccf8e69` (rule identical on `origin/main` `38067df8fc`; core `c2b1bf6297`, compiler `1.18.1`), frozen specs `6eeeaa99a3a7`, baseline `swagger-arm-20261117-6eeeaa99` (`frozen-reference`).
- **Ruleset status:** Enabled in `@azure-tools/typespec-azure-rulesets/resource-manager`.
- **Receipts:** [evidence-details.md](evidence-details.md), [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json), [`runs/batch-20261215/manifest.json`](runs/batch-20261215/manifest.json).
