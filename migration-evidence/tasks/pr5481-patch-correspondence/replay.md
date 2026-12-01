# Verification and replay

## Current evidence

The assessed source is
[`56f741591963f549cd37ec557372d47fb1ad73a8`](https://github.com/Azure/typespec-azure/commit/56f741591963f549cd37ec557372d47fb1ad73a8).
Read [migration.md](migration.md), the
[current assessment](resource-20261201/assessment.md),
[complete differences](resource-20261201/differences.md) and
[exact execution metadata](resource-20261201/task.json) together.

The final CLI exited **0**: **487 successful projects**, **210 configured
warnings**, **185 configured in-scope findings**, and **25 excluded existing
tags/object-body warnings**. A separate bounded actual registered execution
captures one suppressed Quota body finding. The reader-facing observed total
is therefore **186**, including that captured finding in the **two-project
suppression-inspection subset**, not exhaustive corpus suppression coverage.
Original configured arrays are unchanged.

The [manifest](resource-20261201/coverage-full/manifest.json) records the exact
source and execution times. The
[exclusive owner receipt](resource-20261201/provenance/corpus-owner-receipt.json)
includes preparation as well as execution. Baseline verification/copying did
not regenerate Swagger. The sealed baseline and staging supplement were reused.

## Verify saved observations

From this task directory, with Python and Node on PATH:

```powershell
python -B .\verify-integrity.py . check
python -B .\resource-20261201\tools\verify-current.py
```

The first command verifies the whole-task byte inventory, excluding only
`integrity.json` itself. The second verifies transformation hashes, all final
project statuses, configured and observed scopes, actual registered-capture
arrays/runtime packages, and **byte-identical regeneration** of `analysis.json`
and the complete generated difference appendix. It uses only committed
observations and temporary output, without dependency installation, TypeSpec
compilation, network access or Swagger generation. Saved replay was tested with
Node 26.13.0 and Python; that analysis-only Node version is not the compiler-run
runtime.

In a Git checkout, additionally verify actual committed blob bytes:

```powershell
python -B .\verify-integrity.py . git
```

Publication also runs the saved replay from a clean Git archive. The generated
appendix and receipt JSON remain byte-preserved rather than reformatted.
Human-authored report Markdown is formatted separately.

The [transformation ledger](resource-20261201/provenance/receipt-transformations.json)
retains raw and published SHA-256 values. Physical roots are tokenized;
selected warnings, ambient errors, runtime packages and statuses are retained.
Only unrelated ambient warnings are omitted from native receipts.
Conservative path/source-location summaries are not diagnostic deduplication
or equivalent-defect identities.

## Captured suppression and source attribution

The [registered captures](resource-20261201/task.json) inspect Quota and
MachineLearningServices. The wrapper decorates the public exported rule
definition before the compiler invokes its registered factory. It records
`reportDiagnostic` calls and forwards every unchanged diagnostic to the
original context. No direct `create`/`navigateProgram` replay supplies these
callbacks, and no production file is changed.

Each registered factory runs once. Both configured diagnostic arrays and
runtime-package receipts equal the corresponding full-run observations.
The installed rule-module hash equals the member in the final package archive.
Quota has zero configured warnings and one captured suppressed missing-body
callback; MachineLearningServices has four configured/captured callbacks,
including the surviving shared type finding, and no suppressed callback.
Archived wrapper, input and owner receipts are in
[`registered-capture`](resource-20261201/registered-capture) and
[`tools`](resource-20261201/tools).

The separate 80-project source observer belongs to the rejected
`d3fd568039f27e2c662c16850f543aaf11aa6678` candidate. Its configured warning
multisets and exact admission-head historical shadows matched all 80 inspected
projects. The qualified source reuses only byte-unchanged resource branches
and surviving exact warning identities. Rejected type decisions are labelled
provisional. Its four source-reexecution suppression probes are not actual
registered captures and are not independently added to the scorecard.
Four historical context gaps remain explicitly labelled direct source
inspection, not historical observer traces.

## Recover exact packages

The immutable
[package release](https://github.com/msyyc/typespec-azure/releases/tag/lint-evidence-pr5481-resource-20261201)
targets the exact assessed source. Download to a new empty directory:

```powershell
gh release download lint-evidence-pr5481-resource-20261201 `
  --repo msyyc/typespec-azure `
  --pattern pr5481-resource-20261201-packages.zip --dir $newEmptyDirectory
Get-FileHash "$newEmptyDirectory\pr5481-resource-20261201-packages.zip" -Algorithm SHA256
```

Expected SHA-256:
`60c94d82aa2d2f47f2691dd56290d1eccca4d9f7e49e160a5857265b31e5bd59`;
size **2,753,649 bytes**. The
[publication receipt](resource-20261201/provenance/package-publication.json)
records a successful upload/download byte round trip. All 20 final archives
and every tar member were independently checked against
[`artifact-members.json`](resource-20261201/provenance/artifact-members.json).
The ZIP also contains an index and the rejected ARM archive; do not install
that rejected archive as the final candidate.

## A genuinely new execution

Saved replay is not a new compile. Use isolated candidate/specs worktrees and
the exact [plan](resource-20261201/provenance/plan.json),
[process-local overrides](resource-20261201/provenance/runtime-overrides.json)
and [runtime receipts](resource-20261201/provenance/runtime-installation).
Candidate/core are `56f741591963f549cd37ec557372d47fb1ad73a8` /
`41e2a4e70f0ea49ee52fa9d0d6d3d9c698c6ac08`; specs are
`2cd3c5dd6d00a5f53214fe594afd2aef3f44d3f9`; actual tooling is
`cbed1dfbb308c0b80ca33b7d2e7d6e7456154274`.

The native runner entry is unchanged from historical tooling `688486d`.
The relevant tooling change normalizes project configuration; the frozen
configurations do not exercise that change. Candidate packaging used Node
26.5.0/pnpm 11.10.0; specs execution used Node 26.5.0/pnpm 12.6.0.
Use the approved registry `https://packagefeedproxy.microsoft.io/npm/` and
process-local overrides; do not modify global registry/configuration.
Twenty exact-source archives do not establish a fully transitive locked install.

Recover the sealed baseline and supplement using the existing
[baseline instructions](evidence-details.md#original-swagger-policy-and-frozen-evidence)
and [staging publication provenance](provenance/staging-publication.json).
Verify identities
`aceebb4ebf1ae78205105a94337046d18e583472bd1ebf782effca1e24a75995`
and `e0a2c22b857b13fa8ccf318bff1c8a6beaf367e1a1210cbc71cf7161fd86d482`.
This Swagger rule runs in the staging supplement; an absent production shard
means not evaluated, not compliant.

A fresh run needs its own question/budget and the shared atomic machine/user
gate (`$env:LOCALAPPDATA\Copilot\lint-migration\corpus.lock`). Hold the exclusive
file handle through every worker; never steal or bypass another owner's gate.
The gate coordinates cooperating sessions, not arbitrary external runners.
Use existing patch/install stages only, not checkout/reset on preserved sources.
Substitute isolated paths for publication tokens. Run the archived injected
and applicable portable controls before invoking the existing runner.

From exact tooling `packages\typespec-lintdiff`, under the pinned specs runtime:

```powershell
node --import tsx/esm test\harness\native-coverage.ts `
  --candidate-repo $candidate --specs-repo $specs --tgz-dir $packages `
  --validator-rule PatchPropertiesCorrespondToPutProperties `
  --tsp-rule '@azure-tools/typespec-azure-resource-manager/arm-resource-patch' `
  --scope source --baseline-run $verifiedSharedBaseline `
  --baseline-policy frozen-reference --staging-supplement $recoveredSupplement `
  --native-mode target-only --native-budget-seconds 10800 `
  --concurrency 2 --output $newEmptyOutput
```

Keep all 487 projects, failures, suppressions and actual CLI exit/status.
Do not overwrite frozen observations or regenerate Swagger. The separate
registered-capture replay is limited to the two documented projects.

## Validation and historical evidence

The [validation receipts](resource-20261201/validation) cover 54 canonical tests,
build, production typecheck, root type-aware lint/format, Chronus coverage,
generated docs and actual published examples (one/zero intended warnings,
zero compiler errors). The final gate passed 19 injected controls, 37 applicable
portable controls and 487 projects. Six unrelated portable resource-group
fixtures were predeclared not applicable. A broad ad hoc test-config no-emit
command failed on unchanged unrelated inputs; its failure is retained, not
presented as passing production validation.

The rejected 271-warning run is retained under
[`rejected`](resource-20261201/rejected). The
[independent delta proof](resource-20261201/provenance/qualified-delta-verified.json)
establishes exactly 61 removed type warnings, no additions, unchanged resource
branches, seven ancestor declarations replacing 32 leaves, and six exact
operation-qualified Swagger occurrences for four accepted PUT-only distinctions.

All historical report directories remain unchanged. The former 85-warning
name-only execution and its original replay remain available in the
[prior evidence tree](https://github.com/msyyc/typespec-azure/blob/2aa1adb576450b91716845c88ce9f303712da92b/migration-evidence/tasks/pr5481-patch-correspondence/replay.md).
The earlier 104/108-warning runs, seals, wrapper recovery and companion proposals
are historical evidence, not validation of the current resource policy.
