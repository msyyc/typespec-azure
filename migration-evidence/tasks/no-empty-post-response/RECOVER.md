# Portable recovery: PostResponseCodes

> For the **current candidate `71355a5d` three-rule assessment**, use
> [combined-assessment/RECOVER.md](combined-assessment/RECOVER.md). The recipe below
> recovers the historical C `55820832` singleton and must not be relabeled as the
> new source/metadata run.

> Publication status update: the original 17 public assets and independent
> source/download/extraction/reanalysis/positive-control recovery were verified
> after the retained draft. See [current receipt scope](report-authoring/README.md#validation-and-recovery).
> Sealed archive and asset-manifest `planned`/pending fields remain unchanged
> capture-time facts. Recovery validates assessed C `55820832`, not the later
> PR-head namespace/interface-guard changes.

This recipe pins canonical C `55820832e75f11c63c12a12469c6d4a15b561b47`, snapshot S `a2403f2cbb7a916e2eeb7c68478a36b4a620b6e9`, tree `a2e76c0bd03bbf84502ab8d154edc090b294109c`, core `0c32d530fe090044ad1361ab6bc032e042c2b27a`, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc` and tooling `f3c2c40d1a102cc4db530249784899c62400d604`. Choose your own absolute checkout/cache/output paths. No original machine/session folder is needed.

## Read and verify published inputs

Obtain this evidence commit independently, then use `runs/run-2-20261221-55820832/assets.json`. The public release exists and its uploaded asset digests match that frozen manifest; its original `planned` labels are not current publication status. The tag's metadata target `e5e3e5c0254a7f8079012d9da56e9f5b4e29df1e` is not the candidate source identity.

```powershell
python recovery\verify_assets.py --manifest runs/run-2-20261221-55820832/assets.json --cache <ASSET_CACHE> --destination <NEW_EXTRACTED_ROOT> --receipt <NEW_RECEIPT_JSON>
```

Add `--download` only for an explicitly authorized public-network recovery. Existing cache mismatches/partial downloads stop without automatic retries. ZIP inventories support all three retained formats; every asset/member hash, bound, relative path, duplicate/case collision and link prohibition is checked.

Recovered layout: `<NEW_EXTRACTED_ROOT>\inputs` is the candidate-input archive; `\native\run` contains all closed source-run receipts; `\gap\gap` contains 42 primitive probe records and reviewed gap captures. Full original coverage/member vectors and the45.6MBbaseline metadata remain release data, not bulk Git blobs.

The shared Swagger dataset is **not duplicated** here. Recover the exact descriptor/archive from
`https://github.com/msyyc/azure-rest-api-specs/blob/2c35e1f6a7139768b03234983ad201d8fefa4d0b/.lintdiff-baselines/swagger-arm-20261117-6eeeaa99/baseline.json`;
descriptor SHA256 `c156564b764eadfddc667a860f6d904dbd5da46843a2f803a0cbc578f4d94b30`, baseline identity `7eebd1aed4f40d8305c29be3ecbf6b4ee4585db2f4b3b1b4fe5c800fac7583d8`.
Use the existing pinned shared-baseline consumer verification; never regenerate Swagger to repair missing inputs.

## Reanalyze saved data without compiler execution

All helpers use Python's standard library. The first command reconstructs saved operation/check attribution from downloaded frozen baseline JSON; it does not execute a Swagger linter. The second reproduces the published 490-project/139-owned/145-warning assessment from saved baseline nodes, original source-run diagnostics and 42 already-captured AST/HTTP/version primitives.

```powershell
python recovery\analyze_saved_swagger.py --baseline-run <VERIFIED_BASELINE> --output <NEW_SAVED_ASSESSMENT_JSON>
python recovery\reanalyze.py --native-run <EXTRACTED>\native\run --gap-root <EXTRACTED>\gap\gap --baseline-run <VERIFIED_BASELINE> --saved-assessment <NEW_SAVED_ASSESSMENT_JSON> --expected runs/run-2-20261221-55820832/analysis/expected-metrics.json --output <NEW_REANALYSIS_DIRECTORY>
```

The original full `coverage.json` remains in the source-run asset; the Git coverage view preserves original scalars/project vectors while the refined owned-check ledger supplies semantic correspondence separately. Reanalysis never overwrites published inputs or changes diagnostic messages/coordinates/counts. Raw-to-published SHA mappings remain in each archive's `PUBLICATION.json` or candidate sanitization map.

## Fresh source and optional full regeneration

Fetch canonical C from `https://github.com/Azure/typespec-azure.git` and verify `git rev-parse HEAD^{tree}` equals the tested tree. Initialize core at the exact gitlink; recover frozen specs from the public canonical source/preservation ref and pinned tooling from its independently retrievable public commit. Do not fetch a moving tip or rely on local S being remotely available.

Recorded tools: Node `v26.5.0`; native/core pnpm `11.10.0`; specs pnpm `12.6.0`; compiler `1.19.0`. Restore/build only proven-missing tool layers through frozen scripts-disabled filtered installation. The published15TGZbytes are the candidate inputs: do not repack or substitute registry versions.

Use your effective authorized registry, not a hardcoded devbox feed. Keep authentication private; make no global registry/TLS changes. Set process-local `PNPM_CONFIG_VERIFY_DEPS_BEFORE_RUN=false`, and for specs children `PNPM_CONFIG_MANAGE_PACKAGE_MANAGER_VERSIONS=false` plus any needed authorized `PNPM_CONFIG_REGISTRY`. Use candidate `tsp-integration` **patch/install only**, never checkout/reset. Supported integration used `--no-lockfile`; no complete external-transitive runtime-lock claim is made.

Before any required full regeneration, verify installed15package payloads/entrypoints and run applicable injected controls (41portable passes, six unrelated missing-rule fixtures nonapplicable, not passes; eight selected-target/default/suppression controls retained in candidate inputs). Reify only new worker input copies to your own specs/fixture paths; preserve published originals. A lightweight positive control must not be called a full regeneration.

The supported complete command uses the pinned tooling Node entrypoint with specs' exact pnpm12.6 on child PATH:

```powershell
mise exec pnpm@12.6.0 -- node --import tsx/esm test\harness\native-coverage.ts --candidate-repo <C_CHECKOUT> --specs-repo <FROZEN_SPECS> --tgz-dir <EXTRACTED_INPUTS>\packages --validator-rule PostResponseCodes --tsp-rule @azure-tools/typespec-azure-resource-manager/no-empty-post-response --scope source --baseline-run <VERIFIED_BASELINE> --baseline-policy frozen-reference --capture-suppressed true --native-mode target-only --native-budget-seconds 10800 --concurrency 2 --output <NEW_EMPTY_FULL_RUN>
```

Run from the recovered tooling's `packages\typespec-lintdiff` directory. No filter/limit is allowed for the490population. Target-only leaves each project's default activation unassessed; separate all/preset controls establish the fixed boundary. Preserve the native10800-second budget and an independently declared overall wall budget, all failures, suppression reconciliation and gap analysis. Prior wrapper9912.281seconds included verification/copy overhead; it is not a completion guarantee.

For optional recapture of operation metadata, `recovery\probe_project.mjs` accepts `<INPUT_JSON> <FULL_RESULT_JSON> <NEW_OUTPUT_JSON> <ATTESTED_RUNTIME_JSON>` and uses the same selected-version namespace snapshot contract, no emission and original-entity invariants. It is an external data-extraction recipe, not a native unit suite or general Markdown parser.

Independent fresh **published-checkout/network-download/reanalysis/positive-control** verification completed for the recorded C/source closure; the current compact capture preserves that historical receipt. This does not certify the later PR head, rerun current-head CI or waive distinct A/B checkpoints. No private payload or source is part of this recipe.
