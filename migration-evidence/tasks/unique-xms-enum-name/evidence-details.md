# UniqueXmsEnumName migration — Supporting Evidence

## Frozen Run Provenance

| Field | Value |
| --- | --- |
| Task ID | `unique-xms-enum-name` |
| Swagger linter(s) | `UniqueXmsEnumName` |
| TypeSpec linter target(s) | `@azure-tools/typespec-client-generator-core/duplicate-client-name` |
| Candidate commit (`Azure/typespec-azure:main`) | `216ccf8e69c96faa956791399edc4fe648bd70d9` |
| Core submodule commit | `c2b1bf62972de761df5aefe4337d611dc5e25c34` |
| Frozen specs commit (`Azure/azure-rest-api-specs`) | `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc` |
| Specs preservation ref (`msyyc/azure-rest-api-specs`) | `evidence/shared-swagger-baseline-20261117-source` |
| Shared Swagger baseline ID | `swagger-arm-20261117-6eeeaa99` |
| Baseline discovery metadata commit | `2c35e1f6a7139768b03234983ad201d8fefa4d0b` |
| Baseline content identity | `7eebd1aed4f40d8305c29be3ecbf6b4ee4585db2f4b3b1b4fe5c800fac7583d8` |
| Baseline reuse policy | `frozen-reference` (Swagger reused without regeneration) |
| Execution mode | Single-pass `--batch-manifest`, `--scope source`, `--native-mode target-only`, `--capture-suppressed true` |
| Tooling branch / commit | `Azure/typespec-azure:feat/native-coverage-batch-evidence` (`9355a41850`) |
| Assessed projects | `490 / 490` (`0` unassessed, `0` compile failures) |

## Quantitative Summary (Suppression-Inclusive)

| Metric | Value |
| --- | ---: |
| Swagger raw diagnostics | 0 |
| Swagger file-independent JSON paths | 0 |
| TypeSpec configured diagnostics | 0 |
| TypeSpec captured suppressed diagnostics | 0 |
| TypeSpec suppression-inclusive total | 0 |
| Swagger affected projects | 0 |
| TypeSpec suppression-inclusive projects | 0 |
| Same-project overlap (suppression-inclusive) | 0 |
| Swagger-only projects | 0 |
| TypeSpec-only projects | 0 |
| Projects with equal raw counts | 490 / 490 |
| Sum of Swagger-higher project excesses | 0 |
| Sum of TypeSpec-higher project excesses | 0 |

## Detailed Causal Notes and Witnesses

- **Target classification:** `@azure-tools/typespec-client-generator-core/duplicate-client-name` is a TCGC `$lib.diagnostics` error (`severity: "error"`, non-suppressible), not a `$linter.rules` rule.
- **Invocation provenance across 490 projects:**
  - `compile` (project `main.tsp` directly/transitively imports TCGC): **464 projects** (`0` findings).
  - `explicit-onValidate` (worker invoked TCGC `validate.js` `$onValidate(program)`): **26 projects** (`0` findings).
- **Injected-package controls:** Verified positive capture of `duplicate-client-name` when `@clientName("dup")` collides on two members and clean evaluation via `explicit-onValidate` when `main.tsp` does not import TCGC (`packages/typespec-lintdiff/test/harness/native-coverage-worker.test.ts`).

## Top Project Differences

All 490 projects have equal counts (`0` Swagger vs `0` TypeSpec).

## Replay and Recovery

1. Recover the immutable shared Swagger baseline descriptor at `msyyc/azure-rest-api-specs` commit `2c35e1f6a7139768b03234983ad201d8fefa4d0b` (`.lintdiff-baselines/swagger-arm-20261117-6eeeaa99/baseline.json`) and fetch its checksummed release asset `swagger-arm-20261117-6eeeaa99.tar.gz` via `shared_baseline.py fetch`.
2. Check out `Azure/azure-rest-api-specs` at `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc` (or `msyyc/azure-rest-api-specs` ref `evidence/shared-swagger-baseline-20261117-source`).
3. Build and pack the 20-package official Azure (`0.74.0`) + core (`1.18.1`) closure from `Azure/typespec-azure` commit `216ccf8e69c96faa956791399edc4fe648bd70d9` (core `c2b1bf62972de761df5aefe4337d611dc5e25c34`).
4. Run `native-coverage.ts` from `packages/typespec-lintdiff` (on `feat/native-coverage-batch-evidence` at `9355a41850`) with `--baseline-run <verified-baseline> --baseline-policy frozen-reference --scope source --native-mode target-only --capture-suppressed true`.
5. Raw per-project counts and member observations are preserved in [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json).
