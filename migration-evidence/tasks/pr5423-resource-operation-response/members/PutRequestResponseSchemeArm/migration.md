# PutRequestResponseSchemeArm migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/arm-resource-operation-response` is assessed against [`PutRequestResponseSchemeArm`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/put-request-response-scheme-arm.md). Original migration linter PR: [Azure/typespec-azure#5423](https://github.com/Azure/typespec-azure/pull/5423).

## 2. Coverage

All 487 frozen projects succeeded; none failed or was unassessed. Counts are individual diagnostics attributed to this member's actual comparison, not the shared rule's full output. Captured suppressed findings are included only in the inspected affected union.

| Count | Swagger linter | TypeSpec linter |
| --- | --- | --- |
| Reported diagnostics | 212 | 153 |

The TypeSpec total comprises 144 corresponding configured diagnostics and 9 corresponding captured suppressed diagnostics. Other members and different canonical/source-version policies are not credited to this member. [Inclusion, exclusions and original callbacks](../../instance-correspondence.md).

**Analysis:** 153 of 168 distinct Swagger rule checks are covered: 144 by active warnings from this rule; 9 more by sibling rules (`no-response-body` or `response-schema-problem`) that are `#suppress`ed in the spec. Remaining: 15 unresolved legacy modeling or contract cases. Suppressed sibling-rule warnings are counted here when captured in the inspected projects, not in the rule's active warning total.

See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

`Raw / grouped` shows total Swagger warnings / distinct operation checks (one check = Swagger rule + project + Swagger file + route + compared schemas). The TypeSpec column includes warnings from `no-response-body` and `response-schema-problem` that fire before `#suppress` directives in the specs. Checks that share a single warning are grouped so no warning is double-counted.

| Difference (with evidence) | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | analysis |
| --- | --- | --- | --- |
| [Empty 200 response (already caught by no-response-body, suppressed in spec)](../../gap-analysis.md#body-policy-owner) | 15 / 1 | 1 | Already caught by `no-response-body` (currently `#suppress`ed in the spec); do not duplicate here. |
| [PUT sends or returns a list/collection instead of a single resource](../../gap-analysis.md#custom-collection-request) | 2 / 2 | 0 | Bulk/collection PUT, not single-resource replacement; needs spec-owner confirmation. |
| [Custom action-like PUT whose input is a command payload, not the parent resource](../../gap-analysis.md#custom-command-request) | 2 / 2 | 0 | Custom command PUT on a parent resource; do not assume every `@put` action takes the parent resource. |
| [Custom PUT template missing resource create/update registration](../../gap-analysis.md#custom-lifecycle-registration) | 3 / 3 | 0 | Custom PUT missing create/update registration; 3 specs have compatibility-checked fixes in draft #47952. |
| [Operation registered against parent resource instead of child/result model](../../gap-analysis.md#parent-canonical-association) | 3 / 3 | 0 | Legacy operation registered on parent resource instead of child/result model; fix spec registration. |
| [Unregistered PUT using a discriminated subtype of the response resource](../../gap-analysis.md#supported-polymorphism) | 1 / 1 | 0 | Unregistered PUT using a discriminated subtype; add proper resource registration while keeping polymorphism. |
| [PUT on non-resource DTOs with different request and response models](../../gap-analysis.md#unregistered-entity-request) | 34 / 4 | 0 | Four legacy PUTs on non-resource DTOs; review models/visibility instead of adding a generic schema comparator. |

**Raw-count reconciliation:** `212 - 153 = 59 = (+14) + (+2) + (+2) + (+3) + (+3) + (+1) + (+34)`. The other 152 Swagger and 152 TypeSpec warnings match 1-for-1. See [per-check counts](../../diagnostic-count-components.json) and [per-project differences](../../project-differences.md).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Resolved createOrUpdate PUT at each resource scope | Covered | Each resolved resource checks its PUT request body against `resource.type` once per operation/resource pair. [Evidence](../../gap-analysis.md#member-put-request-response-scheme-arm). |
| Missing/void, multipart, and file PUT requests | Covered | Absent/void requests emit `missingRequest`; multipart and `Http.File` PUT requests emit `requestMismatch`. [Evidence](../../gap-analysis.md#member-put-request-response-scheme-arm). |
| Unregistered, command, collection or wrong-parent contracts | Partial / unresolved | HTTP PUT alone does not establish a canonical resource. Separate compatibility-gated spec fixes are safer than a global structural comparator. [Evidence](../../gap-analysis.md#member-put-request-response-scheme-arm). |

## NOTES

- **Inputs:** Assessed source `f346acddb`, core `3afe635c9`, specs `2cd3c5dd6`. Fresh source-program execution against retained latest-version Swagger; not universally version-aligned defects. [Provenance and recovery](../../evidence-details.md).
- **Counting:** Distinct callbacks are retained; shared diagnostics can contribute to several member notes and must not be summed. Suppression capture is not an exhaustive corpus scan. [Component accounting](../../diagnostic-count-components.json).
- **Validation:** [Assessed source and runtime gates](../../validation.json); [current head CI, separate from historical results](../../evidence-details.md#validation-and-ci).

[Pinned Swagger implementation](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/packages/rulesets/src/spectral/functions/put-request-response-scheme.ts). [Shared provenance, controls, recovery and replay](../../evidence-details.md). [Exact targets](../../instance-correspondence.md).
