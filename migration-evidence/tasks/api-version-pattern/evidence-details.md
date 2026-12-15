# APIVersionPattern migration — Supporting Evidence

## Frozen Run Provenance

| Field | Value |
| --- | --- |
| Task ID | `api-version-pattern` |
| Swagger linter(s) | `APIVersionPattern` |
| TypeSpec linter target(s) | `@azure-tools/typespec-azure-resource-manager/arm-resource-invalid-version-format` |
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
| Swagger raw diagnostics | 3 |
| Swagger file-independent JSON paths | 3 |
| TypeSpec configured diagnostics | 0 |
| TypeSpec captured suppressed diagnostics | 0 |
| TypeSpec suppression-inclusive total | 0 |
| Swagger affected projects | 3 |
| TypeSpec suppression-inclusive projects | 0 |
| Same-project overlap (suppression-inclusive) | 0 |
| Swagger-only projects | 3 |
| TypeSpec-only projects | 0 |
| Projects with equal raw counts | 487 / 490 |
| Sum of Swagger-higher project excesses | 3 |
| Sum of TypeSpec-higher project excesses | 0 |

## Detailed Causal Notes and Witnesses

- **Exact cause of all 3 Swagger-only findings:**
  - `Microsoft.Compute/Compute/Compute`: emitted `ComputeRP.json` has `"version": "2026-04-01"` (line 5), while external `$ref` `../../common-types/v1/common.json` has `"version": "1.0"` at **line 6, columns 15–20**, matching the validator's recorded range (`line: 6, start.column: 15, end.column: 20`) with `sourceAttribution: "input-fallback"`.
  - `Microsoft.Compute/Compute/ComputeDisk`: emitted `DiskRP.json` has `"version": "2026-03-02"`; same referenced `common-types/v1/common.json` triggers `"1.0"` at line 6, columns 15–20.
  - `Microsoft.Compute/Compute/ComputeGallery`: emitted `GalleryRP.json` has `"version": "2026-03-03"`; same referenced `common-types/v1/common.json` triggers `"1.0"` at line 6, columns 15–20.

## Top Project Differences

| Project | Swagger raw | Swagger paths | TypeSpec configured | TypeSpec suppressed | TypeSpec total | Swagger - TypeSpec |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `specification/compute/resource-manager/Microsoft.Compute/Compute/Compute` | 1 | 1 | 0 | 0 | 0 | +1 |
| `specification/compute/resource-manager/Microsoft.Compute/Compute/ComputeDisk` | 1 | 1 | 0 | 0 | 0 | +1 |
| `specification/compute/resource-manager/Microsoft.Compute/Compute/ComputeGallery` | 1 | 1 | 0 | 0 | 0 | +1 |

## Replay and Recovery

1. Recover the immutable shared Swagger baseline descriptor at `msyyc/azure-rest-api-specs` commit `2c35e1f6a7139768b03234983ad201d8fefa4d0b` (`.lintdiff-baselines/swagger-arm-20261117-6eeeaa99/baseline.json`) and fetch its checksummed release asset `swagger-arm-20261117-6eeeaa99.tar.gz` via `shared_baseline.py fetch`.
2. Check out `Azure/azure-rest-api-specs` at `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc` (or `msyyc/azure-rest-api-specs` ref `evidence/shared-swagger-baseline-20261117-source`).
3. Build and pack the 20-package official Azure (`0.74.0`) + core (`1.18.1`) closure from `Azure/typespec-azure` commit `216ccf8e69c96faa956791399edc4fe648bd70d9` (core `c2b1bf62972de761df5aefe4337d611dc5e25c34`).
4. Run `native-coverage.ts` from `packages/typespec-lintdiff` (on `feat/native-coverage-batch-evidence` at `9355a41850`) with `--baseline-run <verified-baseline> --baseline-policy frozen-reference --scope source --native-mode target-only --capture-suppressed true`.
5. Raw per-project counts and member observations are preserved in [`runs/batch-20261215/coverage.json`](runs/batch-20261215/coverage.json).
