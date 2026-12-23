# Combined PostResponseCodes assessment

This is a fresh three-rule source/metadata capture at candidate `71355a5d465defdb0685720b26e732f427cf20f4`, core `b2a2faf41ffed43c2cb790c14691709c2b090c2a`, not relabeled C `55820832` singleton results. The [main report](../migration.md) contains the reviewer-facing assessment; [cases](cases.md) contain source/schema witnesses.

## Independent validity and scope

The original 766 keys are valid under the frozen published Swagger function. TypeSpec has 335 observed source-policy POST groups: 279 confirmed valid, with validity of 56 status groups pending contract resolution. Those 56 contain 202 + 204 + default: the frozen Swagger contract permits it, while the TypeSpec documentation/implementation reject it. A literal predicate witness or conflicting rule document does not establish which requirement is authoritative.

No false positive is confirmed. Fifty pending groups are current-version observations and six are older/source-population observations; they are not credited as confirmed valid or automatically labeled false positives. Body findings and unambiguous status findings retain independent confirmed validity. Source-only versions and the verified SDK-only semantic owner keep an outside-comparison tag, separate from validity.

[The reviewed validity policy](validity-policy.json) records that boundary.
The [replay check](reviewed-replay-check.json) verifies that the current expected
summary accepts the reviewed result and rejects the bundled draft's earlier
validity reading; the observed warnings and all 252 edges are unchanged.

The grouping unit is `(project, actual source operation object, check)`, retaining diagnostic identities and actual source targets. The raw counts happen to equal the native group count here. Every included warning was mapped through actual rule provenance; 329 observations for unrelated verbs/checks were excluded, not all unmatched warnings.

| Assessed TypeSpec rule              | Configured, unfiltered | Captured suppressed, unfiltered | Scoped POST warnings | Impacted scoped projects |
| ----------------------------------- | ---------------------: | ------------------------------: | -------------------: | -----------------------: |
| `no-empty-post-response`            |                    145 |                               0 |                  145 |                       42 |
| `arm-post-operation-response-codes` |                      0 |                             140 |                  140 |                       39 |
| `no-response-body`                  |                      0 |                             379 |                   50 |                       18 |
| Combined                            |                    145 |                             519 |                  335 |                       72 |

The 72 projects are the union, not the sum of per-rule project counts. Scoped capture is 145 configured + 190 suppressed. Default activation for the 490 projects is unassessed.

## Same-check correspondence

Original groups retain exact project, owning Swagger document, API version, POST path and full independent check. Source-to-selected linkage uses actual operation AST and containing-interface AST identity. The selected operation is bound to the exact retained project/API/POST path; matched status warnings also have the same literal response set. Body presence/void facts establish the same body check. All 252 relation groups are one-to-one; no fuzzy names, matching counts, shared messages or inferred cross-products were used.

The native root rule reuses one async message for status sets, 202 bodies and 200 bodies. Provenance invokes the actual pinned callbacks after canonical diagnostic capture, independently checks root predicate/order/target identity, and reconciles every project-owned event to the configured-plus-suppressed diagnostic multiset. Library-target report calls remain causal evidence, not captured warnings. Canonical and instrumented workers preserved all native diagnostic fields on four real projects before full capture.

The old 627 unmatched original keys now split into 113 captured sibling counterparts, 330 confirmed missing warnings, 169 documented void-LRO contract differences and 15 marker decisions. This is not a finding that most 627 were already covered.

## Raw and project accounting

`1,187 - 335 = 852 = (766 - 335) + 421`.

Same-check matched components contain 449 Swagger occurrences and 252 TypeSpec occurrences, contributing +197. Unmatched Swagger keys contribute +738 raw occurrences; unmatched TypeSpec source groups contribute -83: `197 + 738 - 83 = 852`.

Across all 490 projects, Swagger-higher excess is 891 and TypeSpec-higher excess is 39; absolute difference is 930, with 388 equal-count projects. These opposing differences are not cancelled to claim parity. See [all rows](project-counts.json) and [differing-project table](projects.md).

## Capture, validation and remaining decisions

One target-only source compilation per project collects all three rules, followed by canonical pre-suppression lint evaluation and a post-diagnostic semantic/provenance capture. This is a declared prepared-runtime backend, not a completed top-level analyzer CLI seal or a lint run on projected types. The original source entities and HTTP metadata were invariant after selected snapshots.

All 490 executions succeeded. Actual package members, one compiler instance, all 4,338 source-snapshot TypeSpec bodies, and all 99,960 baseline files were verified before and after. The full capture took 1,580.65 seconds within its 10,800-second native budget. No Swagger generation, validator rerun, consumer CI or production linter edit occurred. Current source build, 57 owning-rule tests, 8 real-project worker profiles, and 2 configured injected fixtures (4 compilations) passed. [Detailed current receipts](validation.json) keep historical failed/unrun gates separate.

The 330 missing warning groups have concrete traversal, target-retention or final-result-condition causes. The remaining contract rows have known owners/requirements: the documented native void-LRO behavior conflicts with the frozen Swagger literal sets, and a legacy wire marker has no direct same-check owner in these three rules. No unsupported execution/location/pairing bucket remains. A documented difference does not approve changing the comparison requirement; no blanket equivalence or migration acceptance is claimed.

## Assets and recovery

[assets.json](assets.json) binds the three immutable archives and every member inventory. The [public download/extraction receipt](assets-publication.json) verifies all six assets and their members; it is separate from capture-time inputs. [Independent original-document/partition/sanitization checks](independent-checks.json) verify 146 owning documents, all 726 retained operation projections and all 1,187 raw ordinals. Current [replay.py](replay.py) includes the reviewed validity adjudication; the immutable archive retains its capture-time analysis draft, not an authority to overwrite this assessment. [RECOVER.md](RECOVER.md) describes public download, extraction, fail-closed offline replay and optional fresh regeneration.
The [fresh public positive control](public-positive-control.json) used downloaded
source/worker bytes against the exact already-verified installed tarballs. It
does not claim a fresh external-transitive dependency installation or a second
full native run.
The [independent public-checkout replay](public-replay.json) verified the
published Git bytes, all downloaded archive members, the fail-closed controls
and every reviewed metric from a fresh public checkout.
