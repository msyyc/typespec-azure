# Portable retained Secret branch controls

Run `node --test controls\.numeric-secret-branch-controls.test.mjs` from the evidence directory. Only Node.js and these published controls plus `controls\fixtures\secret-branch-fixture.json` are needed. No machine-local capture, numeric analysis, package install, compiler execution or Swagger generation is required.

The fixture SHA256 is `45fe32de940a44c399c6aaa4d93b9c985049fbb5ec540a733e1ad46436752dbe`. The reader verifies this pinned hash before parsing. Missing and tampered fixtures must fail; there is no skip or local fallback. It retains exact original/source/selected facts and actual saved Type rows, with source pins, capture-index hashes and the full published proof hash. The [complete independently reviewed branch ledger](../secret-concrete-branch-repair.json) remains the full-population evidence; these five bounded real-data fixtures are regression guards, not a new denominator.

Run `node controls\.numeric-secret-portable-check.mjs controls` from the evidence directory to create a fresh published-shaped copy under the current directory and test healthy, missing, tampered and restored fixture states. The [portable replay receipt](portable-replay-receipt.json) records all four outcomes. The [historical full saved-metadata tests](historical-live-metadata-tests.json) are separate and do not claim extracted-packet portability.

The fixture producer is a historical saved-evidence extraction recipe: it requires the pinned original capture with full-inventory.json, indexed Type rows and saved-smoke-matchers.mjs at its recorded input paths. It is not needed to run portable guards, and it does not perform a new semantic capture.

## Optional Python saved-input helpers

All root arguments are required existing directories; missing arguments, directories or saved inputs fail without a private-path fallback. These helpers are optional and are not prerequisites for the portable suite. Supply a writable COPY of evidence/artifacts, never this accepted immutable packet.

```powershell
python controls\.numeric-secret-final-audit.py --artifact-root $env:NUMERIC_SECRET_ARTIFACT_ROOT --evidence-root $env:NUMERIC_SECRET_EVIDENCE_ROOT --capture-root $env:NUMERIC_CAPTURE_ROOT
python controls\.numeric-secret-report-repair.py --artifact-root $env:NUMERIC_SECRET_ARTIFACT_ROOT --evidence-root $env:NUMERIC_SECRET_EVIDENCE_ROOT --specs-root $env:NUMERIC_SPECS_ROOT --helper-root $env:NUMERIC_HELPER_ROOT
```

The artifact root must contain the verified analysis inputs, including root-wire-identity.json for the optional audit and secret-concrete-numeric.json / secret-concrete-branch-repair.json for the optional report producer. The capture root supplies full-indices; the specs root is the retained pinned source; the helper root supplies the named source helpers. No root is inferred from a user profile or session directory. [Raw and parameterized helper hash provenance](python-helper-root-provenance.json) preserves the pre-parameterization source hashes.
