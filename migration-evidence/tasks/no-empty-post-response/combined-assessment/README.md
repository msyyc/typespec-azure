# Combined PostResponseCodes assessment

This assessment reuses the three-rule source/metadata capture at candidate `71355a5d465defdb0685720b26e732f427cf20f4`, core `b2a2faf41ffed43c2cb790c14691709c2b090c2a`, and applies the explicit 2026-12-28 review decision for the 15 marker findings. No native execution or Swagger generation was repeated. The [main report](../migration.md) contains the reviewer-facing assessment; [cases](cases.md) contain source/schema witnesses.

## Independent validity and scope

Swagger has 766 observed keys. The explicit [review decision](adjudications.json) classifies 15 exact legacy-marker keys as false positives for this report: a declared 202 without recognized source LRO metadata is not sufficient to require that marker under the selected comparison policy. The valid Swagger total is 751. Original predicate/diagnostic evidence remains retained; this adjudication is not newly verified deployed-service behavior or a blanket change to the original selector.

TypeSpec still has 335 observed source-policy POST groups: 279 confirmed valid and 56 contract-pending. Fifty pending groups are current-version observations and six are older/source-population observations; their separate 202 + 204 + default contract conflict is unchanged. Body findings and unambiguous status findings retain independent validity. Source-only versions and the verified SDK-only semantic owner keep an outside-comparison tag.

[The reviewed validity policy](validity-policy.json) records that boundary.
The [marker-review check](marker-review-check.json) verifies that only the 15
explicit classifications changed, with native warnings and all 252 edges
unchanged. The [earlier native-validity replay check](reviewed-replay-check.json)
remains historical evidence from before this marker decision.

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

The old 627 unmatched original keys split into 113 captured sibling counterparts, 330 confirmed missing warnings, 169 documented void-LRO contract differences and 15 reviewer-classified Swagger false positives. The 252 matches remain unchanged. Valid-key counterpart coverage is now `252 / 751 = 33.56%`, not the old `252 / 766 = 32.90%`.

## Raw and project accounting

`1,187 - 335 = 852 = (766 - 335) + 421`.

Same-check matched components contain 449 Swagger occurrences and 252 TypeSpec occurrences, contributing +197. Unmatched Swagger keys contribute +738 raw occurrences, including the 15 reviewer-classified false positives; unmatched TypeSpec source groups contribute -83: `197 + 723 + 15 - 83 = 852`. The valid Swagger raw subset is 1,172, but original raw accounting remains 1,187 rather than silently deleting the observations. Valid grouped difference is bounded by `751 - (279-335) = 416-472`; all-observation grouped difference remains 431.

Across all 490 projects, Swagger-higher excess is 891 and TypeSpec-higher excess is 39; absolute difference is 930, with 388 equal-count projects. These opposing differences are not cancelled to claim parity. See [all rows](project-counts.json) and [differing-project table](projects.md).

## Capture, validation and remaining decisions

One target-only source compilation per project collects all three rules, followed by canonical pre-suppression lint evaluation and a post-diagnostic semantic/provenance capture. This is a declared prepared-runtime backend, not a completed top-level analyzer CLI seal or a lint run on projected types. The original source entities and HTTP metadata were invariant after selected snapshots.

All 490 executions succeeded. Actual package members, one compiler instance, all 4,338 source-snapshot TypeSpec bodies, and all 99,960 baseline files were verified before and after. The full capture took 1,580.65 seconds within its 10,800-second native budget. No Swagger generation, validator rerun, consumer CI or production linter edit occurred. Current source build, 57 owning-rule tests, 8 real-project worker profiles, and 2 configured injected fixtures (4 compilations) passed. [Detailed current receipts](validation.json) keep historical failed/unrun gates separate.

The 330 missing warning groups are unchanged. The remaining 169 Swagger contract cases concern void-LRO policy; the 15 marker keys are now placed under Swagger False positives by the explicit review decision. No unsupported execution/location/pairing bucket remains. This decision does not retire other Swagger checks, erase independent TypeSpec warnings, or establish blanket equivalence or migration acceptance.

## Assets and recovery

[assets.json](assets.json) binds the three immutable archives and every member inventory. The [public download/extraction receipt](assets-publication.json) verifies all six assets and their members; it is separate from capture-time inputs. [Independent original-document/partition/sanitization checks](independent-checks.json) verify 146 owning documents, all 726 retained operation projections and all 1,187 raw ordinals. Current [replay.py](replay.py) includes the reviewed validity adjudication; the immutable archive retains its capture-time analysis draft, not an authority to overwrite this assessment. [RECOVER.md](RECOVER.md) describes public download, extraction, fail-closed offline replay and optional fresh regeneration.
The [fresh public positive control](public-positive-control.json) used downloaded
source/worker bytes against the exact already-verified installed tarballs. It
does not claim a fresh external-transitive dependency installation or a second
full native run.
The [independent public-checkout replay](public-replay.json) retains the
verification of the earlier assessment, before this marker decision.
The current decision and replay are independently checked in
[marker-review-check.json](marker-review-check.json); its expected summary uses
751 valid Swagger keys rather than the earlier 766-key validity reading.
