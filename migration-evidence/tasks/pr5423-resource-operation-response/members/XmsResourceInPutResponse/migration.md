# XmsResourceInPutResponse migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/arm-resource-operation-response` is assessed against [`XmsResourceInPutResponse`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/xms-resource-in-put-response.md). Original migration linter PR: [Azure/typespec-azure#5423](https://github.com/Azure/typespec-azure/pull/5423).

## 2. Coverage

All 487 frozen projects succeeded; none failed or was unassessed. Counts are individual diagnostics attributed to this member's actual comparison, not the shared rule's full output. Captured suppressed findings are included only in the inspected affected union.

| Count | Swagger linter | TypeSpec linter |
| --- | --- | --- |
| Reported diagnostics | 155 | 39 |

The TypeSpec total comprises 39 corresponding configured diagnostics and 0 corresponding captured suppressed diagnostics. Other members and different canonical/source-version policies are not credited to this member. [Inclusion, exclusions and original callbacks](../../instance-correspondence.md).

**Analysis:** 39 of 57 distinct Swagger rule checks are covered: 39 by active warnings from this rule. Remaining: 18 PUT operations omitted by `resolveArmResources`. Suppressed sibling-rule warnings are counted here when captured in the inspected projects, not in the rule's active warning total.

See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

`Raw / grouped` shows total Swagger warnings / distinct operation checks (one check = Swagger rule + project + Swagger file + route + compared schemas). The TypeSpec column includes warnings from `no-response-body` and `response-schema-problem` that fire before `#suppress` directives in the specs. Checks that share a single warning are grouped so no warning is double-counted.

| Difference (with evidence) | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | analysis |
| --- | --- | --- | --- |
| [PUT operations omitted by resolveArmResources (Network, Compute, GuestConfiguration, SQL)](../../gap-analysis.md#resolver-operation-gap) | 116 / 18 | 0 | Operations not returned by `resolveArmResources` (Network, Compute, GuestConfiguration, SQL); tracked in #5995. |

**Raw-count reconciliation:** `155 - 39 = 116 = (+116)`. The other 39 Swagger and 39 TypeSpec warnings match 1-for-1. See [per-check counts](../../diagnostic-count-components.json) and [per-project differences](../../project-differences.md).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| Resolver-exposed ARM PUT, every body-bearing 200 and 201 | Covered | Actual response ancestry must have resource-base metadata or a true custom-resource option. Registration and virtual/custom declaration presence alone do not qualify. A canonical response warning avoids a duplicate response warning. [Evidence](../../gap-analysis.md#member-xms-resource-in-put-response). |
| Custom resource options and inherited markers | Covered native metadata contract | False without a qualifying ancestor is rejected; a true ancestor remains sufficient through a false child. The linter does not read extensions or simulate emitted Swagger. [Evidence](../../gap-analysis.md#member-xms-resource-in-put-response). |
| Absent/void body and non-PUT operations | Outside this check | Body/status rules own absent bodies; the added resource-identity check applies only to PUT. [Evidence](../../gap-analysis.md#member-xms-resource-in-put-response). |
| PUTs omitted by resolveArmResources | Missing | Marker-ineligible annotated PUTs are absent from both resolver collections. Fresh metadata retains every affected Network, Compute, GuestConfiguration and SQL context. Issue #5995 tracks the mechanism; there is no fallback enumeration. [Evidence](../../gap-analysis.md#member-xms-resource-in-put-response). |

## NOTES

- **Inputs:** Assessed source `f346acddb`, core `3afe635c9`, specs `2cd3c5dd6`. Fresh source-program execution against retained latest-version Swagger; not universally version-aligned defects. [Provenance and recovery](../../evidence-details.md).
- **Counting:** Distinct callbacks are retained; shared diagnostics can contribute to several member notes and must not be summed. Suppression capture is not an exhaustive corpus scan. [Component accounting](../../diagnostic-count-components.json).
- **Validation:** [Assessed source and runtime gates](../../validation.json); [current head CI, separate from historical results](../../evidence-details.md#validation-and-ci).

[Pinned Swagger implementation](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/packages/rulesets/src/spectral/functions/with-xms-resource.ts). [Shared provenance, controls, recovery and replay](../../evidence-details.md). [Exact targets](../../instance-correspondence.md).
