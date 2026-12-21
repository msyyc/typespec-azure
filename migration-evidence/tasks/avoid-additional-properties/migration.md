# AvoidAdditionalProperties migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/arm-no-record` is assessed against Swagger linter [`AvoidAdditionalProperties`](https://github.com/Azure/azure-openapi-validator/blob/55717c46eebaa1e25b403510c9f131f3aaa395e9/packages/rulesets/src/spectral/az-arm.ts#L304-L321).

## 2. Coverage

All 490 frozen ARM projects compiled successfully in C2/003. This is not a new full-population coverage comparison. Bounded no-emission metadata passes compiled programs and ran the frozen C2 linter, exactly reconciling its captured 003 findings; no linter revision or 003 observation is relabeled.

| Count | Swagger linter | TypeSpec linter |
| --- | ---: | --- |
| Reported diagnostics | 1,535 | Unassessed total (1,113 confirmed; 26 pending) |

**Assessed coverage:** Unassessed TypeSpec occurrences fell from 1,899 to **26 across 12 projects**. The original-policy total is bounded by **1,113–1,139**, not an equivalent-defect coverage percentage.

**Analysis:** All 1,964 captured occurrences remain: **1,113 included** (118 configured+995 suppressed), **825 excluded** (5+820), and **26 unassessed** (8+18). Exact wire/reference and operation-to-LRO-definition witnesses, guarded key exemptions, selected-version absence and qualified closure proofs support these decisions. No finding is excluded solely for being unmatched or sharing a name/location. [Scope and residual evidence](attribution/005/summary.json) distinguish policy classification from exact source-to-each-emitted-occurrence correspondence.

See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Both columns use the original Swagger policy scope. The TypeSpec column includes captured suppressed findings. `U` denotes up to 26 pending occurrences. [Grouped details](evidence-details.md#scoped-difference-groups) and [all 490 projects](attribution/005/projects.md) retain opposing gaps and provenance. The 460 equal-count projects are not evidence of parity.

| Difference (with evidence) | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis |
| --- | ---: | --- | --- |
| [SQL repeated inputs](evidence-details.md#sql-and-network) | 341 | 11 | `+330=3×(111−1)` repeated raw input observations; ownership of each fallback input remains unassessed. |
| [Network properties/shared LRO definition](evidence-details.md#sql-and-network) | 94 | 11 | `+83=74+1+(10−2)`: property repeats, selector parent, and canonical-root occurrences minus two independently captured operations. Explicit final-state-schema relations bind both operations; neither is dropped or merged. |
| [DeviceRegistry Update/copy emission](evidence-details.md#retained-special-groups) | 31 | 26 | `+5`: ten additional Swagger Update occurrences versus five captured copied-source warnings; no location-based deduplication. |
| [SecurityInsights selector collision](evidence-details.md#selector-and-nested-dictionary-differences) | 35 | 33 | `+2` containing-map selector hits; do not manufacture source warnings. |
| [HCP normal/Update schemas](evidence-details.md#retained-special-groups) | 4 | 2 | `+2` emitted occurrences of the same two authored operator dictionaries. |
| [BatchPricings external dictionary](evidence-details.md#shared-and-external-schema-responsibility) | 2 | 0 | `+2` external occurrences without an authored dictionary counterpart; unrelated tags are not credited. |
| [Other 12 unassessed projects](evidence-details.md#remaining-26-occurrences) | 190 | 178+U | `12−U`; selected-version reachability and generic/visibility/union representations remain genuine limits. |
| [Other 11 Swagger-higher projects](evidence-details.md#selector-and-nested-dictionary-differences) | 68 | 57 | `+11=6 selector parents+2 nested-node/field differences+3 shared Compute identities`; qualifications are retained. |
| [RecoveryServicesBackup copied owners](evidence-details.md#copied-semantic-owners) | 22 | 47 | `−25` captured copied-owner warnings have exact allOf/ref witnesses to represented base dictionaries. Ownership policy remains pending; warnings are not deduplicated. |

**Raw-count reconciliation:** `1,535−(1,113+U)=330+83+5+2+2+2+(12−U)+6+2+3−25=422−U`, where `0≤U≤26`. Thus the scoped difference is **396–422**. The 460 equal-count projects contribute `748−748=0`; matching controls are not difference rows. [The unfiltered −429 audit](evidence-details.md#unfiltered-audit) is a separate scope.

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Dictionary shapes, generic inheritance and anonymous-copy ownership | Executed violating/compliant C2 controls passed | [Unchanged source tests](evidence-details.md#method-and-existing-functional-controls); counts do not establish exhaustive equivalence. |
| Literal definitions, local refs/allOf and explicit LRO final-state-schema | Original-check scope established for captured occurrences | [Code-backed witnesses](evidence-details.md#code-backed-scope-evidence) retain literal paths, strict finalResult identity and exact operation references—not fuzzy names. |
| Immediate-key exemptions, exact version absence and unreachable types | 825 guarded original-policy exclusions | Complete rename ancestry, reference/history checks and both owner/target closure predicates are required. The graph includes emitter LRO-final-result roots. |
| Copied semantic owners | Count surplus observed; ownership policy unresolved | [All 25 warnings remain](evidence-details.md#copied-semantic-owners); emission sharing alone is not policy approval. |
| Other selected-version/generic/visibility/union representations | 26 occurrences remain unassessed | [Residual inventory](evidence-details.md#remaining-26-occurrences); no forced zero or automatic missing-check verdict. |
| External/shared schemas | Separate responsibility decision pending | [Retained evidence](evidence-details.md#shared-and-external-schema-responsibility); no automatic retirement or unrelated-warning credit. |

## NOTES

- **Inputs:** [C2 `5c78ca491d81`](https://github.com/Azure/typespec-azure/commit/5c78ca491d810a3fbefbcd8e4fc43b76031c82a4)/003 remains the frozen full-population comparison. [Reviewed attribution publication](https://github.com/msyyc/typespec-azure/blob/539e6b2aee09cd2021d2cb9c896f2e56f046c3c4/migration-evidence/tasks/avoid-additional-properties/migration.md) and [artifact/replay identities](attribution/005/artifacts.json) retain bounded frozen-linter metadata separately; no revisions or observations are relabeled.
- **Evidence:** [Summary/bounds](attribution/005/summary.json), [all-project accounting](attribution/005/projects.md) and [grouped decisions](evidence-details.md). Historical [E6 evidence](https://github.com/msyyc/typespec-azure/blob/a70dc555f84c76aa7921d741b64ea3fde5840a90/migration-evidence/tasks/avoid-additional-properties/migration.md) remains immutable; scope is not exact defect correspondence.
- **Validation:** [First fresh published-asset recovery](attribution/005/recovery.json) passed 41 controls, 533 existing-baseline hashes, five byte-exact result files and both exporters, with checkpoint before first exact cleanup. Original C2 gates remain source-bound. The source A4/3 pause and B-unrun state are unchanged; no workflow acceptance is claimed.
- **Follow-up:** [Azure/azure-rest-api-specs#49184](https://github.com/Azure/azure-rest-api-specs/pull/49184) is merged. [Distinct postmerge CI](consumer-evidence/postmerge/summary.json) has 0 Record findings but remains red at 610/612 projects, with 10 pre-existing HEAD warnings and four recurring generated diffs whose original root cause remains unresolved.
