# Migration report: `ApiVersionParameterRequired`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`ApiVersionParameterRequired`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/api-version-parameter-required.md).
- **TypeSpec rules:** Primary [`use-api-version`](https://github.com/Azure/typespec-azure/blob/bbc1bf77bfaf1c7eddd390b981c31b6c48620b84/packages/typespec-azure-resource-manager/src/rules/use-api-version.ts); separately assessed [`operation-missing-api-version`](https://github.com/Azure/typespec-azure/blob/3d9ae7c2415615c9e7bf568088bc3d9bec42d906/packages/typespec-azure-core/src/rules/operation-missing-api-version.ts).
- **Implementation PR:** [Azure/typespec-azure#6488](https://github.com/Azure/typespec-azure/pull/6488)

Coverage and comparison cells use **only the ARM owner at original PR6488 head**.
[Core PR6486](core-assessment.md) is an independent head/slice, not a second fix
tested in the ARM candidate. Both packets captured both owners: each has 31 ARM
plus one Core diagnostic, not a combined 64-warning candidate.

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |     Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | -------------: | -------------------------: | ---------------------------: |
|                              0 |        14 confirmed; 17 pending | Not applicable |                          6 |                            8 |

## Why diagnostic counts differ

The primary TypeSpec group is `(project, actual source operation, exact path,
method, common-parameter check)`. Fourteen ARM events have an actual retained API
operation and matching API-version parameter metadata; all those APIs already
have a required string query named `api-version`. They violate the stricter
documented common-origin requirement, not the original missing-query predicate.
Seventeen other source groups have no retained API operation and need
applicability/selection review. Four of those appear in selected HTTP metadata,
which alone does not prove Swagger emission.

The actual Swagger function checks exact parameter name and `in: query`, with
a path-level short circuit and first method-parameter match. It does not check
requiredness, string type or common source origin. The 14 retained APIs happen
to have required string queries; that witness is stronger than the original
executable predicate, not an extra original check.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                                                                            |
| -------------------------------- | ------: | -------: | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |       0 |        0 | No observed Swagger violations; no positive corpus recall denominator. Controls do not turn this into 100% recall.                                                                     |
| Swagger False positives          |       0 |        - | No captured original-rule findings.                                                                                                                                                    |
| TypeSpec False Positives         |       - |        0 | Zero confirmed subtotal among the 14 API common-origin findings. The 17 source-only applicability decisions remain pending, not accepted as valid or false positive.                   |
| Functional issues                |       0 |        0 | No confirmed missing required query on a retained API. Header/query and Core authored-name/type boundaries remain explicit below.                                                      |
| TypeSpec Improvements            |       - |       14 | Actual APIs use non-common-origin parameters despite a compliant required query. This is stronger source-model enforcement, not Swagger baseline recall.                               |
| Grouped cases (all observations) |       0 |       31 | Primary ARM owner only: 14 confirmed API groups plus 17 source-only pending groups. The Core companion warning shares one of these operation groups and is not added again.            |
| Raw diagnostics                  |       0 |       14 | Comparable retained-API ARM slice: zero configured plus 14 suppressed. Preserve all 31 ARM suppressed source events and the separate one Core companion in the packet's unfiltered 32. |

Matching grouped totals do not imply individual diagnostics pair, and shared keys
do not establish operation-level, path-level, or API-version-level parity.

## One-sided cases

There are zero Swagger-only and 31 primary ARM source-only observed groups.
The classification separates confirmed additional API enforcement from source
operations outside the retained comparison. Pending validity is not a new
functional defect count.

| Disposition                                                                                                 | Swagger-only |                                    TypeSpec-only |
| ----------------------------------------------------------------------------------------------------------- | -----------: | -----------------------------------------------: |
| **Swagger False positives**                                                                                 |            0 |                                                0 |
| **TypeSpec False Positives**                                                                                |            0 |                                                0 |
| **Functional issues - Swagger**                                                                             |            0 |                                                0 |
| **Functional issues - TypeSpec**                                                                            |            0 |                                                0 |
| **TypeSpec Improvements**                                                                                   |            0 |                                               14 |
| &nbsp;&nbsp;Required query present, but standard CommonTypes.ApiVersionParameter origin absent              |            0 | [14](cases.md#retained-api-common-origin-checks) |
| **Needs investigation**                                                                                     |            0 |                                                0 |
| **Outside comparison scope**                                                                                |            0 |                                               17 |
| &nbsp;&nbsp;Client/back-compatible source routes without retained emitted operations; applicability pending |            0 |            [17](cases.md#source-only-operations) |
| **Total (unique observed cases)**                                                                           |        **0** |                                           **31** |

The source capture has an `api-version` query in 30 of 31 ARM groups. Storage's
customized source helper has none, but has no retained API counterpart either.
It must not be reported as a confirmed missed Swagger API query check.

The KeyVault subscription resource LIST has an explicit
`@query("api-version")` parameter named `` `api-version` `` with literal type
`"2015-11-01"`, `@apiVersion(false)` and `x-ms-api-version: false`. ARM reports
its non-common origin; Core reports its authored-name/Scalar-name mismatch.
These are different predicates on one operation, not two missing API queries.
The fixed foreign-version exception and Core's desired contract remain owner
decisions in the [separate Core assessment](core-assessment.md).

## Function-level coverage

| Swagger behavior                               | TypeSpec outcome and limit                                                                                                                                                                                                                                                                                     |
| ---------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Required `api-version` query on API operations | **No positive corpus recall measurement.** All 14 retained APIs in the primary warning slice have that required string query; the warning measures stricter origin. ARM source has no independent query-kind/wire-name/requiredness predicate.                                                                 |
| Standard ARM common parameter                  | **Implemented stricter source policy.** Exactly one scalar property must trace through source-property ancestry to model `ApiVersionParameter` in `Azure.ResourceManager.CommonTypes`. It does not separately check builtin-string identity, query ordering or the serialized name.                            |
| Header-only parameters                         | **Plain header rejected in executed ARM control.** It has no common origin. That does not prove every authorable common-origin/header mutation is independently checked; no broader header equivalence/exemption is approved.                                                                                  |
| Core apiVersion name/string/namespace behavior | **Separate narrower owner.** PR6486 checks versioned operations, authored name `apiVersion`, Scalar kind and type name `string`; it does not check query/wire name or requiredness. A string-derived scalar with another name differs from this literal-name test; builtin namespace identity is not enforced. |
| Unversioned and template declarations          | **Different scoped owners.** Core bypasses unversioned operations. Each PR adds its own declaration/instance and generic-interface guard, with concrete alias/inherited controls. The ARM head does not contain the Core guard repair and vice versa.                                                          |
| SDK/source-only and API-version selection      | **Pending applicability.** Actual selected HTTP/source associations are candidate evidence only. Seventeen primary source groups have no retained emitted path/method, including four policy-by-ID operations present in selected HTTP metadata.                                                               |

## Notes

- **Count basis:** Primary ARM owner at PR6488: 31 distinct source operation groups, 14 confirmed applicable API common-origin violations and 17 applicability-pending source-only groups. The packet's one Core warning overlaps one ARM operation and is not added to primary groups. [Primary ledger](runs/refresh-20261228-pr6488/analysis.json).
- **TypeSpec impact and files:** 6 compiling projects have scoped observed configured or captured suppressed diagnostics; 8 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4342` is retained only as historical assessment provenance, not as an impacted-file count.
- **Percentage:** Not applicable: zero observed valid Swagger baseline findings. Executed positive/compliant controls establish bounded source behavior, not corpus recall.
- **Difference:** Valid primary grouped bounds `0 - 31 .. 0 - 14 = -31 .. -14`; not 32 combined source defects or an API missing-query count.
- **Raw difference:** Comparable API ARM slice `0 - 14 = -14`; unfiltered ARM source `0 - 31 = -31`. The primary packet's 32 diagnostics are 31 ARM plus one separate Core warning. The independent Core-head packet also has 32; these totals are never summed. [Head slices](head-slices.json).
- **Population scope:** Both independent captures assessed 490/490 frozen ARM projects with zero metadata/version/HTTP errors. Specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`; retained baseline identity `7eebd1aed4f40d8305c29be3ecbf6b4ee4585db2f4b3b1b4fe5c800fac7583d8`. No Swagger generation.
- **Revisions and run policy:** Primary candidate `bbc1bf77bfaf1c7eddd390b981c31b6c48620b84` / PR6488; separate Core candidate `3d9ae7c2415615c9e7bf568088bc3d9bec42d906` / PR6486. Each uses core `b2a2faf41ffed43c2cb790c14691709c2b090c2a`, compiler `1.19.0`, ARM `0.75.1`, source/target-only/frozen-reference with suppression capture. Runtime 2,162.00 seconds and 2,043.15 seconds respectively, each under 3,600; normal default activation not assessed.
- **Validation:** Nine focused ARM tests at PR6488 and eight focused Core tests at PR6486 passed. Each head has six canonical/instrumented positive/compliant/suppressed compilations, exact event reconciliation and source/HTTP/AST invariants; its own 15 installed payloads and full baseline-before/after checks passed. No new capture/compilation by this author. Public download/replay, PR-wide CI and acceptance remain pending/not assessed.
- **Evidence:** [Primary manifest](runs/refresh-20261228-pr6488/manifest.json), [primary validation](runs/refresh-20261228-pr6488/validation.json), [Core manifest](runs/refresh-20261228-pr6486/manifest.json), [Core validation](runs/refresh-20261228-pr6486/validation.json), [cases and decisions](cases.md), [separate Core analysis](core-assessment.md) and existing [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438). Frozen historical 32-count reports are not relabeled as either new head or a candidate containing both fixes.
