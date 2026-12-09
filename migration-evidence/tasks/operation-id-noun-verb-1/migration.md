# OperationIdNounVerb migration

## 1. Scope

- **TypeSpec linter:** `@azure-tools/typespec-client-generator-core/no-repeated-client-name`
- **Original Swagger linter:** [`OperationIdNounVerb`](https://github.com/Azure/azure-openapi-validator/blob/e1b8b207a196cf2fc288593efec22e6e38ab98d5/docs/operation-id-noun-verb.md)
- **Original migration linter PR:** [Azure/typespec-azure#5955](https://github.com/Azure/typespec-azure/pull/5955)

## 2. Coverage

Assessed across all **487 / 487** selected ARM TypeSpec projects in the pinned frozen Swagger baseline (`0` failed or unassessed projects; corpus default activation was not assessed in the `target-only` run, and independent installed controls verified nonactivation in recommended presets). Reported diagnostics are total individual findings across ARM source programs against saved latest-version Swagger (not version-projected or data-plane corpus parity).

| Count | Swagger linter | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics | 265 | 123 |

**Analysis:** **Assessed coverage:** Across 487 ARM projects, `@azure-tools/typespec-client-generator-core/no-repeated-client-name` covers **100.0% (35 / 35)** of Swagger-firing ARM projects (`0` Swagger-only projects, `2` TypeSpec-only projects, `481` equal-count projects). It enforces the approved common-SDK naming policy rather than raw serialized `operationId` parity: directional raw excesses are `+147` Swagger and `-5` TypeSpec (`152` absolute difference; conservative Swagger occurrence/file-independent keys `210` / `122` vs. `123` TypeSpec source keys). Full-corpus equivalent-defect normalization remains unassessed. See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

| Difference (with evidence) | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | Analysis |
| --- | --- | ---: | --- |
| Repeated saved Swagger observations in `Network` ([grouped evidence and attribution limits](evidence-details.md#network-reference-and-attribution-evidence)) | 154 / 11 | 11 | Grouped by exact `(route, verb)` targets. `154` raw Swagger observations occur across `11` route/verb targets (`+143` repeated saved observations; the `143` fallback attributions remain unavailable and are not treated as normalized defects). **Coverage status:** covered at all 11 route/verb targets; full-corpus deduplicated attribution unassessed. **Proposed action:** none. |
| Method casing introduced by Swagger serialization (`Billing`, `Resources`) ([Billing](evidence-details.md#gap-example-method-casing-introduced-by-serialization), [Resources](evidence-details.md#gap-example-resources-casing-and-explicit-route-bridges)) | 9 / 9 | 7 | `Billing` (`5 -> 4`, `+1`) and `Resources` (`4 -> 3`, `+1`, with 3 corresponding operations including two source-backed parameter-rename bridges) each have one common lowercase method capitalized only during OpenAPI serialization. **Coverage status:** intentionally outside common-SDK naming policy. **Proposed action:** no TypeSpec rule update required. |
| AutoRest-only operation group relocation in `Network/Vmss` ([ownership evidence](evidence-details.md#gap-example-autorest-only-operation-group-relocation)) | 5 / 5 | 3 | Two AutoRest-only relocations use shorter serialized operation groups than the actual immediate common-SDK subclient owners (`+2`). **Coverage status:** intentional common-SDK boundary. **Proposed action:** none. |
| Explicit `operationId` overrides hiding common-SDK repetition (`DesktopVirtualization`, `FileShares`) ([DesktopVirtualization](evidence-details.md#gap-example-explicit-operation-id-hides-a-common-sdk-repetition), [FileShares](evidence-details.md#same-cause-fileshares-explicit-operation-ids)) | 0 / 0 | 5 | `DesktopVirtualization` (`0 -> 1`, `-1`) and `FileShares` (`0 -> 4`, `-4`) use explicit serialized `operationId` overrides that hide repeated group nouns still present in the common-SDK client/method names. **Coverage status:** intentional common-SDK coverage. **Proposed action:** none (retain common-SDK check). |

**Signed reconciliation (`Swagger - TypeSpec`):** `265 - 123 = +142` = `+143` (`Network` repeated saved observations across 11 route/verb targets: `154 - 11`) `+ 2` (serialization casing in `Billing` `+1` and `Resources` `+1`) `+ 2` (AutoRest-only client relocation in `Network/Vmss`) `- 5` (explicit operation IDs hiding common-SDK repetition in `DesktopVirtualization` `-1` and `FileShares` `-4`) `+ 0` (unresolved).

## 4. Function-level coverage

| Behavior | Result | Analysis |
| --- | --- | --- |
| Group noun repeated in a common method, including singular/plural forms | Covered | Emits one warning per authored operation; verified across 35/35 Swagger-firing ARM projects and 45 focused tests. |
| Common `@clientName` overriding explicit `@client({name})` and actual immediate subclient ownership/relocation | Covered | Verified by focused tests and 7 installed packed-package naming controls (`1/0` controls passed). |
| Literal punctuation and full group names without regex or underscore parsing | Covered | Verified by unit tests without fragile serialized-ID splitting. |
| Distinct methods, case-sensitive near matches, empty normalized noun, root clients, unowned operations, and unrelated ancestor groups | Covered (exempt / compliant controls) | All compliant controls passed; verified across 450 compliant ARM projects. |
| ARM and data-plane standard operation templates, authored suppression, and recommended-preset nonactivation | Covered | Violating/compliant native controls, 5 compiled documentation controls, and 37 applicable portable controls passed (data-plane real-spec corpus parity remains unassessed). |
| Language-scoped names, explicit serialized `operationId` overrides, and AutoRest serialization casing | Intentionally outside common-SDK policy | Accounts for the 4 non-`Network` project differences above; no rule change recommended. |

## NOTES

- **Inputs:** Report-only format refresh reusing the verified 487-project [review-fix run](review-fix-20261106/receipt.json) at source [22035a9ee7fd23f35a23f962c687387786adfc6d](https://github.com/Azure/typespec-azure/commit/22035a9ee7fd23f35a23f962c687387786adfc6d) (`core` @ `f87a4e2d51c5cc0b3d995d4c7542578d55799804`, merged in [Azure/typespec-azure#5955](https://github.com/Azure/typespec-azure/pull/5955) with no subsequent rule-logic changes), `source` / `target-only` / `frozen-reference` policy. Scope covers ARM source programs against saved latest-version Swagger; version-projected and data-plane corpus parity are unassessed.
- **Counting evidence:** [evidence-details.md](evidence-details.md), [grouped-targets.md](grouped-targets.md), [counts.json](counts.json), [inputs.json](inputs.json), and [publication-cycle0-3.json](../../publications/operation-id-noun-verb-1/publication-cycle0-3.json). Corpus default activation was not assessed in the `target-only` run; independent installed controls verified recommended-preset nonactivation.
- **Validation:** Local review-fix validation passed (23-package build, 45 focused tests, 5 published-snippet controls, 7 packed-package controls, 37/37 applicable portable controls with 6 predeclared unrelated skips, affected-package lint/format/changesets; root lint lacked `vite/client` in unrelated playground). Historical validation and CI receipts: [validation.json](validation.json), [review-evidence.json](review-evidence.json), and ExternalIntegration run [41958140410](https://github.com/Azure/typespec-azure/actions/runs/41958140410) (394 unrelated ARM common-types v6 vs. v5 failures; none from `no-repeated-client-name`).
