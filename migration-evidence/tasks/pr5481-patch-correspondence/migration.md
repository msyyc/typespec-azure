# PatchPropertiesCorrespondToPutProperties migration

## 1. Scope

The TypeSpec linter
`@azure-tools/typespec-azure-resource-manager/arm-resource-patch` is assessed
against Swagger linter
[`PatchPropertiesCorrespondToPutProperties`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/patch-properties-correspond-to-put-properties.md).
Original migration linter PR: [Azure/typespec-azure#5481](https://github.com/Azure/typespec-azure/pull/5481).

## 2. Coverage

**All 487 ARM projects succeeded; 0 failed or unrun projects.** The comparison
counts individual findings, not equivalent defects. The TypeSpec linter emitted
210 configured warnings: **185 correspondence/resource-input findings** below
and **25 excluded existing body/tags-policy warnings** (23 missing tags and two
non-object bodies). The reported total adds **one captured suppressed
missing-body finding** from actual registered execution in a two-project
inspection. Suppression capture is limited to that subset, not exhaustive
across the corpus. Separate source-reexecution probes are not configured findings;
[scope and exclusion ledger](resource-20261201/assessment.md#counting-and-suppression).

| Count                | Swagger linter | TypeSpec linter |
| -------------------- | -------------: | --------------: |
| Reported diagnostics |          1,314 |             186 |

**Analysis:** the TypeSpec linter now checks **associated resource inputs, not
the actual PUT request**. It reports 182 membership/updateability findings, one
type finding and three missing/empty-body findings, including the suppressed
callback. One shared type warning
addresses three of the formerly omitted identity-map records; the other
**29 value/constraint records remain without a corresponding value warning**.
The removed 19 format/bounds warnings are not restored.

The redesign accepts four formerly reported PUT-only distinctions, represented
by six retained Swagger occurrences, and consolidates 32 former leaf warnings
into seven ancestor warnings. It also checks additional resource paths,
including input-only customizations absent from the resource model. These are
real policy changes, not evidence that every additional warning identifies an
invalid API. Historical source declarations and selected Swagger versions still
differ; all-version shape evaluation remains deferred to
[#5875](https://github.com/Azure/typespec-azure/issues/5875).
Comparable-defect totals and coverage percentages are not established.
See [Why diagnostic counts differ](#3-why-diagnostic-counts-differ).

## 3. Why diagnostic counts differ

Swagger compares whole leaf schemas with
[`_.isEqual`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/packages/rulesets/src/spectral/functions/patch-properties-correspond-to-put-properties.ts#L15-L70);
the TypeSpec linter checks updateable resource paths and narrow type assignment.
The rows partition diagnostic occurrences by the **check being assessed**,
not equivalent defects. A metadata-schema warning and a resource-input warning
may concern related source without testing the same condition. The 148/182 row
compares related membership-check families, not a one-to-one diagnostic match.
The [complete project/target differences](resource-20261201/differences.md)
retain opposing project differences and every individual finding.

| Difference (with evidence)                                                                                                        | Swagger diagnostics | TypeSpec diagnostics for the same check | analysis                                                                                                                                                                                                                                                                                |
| --------------------------------------------------------------------------------------------------------------------------------- | ------------------: | --------------------------------------: | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Metadata/request-schema overchecks](gap-investigation.md#assessed-diagnostic-records)                                            |               1,132 |                                       0 | **Do not port schema equality.** Includes description-only differences; a related resource-input warning belongs to the membership row instead.                                                                                                                                         |
| [Remaining value/constraint checks](resource-20261201/assessment.md#value-boundary)                                               |                  29 |                                       0 | **Not migrated:** format/bounds and collection-object comparison remain outside this simpler policy. Other membership warnings do not cover those values.                                                                                                                               |
| [Three identity-map occurrences](resource-20261201/assessment.md#identity-map-example)                                            |                   3 |                                       1 | **Narrow type check covered:** three operations share one `Record<unknown>` declaration; not three distinct TypeSpec diagnostics.                                                                                                                                                       |
| [Missing PATCH body](resource-20261201/assessment.md#body-checks)                                                                 |                   2 |                                       2 | **Covered:** ProviderHub reports; Quota's authored suppression is observed in an actual registered callback in the inspected subset.                                                                                                                                                    |
| [Resource versus PUT membership, source selection and reporting](resource-20261201/assessment.md#membership-policy-and-reporting) |                 148 |                                     182 | **Changed policy/granularity:** includes accepted/non-leaf Swagger targets, stricter resource paths and updateability, 32-to-seven ancestor consolidation, four accepted PUT-only distinctions, and source-version differences. Model/policy owners must judge intentional asymmetries. |
| [Empty PATCH input](resource-20261201/assessment.md#body-checks)                                                                  |                   0 |                                       1 | **Retain:** NetApp's body exists but has no updateable properties; seek the model owner's correction.                                                                                                                                                                                   |

**Raw-count reconciliation: 1,314 - 186 = 1,132 + 29 + (3 - 1) + (2 - 2) + (148 - 182) - 1 = 1,128.**
The exclusion ledger separately retains all 25 mixed-rule warnings.
The [project accounting](resource-20261201/analysis.json) records signed,
absolute and relative differences; opposite project gaps do not prove parity.

## 4. Function-level coverage

| Behavior                                                                            | Result                        | analysis                                                                                                                                                                                                                               |
| ----------------------------------------------------------------------------------- | ----------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Associated ARM resource membership, nested/encoded paths and updateability          | Covered under resource policy | Ordinary object paths and ancestor visibility are checked; recursion and authored-target deduplication are retained. [Policy, examples and tests](resource-20261201/assessment.md#membership-policy-and-reporting).                    |
| Actual PUT input, per-PUT visibility and unassociated HTTP pairs                    | Not migrated by this redesign | Update-only resource members can pass despite a narrower PUT; input-only customizations can fail despite a compatible PUT. [Concrete tradeoffs](resource-20261201/assessment.md#actual-put-tradeoff).                                  |
| Missing/empty associated PATCH input                                                | Covered                       | ProviderHub and NetApp report; Quota's suppressed callback is captured during actual registered execution. [Body evidence](resource-20261201/assessment.md#body-checks).                                                               |
| Basic scalar/literal and primitive collection values                                | Narrowly covered              | Compatible standard-base scalars, partial ordinary objects and property/map resets pass; incompatible primitive values and nonnullable-array null elements fail. [Type regressions](resource-20261201/assessment.md#type-regressions). |
| Formats, bounds, full enum/encoding contracts and nested collection-object contents | Not fully migrated            | No replacement constraint/schema solver; 29 retained value records have no corresponding value warning. [Boundary](resource-20261201/assessment.md#value-boundary).                                                                    |
| API-version-specific names, input shapes and availability                           | Deferred                      | The source program is not projected to the selected Swagger version; the historical 13 source findings are not credited as selected-version defects. [Version evidence](resource-20261201/assessment.md#version-selection).            |

## NOTES

- **Inputs:** assessed source [`56f741591`](https://github.com/Azure/typespec-azure/commit/56f741591963f549cd37ec557372d47fb1ad73a8),
  specs `2cd3c5dd6`, core `41e2a4e70`, tooling `cbed1dfbb`;
  [exact closure and execution](resource-20261201/task.json).
  This is a fresh TypeSpec run against the unchanged sealed Swagger baseline
  and staging supplement, with no Swagger regeneration.
- **Counting evidence:** [configured findings, scoped ledger and both project directions](resource-20261201/analysis.json);
  [source-observation reuse and suppression limits](resource-20261201/assessment.md#counting-and-suppression).
  The 80 exact same-runtime historical shadows cover observed-positive and
  retained-record projects, not every zero/zero project.
- **Validation:** 54 canonical tests, build, production typecheck, root
  lint/format, Chronus coverage, 19 injected controls, 37 applicable portable
  controls and actual published examples (one/zero intended warnings, no compiler
  errors) passed. An ad hoc broad test-config typecheck failed in unchanged
  unrelated inputs and is not reported as passing.
  [Receipts and portable replay](replay.md).
- **Follow-ups:** public [suppression proposal #48325](https://github.com/Azure/azure-rest-api-specs/pull/48325)
  remains historical consumer evidence, not refreshed validation of this policy.
  [Original public proposal analysis](companion-20261118/analysis.md).
  [Private consumer suppression PR](https://github.com/Azure/azure-rest-api-specs-pr/pull/31523)
  (private; access required) is also a proposal, not a passing-CI or landing outcome.
