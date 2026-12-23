# PostResponseCodes saved-evidence reassessment

This is the **historical C `55820832` singleton reassessment**, not the current
three-rule capture. The [current combined assessment](../combined-assessment/README.md)
supports the rewritten [migration report](../migration.md).
This retained analysis follows merged skill PR6490 at `afaa195c7e9fb9a5ec5175e6ee1ce214d4f72456`.
It does not rerun TypeSpec, either linter, Swagger generation or consumer CI.
Original observations, diagnostic messages, source targets and frozen run files
remain unchanged.

## Result and units

| Measurement                                               |    Result |
| --------------------------------------------------------- | --------: |
| Swagger raw observations                                  |     1,187 |
| Predicate-confirmed original-policy check groups          |       766 |
| Distinct operation sites                                  |       726 |
| Independent checks sharing a site                         |        40 |
| Swagger repeat/input excess                               |       421 |
| Valid TypeSpec source groups / raw warnings               | 145 / 145 |
| Captured target suppressions                              |         0 |
| Exact common overlap groups                               |       139 |
| Valid additional body check                               |         1 |
| Valid earlier-version source findings                     |         5 |
| TypeSpec findings represented in selected snapshot        |       140 |
| Broader Swagger checks without selected-rule counterparts |       627 |
| TypeSpec impacted compiled projects                       | 42 of 490 |
| Unique project-snapshot `.tsp` files                      |     4,338 |

Swagger identity is `(project, exact source document, API version, operation
JSON path, full check message)`. It preserves distinct checks at the same
operation. TypeSpec identity is `(project, sourceFile, line, column, rule,
message)`; all 145 are distinct here. The exact matches are 139 independent
one-to-one operation/body pairs, so Equivalent cases is **139 on both sides**.
No many-to-many closure or coarse project overlap is used.

## Independent validity and population

Every saved Swagger observation was checked against its exact retained operation
and the frozen `PostResponseCodes` selector/predicate. All 146 owning document
bodies match the complete sealed baseline file-hash index. None of the observed
response objects hides a response-body schema behind a response-object `$ref`.
JavaScript truthiness is preserved: an empty schema object is truthy.
Full check messages and the async selector distinguish different requirements,
including the misleadingly LRO-worded message used for synchronous `200` bodies.

These are valid check keys **under the published original-rule contract**.
The report does not approve replacing that contract with a sibling rule's
different allowed status policy or declare the original policy universally
correct for every later ARM guideline revision.

All 145 source targets independently satisfy the captured ARM/non-LRO/POST/
empty-`200` predicate. They reconcile to every diagnostic in all 490 original
successful result files, with no target suppressions or unmatched configured
findings. This preserves the original **source-program policy** rather than
silently converting 145 to a projected-lint count of 140.
Five original entities are absent from selected snapshots, so their comparison
tag is outside the common latest-version population, while source validity stays
confirmed. This is not a source-policy change or a false-positive finding.

The file metric is the complete frozen 490-project source snapshot manifest.
Each of the 4,338 `.tsp` bodies is checked against the sealed baseline index.
Installed libraries, generated/output directories and shared imports outside
these snapshots are not claimed as an exhaustive compiler-input closure.

## Broader checks and ownership

| Original check                      | Raw | Distinct check keys | Captured selected-rule counterparts |
| ----------------------------------- | --: | ------------------: | ----------------------------------: |
| Synchronous missing `200` body      | 139 |                 139 |                                 139 |
| Async-selector missing `200` schema | 401 |                 248 |                                   0 |
| Async allowed status set            | 362 |                 291 |                                   0 |
| Sync allowed status set             |  34 |                  34 |                                   0 |
| Legacy async marker                 |  15 |                  15 |                                   0 |
| Forbidden `202` schema              | 235 |                  38 |                                   0 |
| Forbidden `204` schema              |   1 |                   1 |                                   0 |

The latter six groups total **1,048 raw / 627 check keys**. They are placed under
**Needs investigation**, not automatically assigned to a TypeSpec implementation
defect. Their exact nodes, predicate failures and locations are known. The open
measurement is broader TypeSpec responsibility and same-check corpus coverage.
No sibling rule was captured as a target of the retained run.

Source inspection establishes related responsibility, not measured coverage:

- `arm-post-operation-response-codes` iterates registered ARM resources and their
  lifecycle/action operations. Its LRO policy permits `{202,default}` or
  `{202,200,default}`, unlike the frozen Swagger allowed sets. It cannot be
  credited across every custom/provider endpoint or used to retire a policy.
- `no-response-body` has independent `202`/`204` body checks but explicitly
  exempts `POST 200` from its general nonempty-body branch. Its source/template
  traversal boundaries matter.
- Legacy JSON async-marker parity is not automatically equivalent to source LRO
  metadata/polling rules. A missing marker warning is not a missing-body match.

The [retained broader examples](../evidence-details.md#broader-checks-and-all-74-swagger-only-projects)
give exact source documents and operation fragments for each family. The 74
broader Swagger-only projects remain traceable there. No global collection
coverage or defect-count conclusion is inferred from these zeros.

## One-sided groups and real examples

Parent totals are additive; indented report rows explain each parent and must
not be added again. The finding's observed side is separate from responsibility.

| Parent category              | Swagger-only | TypeSpec-only |
| ---------------------------- | -----------: | ------------: |
| Swagger False positives      |            0 |             0 |
| TypeSpec False Positives     |            0 |             0 |
| Functional issues - Swagger  |            0 |             0 |
| Functional issues - TypeSpec |            0 |             0 |
| TypeSpec Improvements        |            0 |             1 |
| Needs investigation          |          627 |             0 |
| Outside comparison scope     |            0 |             5 |
| Total                        |          627 |             6 |

DomainRegistration has one Swagger marker finding and one TypeSpec body warning
at the same route. They are **different checks**, not an equivalent pair.
The operation's responses are `200`, `202`, `204` and `default`; the `200` body
is absent, no recognized source LRO metadata exists, and the marker is not true.
Swagger emits the marker error and returns before the body branch. TypeSpec's
body warning is independently valid. The original source suppressions address
other rule IDs, not this captured warning.
[Exact source and schema](../evidence-details.md#domainregistration-independent-checks-at-equal-counts).

The five version-population cases are three removed Advisor triage actions,
ContainerApps `deployWorkflowArtifacts`, and Service Fabric `postNoBody`.
Selected snapshots use actual operation and containing-interface AST identity,
not route/name equality. In Service Fabric, a different selected operation
deliberately shares the route/operation ID and has the owned match; the earlier
operation is not deduplicated into it.
[All five examples](../evidence-details.md#earlier-version-source-warnings).

## Percentage and signed counts

**18.15% selected-rule key coverage** is the exact fraction `139/766`, rounded
to two decimal places. It is not a measurement for all TypeSpec rules or a
ratio of raw diagnostics. The selected synchronous body branch is 139/139,
which must not be presented as complete `PostResponseCodes` coverage.

All raw counts remain:

`1,187 - 145 = (139 - 139) + 401 + 647 - 5 - 1 = 1,042`.

The independent group-key bookkeeping difference is `766 - 145 = 621`;
adding the 421 repeat/input occurrences gives the same 1,042 raw gap.
Across projects the directional excesses are `+1,044 - 2`, absolute 1,046.
The 40 independent checks sharing operation sites are preserved.

## Assessed source versus later PR head

The completed run is bound to C
`55820832e75f11c63c12a12469c6d4a15b561b47`, tested tree
`a2e76c0bd03bbf84502ab8d154edc090b294109c`, core
`0c32d530fe090044ad1361ab6bc032e042c2b27a`, compiler 1.19.0 and specs
`6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`.

The inspected PR head `71355a5d465defdb0685720b26e732f427cf20f4` instead has core
`b2a2faf41ffed43c2cb790c14691709c2b090c2a`. Its rule inlines a different containing-
interface template guard and uses `operation.interface?.namespace ??
operation.namespace`. The saved counts do not validate the later head merely
because the body predicate and rule ID look similar.
The refresh does not rerun source repairs, reset exhausted validation budgets
or certify later-head acceptance. Its claims remain explicitly frozen.

## Validation and recovery

The [compact input capture](captured-inputs.json.gz) is derived from the exact
published native archive, saved Swagger attribution, 146 sealed Swagger bodies,
existing native/owned correspondence ledgers and complete source manifest.
It retains all raw ordinals and diagnostic identities, plus only the structural
operation fields needed for predicate checks. It is not a new linter run.
[Input receipt](input-receipt.json) and [published-byte receipt](published-receipt.json)
bind the capture/helper and report.

Replay with Python 3.12+ from this task directory:

```powershell
python -B report-authoring\reassess.py --output "<new-directory>" --verify-published
```

To recreate the capture, use `--prepare` with an unused `--capture` path,
`--baseline` pointing to the original sealed `baseline.json`, `--dataset` to its
complete dataset, `--saved-assessment` from the existing
`recovery\analyze_saved_swagger.py`, `--native-archive` from the existing release,
and `--historical-recovery` pointing to the retained independent recovery receipt.
The existing `recovery\reanalyze.py` remains the more detailed primitive/archive
replay. No source installation, compiler process or baseline regeneration is
needed for accounting reproduction.

The original [public release](https://github.com/msyyc/typespec-azure/releases/tag/evidence-no-empty-post-response-6443-20261221-a2403f2cbb7a)
now exists with all 17 expected uploaded assets and matching published digests.
Their old `planned` fields remain frozen capture-time facts, not current
publication status. Independent source/asset recovery, extraction, cold JSON
reanalysis and two lightweight package controls completed on 2026-12-21;
the compact capture preserves the verified receipt's identities and scope.
Those are historical controls, not newly executed here.

Retained validation includes 54 coupled tests, 1,483 package tests, 24 canonical
cases, eight documentation examples, eight target controls, and 41 portable
passes. Six nonapplicable fixtures are not counted as passes. Supplemental
typechecking still has 30 pre-existing test/config errors; no green claim is
made. Historical integration succeeded at C in run 50814957678; it is not
relabelled as current PR-head CI. Independent current-head CI/review decisions
and workflow checkpoints remain separate.

This refresh runs the merged 30-test report contract, explicit formatting/link
checks, deterministic arithmetic/identity replay and independent public
checkout recovery. It does not repair production code, add enablement, create
issues, dispatch CI, refresh suppressions or approve broader policy.
