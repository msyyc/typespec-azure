# Runtime-binding control contexts

## Portable publication controls

The four tests in `test_resolution_bindings.cjs` use the adjacent,
SHA-256-pinned `runtime-binding-fixture.json`. The fixture contains retained
15-package/65-binding provenance. It is data, not a new live-runtime result.
The tests create synthetic package modules in a uniquely owned directory under
the working directory, exercise the published `resolution_bindings.mjs`, and remove only that
owned directory afterward. Short fixture paths avoid Windows `mkdtemp` limits.
They do not load the TypeSpec compiler or generate
Swagger.

Use Nodev26.5.0. The eight source-function controls additionally require the
existing `typescript` tooling package. From the TypeSpec Azure tooling repository
root, with its normal dependencies available, run the two explicit files:

```powershell
mise exec -- node --test `
  <publication-rule-directory>\coverage-controls.cjs `
  <publication-rule-directory>\test_resolution_bindings.cjs
```

Do not use a broad glob to run archival references or other contexts. The command
runs eight source-function controls plus four portable resolver guards. It needs
no `replay-1` directory, original package store, or source-library alias.
Alternatively, an owned publication-layout root can contain its own `package.json`
and one `node_modules\typescript` alias to an already installed tooling package.
Do not junction an entire shared `node_modules` tree.

`QUERY_RUNTIME_BINDING_FIXTURE` can explicitly select an identical copy of the
retained fixture. A missing fixture, different bytes, invalid kind, missing
packages, or incorrect binding count fails; none is silently skipped.

The portable guards cover innermost nested package resolution, divergent physical
copies, normal ENOENT probing, and synthetic JavaScript canonical identity while
checking the retained version/hash data. A portable pass does not claim that the
original live runtime has been executed again.

## Retained original live validation

The previously executed four live tests remain separately archived as
`original-live-binding-controls.cjs.reference`. The fixture records the original
live test source hash, the original runtime-binding receipt hash and the accepted
32-control receipt hash. Those results belong to the original verified
compiler/HTTP1.19.0, ARM0.75.1, Nodev26.5.0 capture, not the portable synthetic run.

An optional future live repeat requires an explicitly provided, already verified
original replay root. It is not part of publication-layout validation:

1. Use a new owned directory. Copy the archival reference into it as a `.cjs` file.
2. Copy the unchanged `resolution_bindings.mjs` beside that file.
3. Place or alias the explicitly supplied original replay root as
   `replay-1` beside the file. Verify `binding-4\runtime-bindings.json` against the
   retained receipt hash, the original15 package archives/2,925 payload files and
   the original source/JavaScript dependency bindings.
4. Run only that explicit archival `.cjs` file with Nodev26.5.0.

The archival test deliberately fails if its original fixture/store is missing.
Do not substitute synthetic package modules, current1.18.1 libraries, or a
portable pass for that historical live validation. No live repeat or additional
native/corpus execution was performed for this reproducibility correction.
