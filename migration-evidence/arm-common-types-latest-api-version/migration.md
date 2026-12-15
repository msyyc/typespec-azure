# LatestVersionOfCommonTypesMustBeUsed migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/arm-common-types-version` is assessed against Swagger linter rule [`LatestVersionOfCommonTypesMustBeUsed`](https://github.com/Azure/azure-openapi-validator/blob/405e6f094fa8280e05af23327845f6202a8edc65/docs/latest-version-of-common-types-must-be-used.md).
Original migration linter PR: [Azure/typespec-azure#5271](https://github.com/Azure/typespec-azure/pull/5271) (**latest-version requirement subsequently reverted in [Azure/typespec-azure#6000](https://github.com/Azure/typespec-azure/pull/6000)**).

## 2. Coverage

Assessed across all **490 / 490** frozen ARM TypeSpec projects in the shared Swagger baseline (`swagger-arm-20261117-6eeeaa99`; `0` failed or unassessed projects; rule enabled in `@azure-tools/typespec-azure-rulesets/resource-manager`).
Reported diagnostics are individual source-mode occurrences with **exhaustive pre-suppression capture across all 490 compiled programs**: **`66,020` raw Swagger linter diagnostics (`42,286` file-independent across `396` projects)** versus **`7` TypeSpec linter diagnostics (`6` configured + `1` captured suppressed across `7` projects)**.

| Count | Swagger linter | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics | 66,020 | 7 |

**Analysis:** **Assessed coverage:** At current `Azure/typespec-azure:main` (`216ccf8e69c96faa956791399edc4fe648bd70d9`), **latest common-types version enforcement is NOT active**: PR [#6000](https://github.com/Azure/typespec-azure/pull/6000) (*"Revert latest ARM common-types version requirement"*, merged 2026-11-06) reverted the latest-version check introduced by PR [#5271](https://github.com/Azure/typespec-azure/pull/5271). Consequently, `arm-common-types-version` currently checks only whether `@armCommonTypesVersion` is **specified** (`7` diagnostics across `7` projects: `6` configured + `1` suppressed) and misses **`389` Swagger-only projects** (`66,020` raw / `42,286` file-independent Swagger observations referencing older common-types versions such as `v5` vs. `v6`). See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Grouped Swagger counts below use file-independent `(project, rule, JSON path)` keys. Both columns retain section 2's inclusion and exhaustive pre-suppression policy.

| Difference (with evidence) | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | analysis |
| --- | --- | ---: | --- |
| Multi-file Swagger emission of outdated common-types `$ref`s (primarily `Network` `23,619 -> 2,432` and `SQL` `4,837 -> 2,307`) ([details](evidence-details.md#top-differing-projects)) | 23,734 (duplicate component) / 0 | 0 | Outdated common-types `$ref` warnings repeat across emitted Swagger files (`+23,734`). **Coverage status:** emission multiplicity on missing latest-version check. **Proposed action:** none independent of latest-version check restoration. |
| Latest common-types version check reverted on `main` by PR [#6000](https://github.com/Azure/typespec-azure/pull/6000) ([details](evidence-details.md#top-differing-projects)) | 42,286 (file-indep) / 42,286 | 7 | Current `arm-common-types-version` only requires `@armCommonTypesVersion` to be present (`7` findings across `7` projects) and no longer flags older common-types versions (`389` Swagger-only projects, `+42,279` net beyond the `7` missing-decorator findings). **Coverage status:** **missing / reverted** on `main`. **Proposed action:** requires explicit maintainer policy decision on whether/how to re-introduce latest common-types version enforcement after [#6000](https://github.com/Azure/typespec-azure/pull/6000). |

**Raw-count reconciliation:** `66,020 - 7 = +66,013 = (+23,734 multi-file Swagger duplicates: 66,020 - 42,286) + (+42,279 file-independent Swagger findings beyond 7 missing-decorator TypeSpec diagnostics after PR #6000 revert) + 0` (unresolved).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Require `@armCommonTypesVersion` to be specified on ARM version enums / service namespaces | Covered | Emits `7` diagnostics (`6` configured + `1` suppressed) across `7` projects and unit tests in `arm-common-types-version.test.ts`. |
| Require the latest ARM common-types version (e.g., reject `v5` when `v6` is latest) | **Missing (reverted by [#6000](https://github.com/Azure/typespec-azure/pull/6000))** | Originally added in [#5271](https://github.com/Azure/typespec-azure/pull/5271) and reverted in [#6000](https://github.com/Azure/typespec-azure/pull/6000); `389` ARM projects with outdated common-types references are currently not flagged by TypeSpec. |

## NOTES

- **Inputs:** Fresh 490-project pre-suppression run at `Azure/typespec-azure` `main` @ `216ccf8e69c96faa956791399edc4fe648bd70d9` (`core` @ `c2b1bf62972de761df5aefe4337d611dc5e25c34`, post-[#6000](https://github.com/Azure/typespec-azure/pull/6000) revert of [#5271](https://github.com/Azure/typespec-azure/pull/5271)), shared Swagger baseline `swagger-arm-20261117-6eeeaa99` (`msyyc/azure-rest-api-specs` `evidence/shared-swagger-baseline` @ `2c35e1f6a7139768b03234983ad201d8fefa4d0b`, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`), `--baseline-policy frozen-reference`, `target-only` + pre-suppression observer.
- **Counting evidence:** [evidence-details.md](evidence-details.md), [coverage.md](runs/run-20261215-presupp/coverage.md), [coverage.json](runs/run-20261215-presupp/coverage.json), [manifest.json](runs/run-20261215-presupp/manifest.json). Historical pre-revert artifacts remain retained in this directory (`assessment.json`, `differences.md`, `controls.md`).
- **Validation:** 490/490 frozen ARM projects compiled with 0 failures in [manifest.json](runs/run-20261215-presupp/manifest.json); PR [#6000](https://github.com/Azure/typespec-azure/pull/6000) merged cleanly on `main`.
