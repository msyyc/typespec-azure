# Migration report: `arm-no-record`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/fcd090e4749c749c59bd8c8de33572ecae723e58/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`AvoidAdditionalProperties / RPC-Policy-V1-05, RPC-Put-V1-23`](https://github.com/Azure/azure-openapi-validator/blob/55717c46eebaa1e25b403510c9f131f3aaa395e9/packages/rulesets/src/spectral/az-arm.ts#L304-L321), [original requirement](https://github.com/Azure/azure-openapi-validator/blob/55717c46eebaa1e25b403510c9f131f3aaa395e9/docs/avoid-additional-properties.md).
- **TypeSpec rule:** [`@azure-tools/typespec-azure-resource-manager/arm-no-record`](https://github.com/Azure/typespec-azure/blob/5c78ca491d810a3fbefbcd8e4fc43b76031c82a4/packages/typespec-azure-resource-manager/src/rules/arm-no-record.ts).
- **Implementation PR:** [Azure/typespec-azure#6460](https://github.com/Azure/typespec-azure/pull/6460)
- **Enablement PR:**

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |                                     Percentage | TypeSpec impacted projects | TypeSpec spec files |
| -----------------------------: | ------------------------------: | ---------------------------------------------: | -------------------------: | ------------------: |
|     1,117 confirmed; 1 pending |                           1,070 | 99.10%-99.20% (predicate-aligned key coverage) |                        374 |               4,338 |

## Why diagnostic counts differ

Equivalent cases uses one shared unit: a reviewed connected group of confirmed
same-check source-to-wire edges within one project. Both columns count each
[overlap group](report-authoring/relationships-20261222/README.md#shared-overlap-groups)
once. Other grouped rows retain per-linter key units; only Raw diagnostics uses
occurrences. Grouping does not create additional matches or merge raw warnings.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                                                                                                                                                                                                                                                 |
| -------------------------------- | ------: | -------: | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |   1,059 |    1,059 | The same 1,059 confirmed overlap groups appear in both columns. Their 1,108 Swagger keys, 1,061 TypeSpec keys and 1,110 recorded edges retain source/emission multiplicity separately. All 83 formerly unmatched valid dictionary keys have counterparts.                                                                                                   |
| Swagger False positives          |       3 |        - | Each Compute root references shared `CloudError`, but no reference chain reaches the reported shared `UserAssignedIdentities` definition. These are dependency-only false positives, not missing API dictionary warnings.                                                                                                                                   |
| TypeSpec False Positives         |       - |        0 | No false-positive-only group is confirmed. Four valid groups also contain 25 copied-owner occurrences whose warning policy still needs review. The 837 scope exclusions are not automatically incorrect TypeSpec warnings.                                                                                                                                  |
| Functional issues                |      10 |        0 | Ten observed unpaired Swagger check keys need a functional/policy disposition: nine literal-name checks not independently enforced by the value-type rule, plus one reachable external pricing key with an exception decision pending. No same-predicate TypeSpec counterpart is captured for these keys. The pending key is not a confirmed valid finding. |
| TypeSpec Improvements            |       - |        9 | Eight Edge scalar/Record fields and one DataFactory generic union key retain concrete Record branches that the pinned Swagger emitter erases into untyped schemas. This is verified source enforcement, not nine extra Swagger findings.                                                                                                                    |
| Grouped cases (all observations) |   1,121 |    1,865 | `1,108 paired + 13 unpaired` and `1,061 paired + 804 unpaired` reconcile all keys. The unpaired sets now have explicit dispositions below, not open technical pairing work.                                                                                                                                                                                 |
| Raw diagnostics                  |   1,535 |    1,964 | TypeSpec retains 131 configured + 1,833 captured suppressed occurrences. The original scope ledger stays `1,113 included / 825 excluded / 26 pending`; its separate completed supplement is `1,127 / 837 / 0`. No original observation is deleted or relabeled as a new run.                                                                                |

Matching grouped totals do not imply individual diagnostics pair, and shared keys
do not establish operation-level, path-level, or API-version-level parity.
The percentage measures predicate-aligned Swagger keys, not the number of
shared overlap groups or individual-defect recall.

## One-sided cases

These are keys without a same-predicate edge, not automatically unique missing
or additional defects. All listed key-level technical questions are settled;
raw-occurrence owner bijections are not claimed. One external-contract policy
decision remains. These per-engine key counts are separate from the common
overlap-group unit used by Equivalent cases.

| Disposition                                                                                                                                                                        |                                                                                                           Swagger-only |                                                            TypeSpec-only |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------: | -----------------------------------------------------------------------: |
| **Literal-name checks not independently enforced**                                                                                                                                 |                                          **[9](report-authoring/assessment-20261222/README.md#literal-name-behavior)** |                                                                        0 |
| &nbsp;&nbsp;Network 1, SecurityInsights 2 and six other containing-map checks; the documented name predicate is separate from a value's dictionary type                            |                                                                                                                      9 |                                                                        0 |
| **Unreferenced shared dependency definitions**                                                                                                                                     |               **[3](report-authoring/relationships-20261222/README.md#resolve-fragments-not-entire-dependency-files)** |                                                                        0 |
| &nbsp;&nbsp;Compute, ComputeDisk and ComputeGallery load shared `CloudError`; their reported `UserAssignedIdentities` node is outside every resolved selected-root reference chain |                                                                                                                      3 |                                                                        0 |
| **Reachable external pricing schema: exception decision required**                                                                                                                 | **[1](report-authoring/relationships-20261222/README.md#a-nonempty-external-reference-is-not-an-authored-dictionary)** |                                                                        0 |
| &nbsp;&nbsp;BatchPricings has two raw hits at `Extension.additionalExtensionProperties`; the TypeSpec model body is empty, but its `@useRef` argument is not                       |                                                                                                                      1 |                                                                        0 |
| **Concrete source union branches erased by Swagger emission**                                                                                                                      |                                                                                                                      0 | **[9](report-authoring/relationships-20261222/source-only-unions.json)** |
| &nbsp;&nbsp;Eight Edge fields plus the generic DataFactory `Dfe<T>` key; actual selected serialized views are untyped, so no dictionary edge is manufactured                       |                                                                                                                      0 |                                                                        9 |
| **Captured keys outside the selected comparison policy**                                                                                                                           |                                                                                                                      0 |   **[795](report-authoring/relationships-20261222/case-ledger.json.gz)** |
| &nbsp;&nbsp;The prior 787 keys plus seven selected-API-unexposed keys and one `tags` exemption; source validity elsewhere is not denied                                            |                                                                                                                      0 |                                                                      795 |
| **Total (unique observed cases)**                                                                                                                                                  |                                                                                                                 **13** |                                                                  **804** |

The [resolved questions](report-authoring/relationships-20261222/README.md#remaining-questions-table-resolved)
explain each former pending case. ResourceConnector's explicit client-name
override produces `applianceListKeysResults`. DeploymentStacks' concrete
`Record<unknown>` fields are inline under `resourceConfigurationChanges`.
SDK-only alternate owners do not replace OpenAPI payload owners. Traversing
every derived ARM resource through a shared external base is not proof of API
exposure; the qualified selected graphs exclude that false route.

The complete original-policy raw-count difference is now calculable:

`1,535 - 1,127 = 330 + 83 + 5 + 2 + 2 + 2 - 2 + 6 + 2 + 3 - 25 = 408`.

The terms retain [SQL input repetition](evidence-details.md#sql-and-network)
`+330`, [Network input/LRO multiplicity](evidence-details.md#network) `+83`,
[DeviceRegistry Update/copy multiplicity](evidence-details.md#retained-special-groups)
`+5`, SecurityInsights literal-name checks `+2`, HCP Update views `+2`,
BatchPricings external observations `+2`, the twelve formerly pending projects
`190 - (178 + 14) = -2`, six other literal-name checks `+6`, two nested dictionary
nodes `+2`, three shared dependency matches `+3`, and
[RecoveryServicesBackup copied owners](evidence-details.md#copied-semantic-owners)
`-25`. These are preserved raw observations, not validity-adjusted totals.
The [all-project supplement](report-authoring/relationships-20261222/project-counts.json)
retains opposing project differences; cancellation does not prove equivalence.

## Function-level coverage

| Swagger behavior                                                                         | TypeSpec outcome and limit                                                                                                                                                                                                                                                                                                                                         |
| ---------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Truthy `additionalProperties` on dictionary schemas, including `{}` but not `false`      | **All 1,108 confirmed in-scope dictionary keys have recorded counterparts.** Actual source/emitter relationships replace the 83 missing pairings. This does not independently cover the different literal-name predicate.                                                                                                                                          |
| Literal field name `additionalProperties`                                                | **Not enforced independently.** The original documentation forbids the name even for scalar values; the selected rule only examines value types. The nine captured name checks remain visible. Whether to retain or retire that requirement needs an explicit policy decision. The scalar distinction is source reasoning, not a newly executed synthetic control. |
| Aliases, spreads, inheritance, arrays, resource-property templates and generic instances | **Covered for the assessed witnesses and retained C2 controls.** Actual resource owners, concrete type arguments, Update views and nested dictionary paths explain multiplicity. Same spelling or stripped generic names do not establish correspondence.                                                                                                          |
| Scalar/Record and concrete named generic unions                                          | **Nine valid source-only keys.** The emitter's unsupported-union branch returns an untyped schema. Exact selected source/serialized views are retained; this is not an unknown schema owner.                                                                                                                                                                       |
| Immediate-key exceptions and selected API exposure                                       | **Qualified exclusions.** EventHub's anonymous response binds to `EHNamespace.tags`. Selected graphs and SDK alternate-type evidence resolve all other pending source scopes. The original raw decisions remain preserved separately.                                                                                                                              |
| Predefined/shared references and opaque external models                                  | **Three dependency-only matches excluded; one policy decision remains.** Compute's shared identity definitions are unreferenced. BatchPricings' reachable pricing dictionary is real, but whether its sibling-contract reference is exempt needs the ARM/API owners' decision, not more compilation.                                                               |
| Copied owners and repeated inputs                                                        | **Preserved, not silently deduplicated.** Key validity is separate from raw warning multiplicity. Four previously reviewed groups still contain 25 additional copied-owner warnings whose diagnostic policy is not automatically approved.                                                                                                                         |

## Notes

- **Count basis:** Swagger keys are `(project, rule, literal JSON path)`, without input-file identity. TypeSpec keys are `(project, retained sourceFile, line, column, rule, message)`; one key can contain several occurrences or semantic owners. Swagger has 1,117 confirmed valid keys, three exempt dependency keys and one policy-pending key. TypeSpec has **1,070 confirmed valid keys, zero validity-pending keys and 795 outside-policy keys**. Equivalent cases separately counts **1,059 shared overlap groups on each side**; its endpoint sets remain distinct.
- **TypeSpec impact and files:** **374** compiled project identities have configured or captured suppressed target-rule findings, including excluded cases. **4,338** unique `.tsp` files are measured from the frozen project snapshots, not the full installed-library/shared-import closure. [Verified inventory](report-authoring/assessment-20261222/input-files.json.gz).
- **Percentage:** `1,108 / 1,118 .. 1,108 / 1,117` gives **99.10%-99.20%** outward-rounded predicate-aligned key coverage. The sole denominator uncertainty is the external pricing exception, not missing technical correspondence.
- **Difference:** The per-engine valid-key difference is **47-48**, not a count of independent missing defects.
- **Raw difference:** All observations remain `1,535 - 1,964 = -429`, with directional excesses `+387 - 816` and absolute gap 1,203. The completed original-policy occurrence comparison is `1,535 - 1,127 = 408`; the 837 exclusions include all 12 resolved exclusions from the original pending set. The one external-policy decision and the literal-name predicate are not silently removed from those historical raw totals.
- **Population scope:** All 490 frozen ARM projects compiled successfully in C2/003. Latest emitted Swagger uses production ARM policy without README suppressions. The TypeSpec run explicitly enabled the target rule in unprojected source mode and captured authored suppressions on the same programs; default activation remains unassessed.
- **Revisions and run policy:** Assessed linter source remains [C2 `5c78ca491d81`](https://github.com/Azure/typespec-azure/commit/5c78ca491d810a3fbefbcd8e4fc43b76031c82a4), specs [`6eeeaa99a3a7`](https://github.com/Azure/azure-rest-api-specs/commit/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc), and baseline `swagger-arm-20261117-6eeeaa99`. C2 used compiler 1.19.0/ARM 0.75.0. The bounded producer-metadata supplement uses sealed compiler 1.18.0/ARM-AutoRest 0.74.0, with byte-equal selected documents in 22 projects and four final graph captures. It is not a new C2 linter run, full corpus run, baseline replacement, CI dispatch or validation of a later PR head.
- **Validation:** [Replay and publication receipts](report-authoring/relationships-20261222/README.md#replay-and-integrity) bind current counts and relationships. Historical C2 execution still records 1,506 package tests including 42 rule cases, 25 injected controls, 41 portable controls and eight documentation examples; these are not claimed as rerun. The A4/3 pause and unrun checkpoint B remain unchanged.
- **Evidence:** [Current cases and method](report-authoring/relationships-20261222/README.md), [summary](report-authoring/relationships-20261222/summary.json), [full relation](report-authoring/relationships-20261222/case-ledger.json.gz), [scope resolutions](report-authoring/relationships-20261222/resolved-scope-questions.json) and [publication receipt](report-authoring/relationships-20261222/published-receipt.json). Earlier assessments remain historical. No production-rule fix, new issue, automatic policy retirement or migration acceptance is proposed.
- **Consumer follow-up:** [Azure/azure-rest-api-specs#49184](https://github.com/Azure/azure-rest-api-specs/pull/49184) is a merged suppression companion, not enablement. Its distinct [postmerge CI](consumer-evidence/postmerge/summary.json) has zero `arm-no-record` findings but remains red at 610/612 projects. Its pre-existing warnings/generated diffs are not repaired or credited by this report.
