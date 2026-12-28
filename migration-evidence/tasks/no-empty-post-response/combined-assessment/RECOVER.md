# Recover the combined three-rule assessment

The current assessment is candidate `71355a5d465defdb0685720b26e732f427cf20f4`,
core `b2a2faf41ffed43c2cb790c14691709c2b090c2a`, specs
`6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`, and immutable Swagger baseline
`swagger-arm-20261117-6eeeaa99`. The release tag targets an evidence metadata
commit, not candidate code. Historical singleton C `55820832` recovery is
preserved separately in [the earlier recipe](../RECOVER.md).

Use your own absolute paths. No original machine/session directory is required.
Python helpers use only the standard library. Offline replay does not run
either linter, compile TypeSpec or regenerate Swagger.

## Public download and safe extraction

Recover this evidence commit independently. From the task folder, use the
existing bounded allowlist/inventory verifier:

```powershell
python -X utf8 recovery\verify_assets.py `
  --manifest combined-assessment\assets.json `
  --cache <ASSET_CACHE> --destination <NEW_EXTRACTED_ROOT> `
  --receipt <NEW_DOWNLOAD_RECEIPT_JSON> --download
```

The manifest binds six assets: three ZIPs and their complete member inventories.
The verifier checks public origin, bytes, SHA-256, bounds, paths, duplicates and
link/special-file prohibitions. Preserve partial/mismatched downloads; do not
silently retry, replace inputs or create a new baseline.

Extracted layout:

- `candidate-inputs\packages`: the exact 15 tested tarballs, build/source proof,
  before/after integrity receipts and injected controls.
- `native-results\run`: all 490 inputs/results, execution inventory and the
  canonical/instrumented worker sources.
- `native-results\recovery`: portable preparation, validation and analysis tools.
- `semantic-metadata\metadata`: all 490 same-compilation semantic snapshots.

The semantic archive is separate from the native archive. A completed header
does not make missing results/metadata valid zeroes.

## Recover the shared baseline without generation

Reuse a verified complete local baseline cache, or recover the public archive
using the [pinned descriptor](https://github.com/msyyc/azure-rest-api-specs/blob/2c35e1f6a7139768b03234983ad201d8fefa4d0b/.lintdiff-baselines/swagger-arm-20261117-6eeeaa99/baseline.json).
Descriptor SHA-256 is
`c156564b764eadfddc667a860f6d904dbd5da46843a2f803a0cbc578f4d94b30`;
baseline identity is
`7eebd1aed4f40d8305c29be3ecbf6b4ee4585db2f4b3b1b4fe5c800fac7583d8`.
The descriptor's metadata commit is not the specs source commit.
`verify-baseline.py` verifies all 99,960 retained files read-only, without another
dataset copy. Downloaded evidence does not duplicate that baseline.

## Fail-closed deterministic replay

Run the missing-result/metadata negative controls, then regenerate the assessment:

```powershell
python -X utf8 combined-assessment\test_replay.py

python -X utf8 combined-assessment\replay.py `
  --run <EXTRACTED>\native-results\run `
  --metadata <EXTRACTED>\semantic-metadata\metadata `
  --old-inputs report-authoring\captured-inputs.json.gz `
  --old-ledger report-authoring\case-ledger.json.gz `
  --baseline <VERIFIED_SHARED_BASELINE> `
  --decisions combined-assessment\adjudications.json `
  --expect-summary combined-assessment\summary.json `
  --output <NEW_REPLAY_JSON>
```

Both archive layouts must be supplied. The replay rejects missing/failed
completed-run payloads and incomplete populations, retains every independent
check, and compares the complete regenerated metrics with `summary.json`.
Expected results include 490 projects, 766 observed Swagger keys (751 valid and
15 reviewer-classified false positives), 335 scoped TypeSpec
groups (279 confirmed valid; 56 contract-pending), 252 exact pairs and raw difference 852. Do not pass
`--allow-incomplete` for a publication/recovery pass.

Use the versioned replay from this evidence checkout. The immutable data archive
also preserves its capture-time analysis draft; that earlier policy reading is
not the current validity adjudication. This review changes no captured
diagnostic, source target or correspondence edge.

The adjudication file records the SDK-only C# scoped DeploymentStacks
source-owner decision and the explicit reviewer classification of 15 exact
legacy-marker keys as Swagger false positives. Replay requires those marker
keys to be unmatched and to have the recorded source-non-LRO witness; it cannot
silently classify other checks. This is not a heuristic SDK/file exclusion,
newly verified deployed-service behavior, or general policy retirement.
The 252 matching edges and original raw diagnostic counts are unchanged.

## Optional fresh execution

This is distinct from downloading and replaying saved observations. Recover the
pinned candidate/core and specs, or use an independently verified compatible
prepared runtime. Inject the exact 15 supplied tarballs through candidate
`tsp-integration` **patch/install only**, never its checkout/reset stage.
Use specs' declared pnpm version and verify its effective approved registry
after process-local configuration; a newer manager's public default need not
inherit the older manager's registry. Keep TLS checks and shared settings intact.
The recorded install restores source manifests/lock; no fully locked
external-transitive runtime is claimed.

Verify every installed tarball member and source input with `verify-runtime.py`,
run the provided violating/compliant injected controls and bounded
canonical/instrumented comparisons, and verify the full baseline before capture.
The prepared-runtime recipe is not a top-level analyzer CLI seal:

```powershell
python -X utf8 <EXTRACTED>\native-results\recovery\capture-driver.py prepare `
  --root <NEW_CAPTURE_ROOT> --baseline <VERIFIED_SHARED_BASELINE> `
  --specs <PREPARED_FROZEN_SPECS> `
  --worker <EXTRACTED>\native-results\run\tools\native-coverage-worker.canonical.mjs `
  --collector <EXTRACTED>\native-results\run\tools\capture-post-metadata.mjs

python -X utf8 <EXTRACTED>\native-results\recovery\capture-driver.py run `
  --root <NEW_CAPTURE_ROOT> --budget-seconds 10800 --concurrency 2
```

Recheck and declare your overall wall budget before execution. Use all 490
projects, all three rules and suppression capture. Preserve failures and budget
cutoffs as incomplete, and repeat baseline/runtime/source verification afterward.
Target-only execution leaves normal corpus activation unassessed.
Source-to-selected snapshots are not a lint rerun on projected types.

The post-diagnostic analysis hook preserves the original worker logic and
records canonical-worker, patch and collector hashes. Actual rule provenance
must reconcile exactly with configured plus captured suppressed warnings;
library-filtered report calls are separate. Any changed rule/helper/runtime
invalidates the affected earlier evidence rather than inheriting these counts.
