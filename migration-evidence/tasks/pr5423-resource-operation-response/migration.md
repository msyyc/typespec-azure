# ARM PUT and resource-response migration

## 1. Scope

The TypeSpec linter `@azure-tools/typespec-azure-resource-manager/arm-resource-operation-response` is assessed against [`PutRequestResponseSchemeArm`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/put-request-response-scheme-arm.md), [`ConsistentResponseSchemaForPut`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/consistent-response-schema-for-put.md), [`XmsResourceInPutResponse`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/xms-resource-in-put-response.md), and [`PutGetPatchResponseSchema`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/put-get-patch-response-schema.md). Original migration linter PR: [Azure/typespec-azure#5423](https://github.com/Azure/typespec-azure/pull/5423).

## 2. Coverage

Assessed across all **487 / 487** frozen ARM specs at source `f346acddb` (`0` failures, `0` unassessed). Reported diagnostics are individual occurrences scoped to the four Swagger linter rules above (excluding `84` unrelated TypeSpec-only warnings from this rule such as missing PUT requests, other canonical mismatches, or older API versions), plus `17` `#suppress`ed sibling warnings from `no-response-body` and `response-schema-problem` captured across the inspected affected project union (suppression inspection covers the affected project union, not all 487 projects).

| Count | Swagger linter | TypeSpec linter |
| --- | ---: | ---: |
| Reported diagnostics | 433 | 201 |

**Analysis:** **Assessed coverage:** The `201` scoped TypeSpec linter diagnostics comprise `184` active warnings (`268` total active minus `84` excluded) plus `0` active and `17` captured `#suppress`ed sibling warnings from `no-response-body` / `response-schema-problem` ([full warning inventory](instance-correspondence.md), [per-check counts](diagnostic-count-components.json)). The single-pass implementation checks resolved `createOrUpdate` PUT requests/responses (including rejecting multipart and `Http.File` PUT bodies with `requestMismatch`), GET/PUT/PATCH/LIST responses, and PUT resource markers across `createOrUpdate`, legacy `actions` (`26` findings), and `providerOperations` (`10` findings) while excluding non-PUT buckets ([marker-policy details](marker-analysis.md), [resolver history](resolver-analysis.md)). Across the 487 projects, TypeSpec covers **209 of 277 distinct Swagger check contexts** (one check = Swagger rule + project + Swagger file + route + compared schemas). The remaining `68` contexts consist of `15` confirmed Swagger linter bugs on identical `$ref` schemas, `19` bodyless `202`/`204` or list-envelope overchecks recommended not to port, `18` PUTs omitted by `resolveArmResources` ([#5995](https://github.com/Azure/typespec-azure/issues/5995)), and `16` legacy modeling/contract cases. LIST/PATCH-only resources omitted by `resolveArmResources` ([#5994](https://github.com/Azure/typespec-azure/issues/5994)) remain outside traversal.

See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ) and [per-rule gap details](gap-analysis.md).

## 3. Why diagnostic counts differ

`Raw / grouped` shows total Swagger linter diagnostics / distinct operation check contexts (one check = Swagger rule + project + Swagger file + route + compared schemas). Both columns use section 2's inclusion and suppression scope, including pre-suppression warnings from `no-response-body` and `response-schema-problem` in the inspected affected projects. Checks sharing one warning are grouped so no warning is double-counted.

| Difference (with evidence) | Swagger diagnostics (raw / grouped) | TypeSpec diagnostics for the same check | analysis |
| --- | --- | ---: | --- |
| [Empty 200 response (caught by `no-response-body`, suppressed in spec)](gap-analysis.md#body-policy-owner) | 46 / 18 | 9 | Covered by `no-response-body` (currently `#suppress`ed in spec); do not duplicate here. |
| [Swagger linter compares bodyless 202/204 responses as schema mismatches](gap-analysis.md#bodyless-comparator-overreach) | 15 / 15 | 0 | Recommend not porting: 202/204 responses have no body; status rules own valid status codes. |
| [Swagger linter compares list envelope to resource item model (same item type)](gap-analysis.md#collection-comparator-overreach) | 4 / 4 | 0 | Recommend not porting: Swagger linter compares wrapper name to item name even when item types match. |
| [Count difference on already-caught issues](gap-analysis.md#corroborated-count-only) | 1 / 1 | 2 | Already covered by TypeSpec linter; raw counts differ only because Swagger fires multiple times or two TypeSpec rules both report the issue. |
| [PUT and GET return genuinely different models (Automation SyncJob)](gap-analysis.md#cross-method-entity-contract) | 1 / 1 | 0 | Genuine PUT/GET difference in Automation SyncJob; confirm service intent rather than adding a structural matcher. |
| [PUT sends or returns a list/collection instead of a single resource](gap-analysis.md#custom-collection-request) | 2 / 2 | 0 | Bulk/collection PUT, not single-resource replacement; needs spec-owner confirmation. |
| [Custom action-like PUT whose input is a command payload, not the parent resource](gap-analysis.md#custom-command-request) | 2 / 2 | 0 | Custom command PUT on a parent resource; do not assume every `@put` action takes the parent resource. |
| [Custom PUT template missing resource create/update registration](gap-analysis.md#custom-lifecycle-registration) | 3 / 3 | 0 | Custom PUT missing create/update registration; 3 specs have compatibility-checked fixes in draft #47952. |
| [Operation registered against parent resource instead of child/result model](gap-analysis.md#parent-canonical-association) | 3 / 3 | 0 | Legacy operation registered on parent resource instead of child/result model; fix spec registration. |
| [PUT operations omitted by `resolveArmResources` (Network, Compute, GuestConfiguration, SQL)](gap-analysis.md#resolver-operation-gap) | 116 / 18 | 0 | Missing coverage for operations not returned by `resolveArmResources`; tracked in #5995. |
| [Unregistered PUT using a discriminated subtype of the response resource](gap-analysis.md#supported-polymorphism) | 1 / 1 | 0 | Unregistered PUT using a discriminated subtype; add resource registration while keeping polymorphism. |
| [PUT on non-resource DTOs with different request and response models](gap-analysis.md#unregistered-entity-request) | 34 / 4 | 0 | Four legacy PUTs on non-resource DTOs; review models/visibility instead of adding a generic schema comparator. |
| [Swagger linter bug: reports identical 200 and 201 `$ref` schemas as different](gap-analysis.md#upstream-identity-bug) | 15 / 15 | 0 | Confirmed Swagger linter bug (`!==` on resolved objects for identical `$ref`s); intentionally not ported. |

**Raw-count reconciliation:** `433 - 201 = 232 = (+37) + (+15) + (+4) + (-1) + (+1) + (+2) + (+2) + (+3) + (+3) + (+116) + (+1) + (+34) + (+15)`. The other `190` Swagger linter and `190` TypeSpec linter warnings match 1-for-1. See [per-check counts](diagnostic-count-components.json) and [per-project differences](project-differences.md).

## 4. Function-level coverage

| Behavior | Result | analysis |
| --- | --- | --- |
| PUT request body matches resolved resource | Covered for resolved resources | Compares the effective PUT request body against `resource.type` for each resolved scope; rejects absent/void (`missingRequest`), multipart, and `Http.File` bodies (`requestMismatch`). [Request checks](members/PutRequestResponseSchemeArm/migration.md). |
| GET / PUT / PATCH / LIST responses match resolved resource | Covered for resolved resources | Checks actual 2xx response bodies and list item types against `resource.type`, allowing discriminated subtypes/supertypes. [PUT 200/201](members/ConsistentResponseSchemaForPut/migration.md), [GET/PUT/PATCH/LIST](members/PutGetPatchResponseSchema/migration.md). |
| PUT 200 and 201 responses are marked Azure resources | Covered for `createOrUpdate`, legacy `@put` actions, and provider PUTs | Requires `CommonTypes.Resource` ancestry or `CustomAzureResource<true>` (inherited true markers accepted); skips duplicate warning if canonical check already failed. [Marker checks](members/XmsResourceInPutResponse/migration.md). |
| Multi-scope resources, equal bodies, bodyless responses | Covered controls | Checks each resource scope independently; leaves bodyless 202/204 and status-code enforcement to sibling rules. [Validation](validation.json). |
| Operations omitted by `resolveArmResources` & legacy contracts | Missing / unresolved | LIST/PATCH-only resources (#5994) and annotated PUTs on incomplete custom resources (#5995) are omitted by `resolveArmResources`. Unregistered DTOs and custom command/bulk PUTs need spec-owner review. [Resolver omissions](gap-analysis.md#resolver-operation-gap), [legacy contracts](gap-analysis.md#unresolved-contracts). |

## NOTES

- **Inputs:** Report-only rewrite reusing verified observations at source `f346acddb`, core `3afe635c9`, frozen specs `2cd3c5dd6` (pinned latest-version Swagger baseline + ARM staging supplement; no Swagger regeneration). [Provenance and recovery](evidence-details.md#assessment-boundary).
- **Counting evidence:** Active warnings, exclusions, and pre-suppression sibling warnings (inspected across the affected project union, not all 487 projects) are preserved in [instance-correspondence.md](instance-correspondence.md) and [diagnostic-count-components.json](diagnostic-count-components.json).
- **Validation:** Unit tests, build, lint, docs, injected controls, and 487-project corpus results are recorded in [validation.json](validation.json). [Recovery & CI limits](evidence-details.md#validation-and-ci).
- **Follow-ups:** [Public suppression PR #48087 (draft)](https://github.com/Azure/azure-rest-api-specs/pull/48087), [private draft companion (access required)](https://github.com/Azure/azure-rest-api-specs-pr/pull/31526), and [draft registration PR #47952](https://github.com/Azure/azure-rest-api-specs/pull/47952) are tracked separately and not counted in frozen results. [Companion details](companion-suppressions.md).
