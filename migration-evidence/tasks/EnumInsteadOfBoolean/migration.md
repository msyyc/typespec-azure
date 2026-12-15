# EnumInsteadOfBoolean migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-core/no-boolean` is assessed against Swagger linter rule [`EnumInsteadOfBoolean`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/enum-instead-of-boolean.md).
Original migration linter PR: [Azure/typespec-azure#5265](https://github.com/Azure/typespec-azure/pull/5265).

## 2. Coverage

Assessed across all **487 / 487** frozen production ARM projects (`0` failed or unassessed projects; rule disabled by default in `@azure-tools/typespec-azure-rulesets/resource-manager`, explicitly enabled for analysis). Reported diagnostics are individual occurrences in source mode with authored suppressions retained; exhaustive pre-suppression capture was not run (no default-enabled `#suppress` impact). An additional latest-version emitted-API alignment view (`4,680` of `4,823` raw TypeSpec diagnostics, excluding `143` removed/unemitted source declarations) is preserved in [evidence-details.md](evidence-details.md#real-service-cardinality-and-projection-examples).

| Count | Swagger linter | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics | 8,338 | 4,823 |

**Analysis:** **Assessed coverage:** `@azure-tools/typespec-azure-core/no-boolean` covers ordinary `boolean` model properties, parameters, and direct bodies, matching **312 / 313 (99.68%)** Swagger-firing ARM projects (`1` Swagger-only project: `BatchPricingsAPI` with `2` opaque external JSON boolean fields; `0` TypeSpec-only projects). Project overlap is not defect correspondence: `4,069` of `8,338` Swagger linter events lack source-document attribution, so exact matched-defect coverage remains **unassessed**. A targeted six-representation stress audit shows **5 missing Boolean representations** (`true` literal, nullable `boolean | null`, derived Boolean scalar, `boolean[]` array element, and `Record<boolean>` dictionary value), including verified real-service misses in `MachineLearningServices` (`Docker.privileged?: boolean | null`) and `Purview` (`BatchFeatureStatus.features?: Record<boolean>`). See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Swagger linter raw counts (`8,338`) and TypeSpec linter raw source counts (`4,823`) use different counting domains, and `4,069` Swagger events lack source-document attribution. Consequently, full per-cause allocation of the `+3,515` net difference remains partially unresolved; verified per-project directional excesses are `+4,037` Swagger-higher and `-522` TypeSpec-higher (raw source) / `-379` TypeSpec-higher (latest-version aligned `4,680`). Both columns retain section 2's inclusion and suppression policy.

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | ---: | --- |
| [Reference traversal multiplying Swagger observations (e.g., `SQL`)](evidence-details.md#gap-example-reference-traversal-multiplies-validator-observations) | 2,224 (SQL witness) | 157 (SQL witness) | Shared referenced definitions are re-traversed across Swagger inputs (`+2,067` in SQL alone; `4,069` Swagger events corpus-wide lack originating-file attribution). **Coverage status:** core `boolean` checks covered; exact corpus-wide duplication partition unassessed. **Proposed action:** preserve raw observations; do not duplicate source warnings. |
| [Distinct TypeSpec semantic targets sharing locations (e.g., `Billing`)](evidence-details.md#gap-example-the-largest-native-higher-outlier-has-distinct-semantic-targets) | 75 (Billing witness) | 145 (Billing witness) | Independent traversal confirms `145` distinct TypeSpec property targets in `Billing` (`-70`). **Coverage status:** covered (distinct semantic targets). **Proposed action:** none. |
| [Opaque external Swagger JSON boundary (`BatchPricingsAPI`)](evidence-details.md#gap-example-an-opaque-external-swagger-model-has-no-native-property) | 2 | 0 | Boolean field exists only in referenced external JSON, not authored TypeSpec (`+2`, sole Swagger-only project). **Coverage status:** outside TypeSpec source boundary. **Proposed action:** retain Swagger validation for external JSON. |
| [Five missing Boolean representations (real-service witnesses: `MachineLearningServices`, `Purview`)](evidence-details.md#gap-example-a-real-nullable-boolean-is-missed) | >= 2 (witnessed; corpus total unmeasured) | 0 | `boolean | null` (`Docker.privileged`), `Record<boolean>` (`BatchFeatureStatus.features`), `boolean[]`, derived Boolean scalars, and Boolean literals compile and emit `"type": "boolean"` without triggering `no-boolean`. **Coverage status:** missing behavior. **Proposed action:** extend `no-boolean` to cover these five representations (or obtain explicit policy-narrowing approval); see [required rule changes](evidence-details.md#required-typespec-rule-changes). |
| [Unemitted / removed older-version TypeSpec declarations (e.g., `Advisor`)](evidence-details.md#gap-example-an-older-version-boolean-is-not-emitted) | 0 | 143 (raw minus aligned: `4,823 - 4,680`) | Older API-version declarations absent from latest emitted Swagger account for `-143` raw TypeSpec diagnostics (`Advisor`: `3 -> 2` aligned vs. `2` Swagger). **Coverage status:** expected source vs. latest-version scope difference. **Proposed action:** none. |

**Raw-count reconciliation:** `8,338 - 4,823 = +3,515 = (+2,067 SQL witness) + (+2 BatchPricingsAPI external JSON) + (-70 Billing witness) + (-143 unemitted older-version source declarations) + (+1,659 unresolved net residual across remaining projects where 4,069 Swagger events lack source-document attribution and five missing Boolean corner-case frequencies are unmeasured)`. Complete 487-project counts are preserved in [project-counts.csv](runs/full-4/audit/project-counts.csv).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Standard `boolean` model properties, path/query parameters, request bodies, and response bodies | Covered | Verified by 5 canonical unit tests, compiled controls ([results.json](controls/results.json)), and 312 / 313 Swagger-firing projects ([semantic evidence](evidence-details.md#semantic-and-activation-evidence)). |
| Compliant string-union control & Delete-only visibility exclusion | Compliant | Accepted by both linters; Delete-only property omitted from GET output excluded from aligned findings ([controls](controls/results.json)). |
| Boolean literal (`true`), nullable (`boolean | null`), derived Boolean scalar, array item (`boolean[]`), and dictionary value (`Record<boolean>`) | Missing coverage (5 representations) | All 5 compile and emit OpenAPI `boolean` schemas; Swagger flags all 5 while `no-boolean` reports 0 ([Boolean literal](evidence-details.md#gap-example-boolean-literal), [nullable](evidence-details.md#gap-example-nullable-boolean), [derived scalar](evidence-details.md#gap-example-derived-boolean-scalar), [array](evidence-details.md#gap-example-array-item), [dictionary](evidence-details.md#gap-example-dictionary-value); real-service witnesses in `MachineLearningServices` and `Purview`). |
| Opaque external referenced Swagger JSON models | Outside TypeSpec source boundary | `BatchPricingsAPI` (`2` Swagger findings); retain Swagger validation for external JSON ([witness](evidence-details.md#gap-example-an-opaque-external-swagger-model-has-no-native-property)). |

## NOTES

- **Inputs:** Report-only rewrite reusing verified 487-project observations for `@azure-tools/typespec-azure-core/no-boolean` (merged in [Azure/typespec-azure#5265](https://github.com/Azure/typespec-azure/pull/5265), rule unchanged on `main`). [Frozen inputs and policies](evidence-details.md#mapping-and-frozen-inputs), [preserved specs source](evidence-details.md#preserved-specs-source).
- **Counting evidence:** [Full coverage report](runs/full-4/coverage.md), [all 487 project counts](runs/full-4/audit/project-counts.csv), [code-backed gap examples](evidence-details.md#real-service-cardinality-and-projection-examples). `4,069` Swagger events lack source-document attribution; exact matched-defect totals remain unassessed.
- **Validation:** Canonical unit tests and 6-shape compiled controls recorded in [controls/results.json](controls/results.json) and [publication.json](publication.json). Local baseline reuse and download-only reanalysis replay are verified; full fresh-machine CLI regeneration remains unverified ([reproduction](evidence-details.md#reproduce-the-recorded-comparison)).
