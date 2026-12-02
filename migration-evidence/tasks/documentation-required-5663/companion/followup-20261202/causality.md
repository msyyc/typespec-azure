# Public suppression follow-up: December 2

Draft proposal: [Azure/azure-rest-api-specs#48628](https://github.com/Azure/azure-rest-api-specs/pull/48628), source `9c0a8892d3ffb252440c0c04696ce3930da0164f`. This is a new, six-target follow-up after [Azure/azure-rest-api-specs#48090](https://github.com/Azure/azure-rest-api-specs/pull/48090) merged, not a refresh of its history or a corpus rerun.

## CI evidence and source identities

[External Integration run 46793539882, job 143161806326](https://github.com/Azure/typespec-azure/actions/runs/46793539882/job/143161806326) tested linter head `2d1bb1e6ffbf2e47a5f4abeb49cfd8dad6729ea1` with core `d27e499be722442be9a5b5332b11cb99324b924c`. It completed with **608 projects passing, 3 failing, and six documentation-required diagnostic occurrences**. Those six occurrences map one-to-one to six authored targets in three files; no unresolved targets or other diagnostics are included.

The workflow checks out public `typespec-next` but does not log its exact commit. The independently fetched proposal base is `a8128eaedf4d7f92f8ecf64a223b9aec86a99fc5`, the merged suppression PR. This is not asserted to be the exact CI-tested consumer commit. Each diagnostic location, authored name and direct documentation was independently reconciled against that base. [Machine-readable attribution](attribution.json) retains the log hash, log-line references, raw occurrences, failed project folders, source hashes and inspection receipts.

## Why these are new applicable targets

| Project          | Source target                                        | Direct description               | Added suppressions |
| ---------------- | ---------------------------------------------------- | -------------------------------- | -----------------: |
| IoTOperations    | `Versions.2026-12-01-preview`                        | `2026-12-01-preview`             |                  1 |
| InferenceService | `EmbeddingImageFormat.Jpeg`, `.Png`, `.Gif`, `.Webp` | `JPEG.`, `PNG.`, `GIF.`, `WebP.` |                  4 |
| CloudHealth      | `Equal` union variant                                | `Equal.`                         |                  1 |

These are the newly introduced `uninformative` reporting path of `documentation-required`, not missing-documentation or blank-description checks. Comparing the tested head's rule with its merged-main parent `cf756ca677252454b62dd2c58b664fe278b08021` establishes that the name-quality reporting path is introduced by the linter PR. The old missing-doc path does not report these direct nonempty descriptions. The current predicate trims, removes periods and lowercases: all six authored names equal their descriptions after normalization. The enum-member and union-variant callbacks report these targets directly, including the version enum member. No inferred HTTP or multipart name is involved, and no existing direct/ancestor suppression covers these targets.

The InferenceService format variants and CloudHealth source were not present in the original public proposal population. IoTOperations replaced its previously annotated preview version upstream; conflict resolution removed the obsolete target without extrapolating its suppression onto the replacement. This completed CI run now supplies direct evidence for that replacement.

The exact tested integration runner's `packages/tsp-integration/src/package-manager.ts` adds `--warn-as-error`, explaining the errors shown in CI for a warning-severity rule. The log identifies failed project folders and precise source targets, but does not independently identify a failing main/client entrypoint; no such entrypoint is guessed.

## Proposed edits and inspection limits

Add only this directive at each of the six diagnosed members/variants:

```tsp
#suppress "@azure-tools/typespec-azure-core/documentation-required" "FIXME: Replace this name-only description with meaningful documentation."
```

The reason deliberately marks documentation debt, not a backward-compatibility exemption. Existing docs, declarations, names, API versions, baseline suppressions, dependencies, lockfiles, emitted Swagger and workflow settings remain unchanged.

Complete source/diff inspection confirms exactly six added annotation lines, zero deleted lines and exactly three changed files. Reconstructing the patch from the pinned base and six source-confirmed AST insertion points reproduces the edited source. Syntax-only AST inspection reports no parse diagnostics and attaches every directive to its expected target. This is not compilation or emitted-output equivalence.

**No local consumer compilation, build, tests, lint, formatting, dependency setup, integration or emission was run. No CI was dispatched, rerun or awaited.** This draft does not claim green CI or merge readiness. Normal publication-triggered checks may run independently.

Directive reference: <https://typespec.io/docs/language-basics/directives/#suppress>.
