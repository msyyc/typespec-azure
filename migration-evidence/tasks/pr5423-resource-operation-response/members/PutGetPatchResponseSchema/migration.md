# PutGetPatchResponseSchema migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/arm-resource-operation-response` is assessed against [`PutGetPatchResponseSchema`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/put-get-patch-response-schema.md). Original migration linter PR: [Azure/typespec-azure#5423](https://github.com/Azure/typespec-azure/pull/5423).

## 2. Coverage

All 487 frozen projects succeeded; none failed or was unassessed. Counts are individual diagnostics attributed to this member's actual comparison, not the shared rule's full output. Captured suppressed findings are included only in the inspected affected union.

| Count | Swagger linter | TypeSpec linter |
| --- | --- | --- |
| Reported diagnostics | 50 | 16 |

The TypeSpec total comprises 0 corresponding configured diagnostics and 16 corresponding captured suppressed diagnostics. Other members and different canonical/source-version policies are not credited to this member. [Inclusion, exclusions and original callbacks](../../instance-correspondence.md).

**Analysis:** 16 of 36 distinct Swagger rule checks are covered: 16 more by sibling rules (`no-response-body` or `response-schema-problem`) that are `#suppress`ed in the spec. Remaining: 19 proposed exclusions for bodyless 202/204 or list-envelope comparisons; 1 unresolved legacy modeling or contract case. Suppressed sibling-rule warnings are counted here when captured in the inspected projects, not in the rule's active warning total.

See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

`Raw / grouped` shows total Swagger warnings / distinct operation checks (one check = Swagger rule + project + Swagger file + route + compared schemas). The TypeSpec column includes warnings from `no-response-body` and `response-schema-problem` that fire before `#suppress` directives in the specs. Checks that share a single warning are grouped so no warning is double-counted.

| Difference (with evidence) | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | analysis |
| --- | --- | --- | --- |
| [Empty 200 response (already caught by no-response-body, suppressed in spec)](../../gap-analysis.md#body-policy-owner) | 15 / 1 | 1 | Already caught by `no-response-body` (currently `#suppress`ed in the spec); do not duplicate here. |
| [Swagger compares bodyless 202/204 responses as schema mismatches](../../gap-analysis.md#bodyless-comparator-overreach) | 15 / 15 | 0 | Recommend not porting: 202/204 responses have no body; status rules own valid status codes. |
| [Swagger compares list envelope to resource item model (same item type)](../../gap-analysis.md#collection-comparator-overreach) | 4 / 4 | 0 | Recommend not porting: Swagger compares wrapper name to item name even when item types match. |
| [PUT and GET return genuinely different models (Automation SyncJob)](../../gap-analysis.md#cross-method-entity-contract) | 1 / 1 | 0 | Genuine PUT/GET difference in Automation SyncJob; confirm service intent rather than add a structural matcher. |

**Raw-count reconciliation:** `50 - 16 = 34 = (+14) + (+15) + (+4) + (+1)`. The other 15 Swagger and 15 TypeSpec warnings match 1-for-1. See [per-check counts](../../diagnostic-count-components.json) and [per-project differences](../../project-differences.md).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Resolved lifecycle actual success responses and list items | Covered canonical-resource policy | Read/create/update/list associations are traversed at each resolved scope. Arrays/value envelopes supply list items; discriminated response ancestry is preserved. Unresolved LIST/PATCH-only occurrences are not checked. [Evidence](../../gap-analysis.md#member-put-get-patch-response-schema). |
| Empty 200 compared with a resource | Covered by existing owning diagnostics | Captured no-response-body callbacks remain diagnostic evidence despite authored suppression; schema equality must not replace body-existence policy. [Evidence](../../gap-analysis.md#member-put-get-patch-response-schema). |
| No-content / same-item collection roles | Recommended intentional difference | Comparing absent schemas or wrapper names does not establish a different resource item. Exclusions remain recommendations awaiting approval. [Evidence](../../gap-analysis.md#member-put-get-patch-response-schema). |
| SyncJob PUT/GET shape difference | Missing / deferred | The borrowed SourceControl read association diagnoses another comparison. Confirm owner intent before sharing models; one route does not justify a recursive version/visibility-aware schema matcher. [Evidence](../../gap-analysis.md#member-put-get-patch-response-schema). |

## NOTES

- **Inputs:** Assessed source `f346acddb`, core `3afe635c9`, specs `2cd3c5dd6`. Fresh source-program execution against retained latest-version Swagger; not universally version-aligned defects. [Provenance and recovery](../../evidence-details.md).
- **Counting:** Distinct callbacks are retained; shared diagnostics can contribute to several member notes and must not be summed. Suppression capture is not an exhaustive corpus scan. [Component accounting](../../diagnostic-count-components.json).
- **Validation:** [Assessed source and runtime gates](../../validation.json); [current head CI, separate from historical results](../../evidence-details.md#validation-and-ci).

[Pinned Swagger implementation](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/packages/rulesets/src/spectral/functions/put-get-patch-schema.ts). [Shared provenance, controls, recovery and replay](../../evidence-details.md). [Exact targets](../../instance-correspondence.md).
