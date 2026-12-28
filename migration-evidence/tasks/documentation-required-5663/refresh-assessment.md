# Documentation refresh assessment

This is bounded saved-evidence analysis. It does not execute either linter,
change production rules, approve policy retirement or refresh companion CI.
The November capture and December compact receipt retain separate candidate
and compiler/helper closure identities.

## Owner and control matrix

| Original member                | Actual TypeSpec owner/check                                                                            | Captured contribution and limit                                                                                                                                                                                                                                                                                  | Retained violating/compliant controls                                                                                                                                                                                                                                                                         |
| ------------------------------ | ------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| ParameterDescriptionRequired   | `documentation-required/default` on operation parameter properties; `empty` on supplied parameter docs | Verified November defaults: 2,788 ModelProperty events at 2,636 source groups; 1,027 direct non-template parameter groups confirmed, 1,609 owner groups pending. Four of ten blank groups are known non-parameter targets; six remain potential parameter groups. Never call 11,260 or 11,292 a parameter total. | [Actual default/source recovery](default-events-recovery.json), PreviewAlertRule resourceId/parameters regressions; retained canonical/injected controls.                                                                                                                                                     |
| DescriptionMustNotBeNodeName   | `documentation-required/uninformative` through quality callbacks                                       | 8,355 raw / 8,351 source/check keys; no per-member duplication of the shared warning. Exact emitted correspondence remains partial.                                                                                                                                                                              | [Authored/serialized and HTTP controls](https://github.com/Azure/typespec-azure/blob/2c6596126f281d78ca06fb23afc9ef8ab37684b8/packages/typespec-azure-core/test/rules/require-docs.test.ts#L188-L352); injected wire-name compliance/authored-name violation.                                                 |
| DescriptiveDescriptionRequired | `documentation-required/empty` on explicit docs before missing-doc exemptions                          | 32 raw / ten source/check keys. Four emitted blank cases traced, one ResourceHealth source-only group, five Network groups with unresolved emitted instance mapping.                                                                                                                                             | [Canonical blank/missing/meaningful controls](https://github.com/Azure/typespec-azure/blob/2c6596126f281d78ca06fb23afc9ef8ab37684b8/packages/typespec-azure-core/test/rules/require-docs.test.ts#L98-L187); [injected direct/ancestor suppressions](runs/native-20261118/documentation-control-results.json). |

Source verification at the assessed rule revision confirms normalization
(`trim`, remove `.`, lowercase), placeholder handling, ordinary authored
property names, operation/HTTP parameter/multipart names, status-name exclusion
and the independent blank branch. The missing-doc operation loop and broader
model/enum/union traversal have their own exclusions; they are not all parameter
coverage. The discriminator model loop returns before later siblings, preserving
the unresolved broader limit linked to Azure/typespec-azure#6440.

The source/test blobs at `2c6596126f281d78ca06fb23afc9ef8ab37684b8` and
`216ccf8e69c96faa956791399edc4fe648bd70d9` are equal. This supports semantic source
applicability, not relabeling old observations as a newly executed closure.

## SQL name-check witness

The frozen source at
[models.tsp:189-200](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/sql/resource-manager/Microsoft.Sql/SQL/models.tsp#L189-L200)
contains:

```typespec
union ColumnDataType {
  string,

  /**
   * image
   */
  image: "image",
}
```

The retained source event is the exact `models.tsp:195:3`, configured
`uninformative` diagnostic, with `Node name:'image' Description:'image'`.
The [original direct emitted investigation](evidence-details.md#current-count-investigation)
records `definitions.ColumnDataType.x-ms-enum.values[0].description = "image"`
in `common.json`, agreeing with that member. This named source/schema relation
and same normalized-description predicate supply the one confirmed common
group used in both Equivalent cases columns. It is not chosen from equal totals.

The wider retained inventory has 34 member paths, 34 captured TypeSpec
declarations and 3,774 Swagger occurrences (34 reported-document, 3,740 fallback).
This refresh does not credit all 34 as individually replayed same-check pairs
or restore fallback callback source attribution. Every raw occurrence remains
retained; a shared source location/check group is not one semantic instance.

## Gap analysis and decision

### Name-quality multiplicity and source policy

- **Coverage status:** the 8,351 quality source/check groups independently satisfy
  the captured name/placeholder predicate. Actual retained Swagger schema values
  independently confirm all 7,841 location groups. One source/schema check is
  explicitly paired; universal correspondence remains pending.
- **Cause and evidence:** SQL/Network raw/reference/input contexts multiply
  emitted occurrences; common/client declarations, versions, qualified names and
  constant parameter lowering add non-identical source/emission targets.
  [Outliers and witnesses](evidence-details.md#current-count-investigation) retain
  exact project/source examples. Similar names and common project membership
  are not a replacement for the missing relations.
- **Analysis and proposed action:** retain the current source-quality check and
  the existing authored-name decision. The shared baseline shard and cached
  actual schema/name/description inspection establish complete Swagger group
  validity, not complete pairing. Recover TypeSpec semantic-owner/source-to-wire
  relations before recall; do not add an emitter reconstruction or artificial
  Swagger identity to production messages.

### Empty emitted descriptions

- **Coverage status:** ten valid TypeSpec source/check groups; four have
  exact emitted-empty witnesses, one is source-only, and five Network groups
  have unresolved instance-to-wire attribution.
- **Cause and evidence:** the upstream selector requires truthy `description`,
  so `""` is skipped before the string-trim function. The retained
  [field/source inventory](runs/native-20261118/investigation.json) lists the
  DataProtection operation, three RecoveryServicesBackup models, ResourceHealth
  augmentation and Network's `1 + 1 + 10 + 6 + 9 = 27` raw instances.
- **Analysis and proposed action:** retain the TypeSpec blank check; do not
  reproduce the Swagger false-negative selector. Network's two emitted-empty
  parameters do not prove 27 exact matches. No new capture or code change is
  authorized here.

### Parameter attribution and discriminator traversal

- **Coverage status:** the recovered exact November default shard confirms
  1,027 direct non-template undocumented parameter source groups. Another 1,609
  default source groups and six potentially parameter-owned blank groups retain
  semantic-owner uncertainty. Broader missing model-property traversal has the
  known discriminator limit.
- **Cause and evidence:** the hash-bound archive actually retains all 11,260
  suppressed defaults; 8,472 non-property events remain outside parameter scope.
  The 2,788 ModelProperty events group to 2,636 source locations. Captured names,
  coordinates and actual direct source declarations establish the 1,027 subset,
  including PreviewAlertRule/routes.tsp:26 and :28. Model spreads, templates and
  sourceProperty ancestry prevent attribution of the remaining 1,609 groups.
  The original global selector still passes objects to a string-only function.
- **Analysis and proposed action:** preserve the confirmed subset and
  1,027-2,642 parameter-group bound rather than a zero lower bound. The main
  group has 9,388-10,997 valid TypeSpec groups and 162-193 impacted projects;
  exact remaining parameter ownership still needs semantic ancestry. Keep
  [Azure/typespec-azure#6440](https://github.com/Azure/typespec-azure/issues/6440)
  closed-as-not-planned status separate from broader scope approval. If an owner
  later requests a rule fix, it needs a discriminated-model later-sibling
  violating case and a compliant/exempt discriminator control; this report
  neither implements nor approves that fix.

The focused direct-parameter witness is the actual
[PreviewAlertRule/routes.tsp:23-29](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/alertsmanagement/resource-manager/Microsoft.AlertsManagement/PreviewAlertRule/routes.tsp#L23-L29).
Its direct parameter declarations are:

```typespec
@path resourceId: string,
```

```typespec
@body parameters: PreviewAlertRuleRequest,
```

Neither has authored documentation. The hash-bound November default shard
contains captured-suppressed ModelProperty diagnostics at lines 26:9 and 28:9
with those exact names. They establish two distinct source groups, not a
predicted warning or an unbound run-7 observation. The broader scan confirms
1,027 direct non-template groups and deliberately leaves model spreads,
template/sourceProperty ancestry and core-namespace cases pending.

## Reconciliation and retained limits

The detailed November quality source is `2c659612...`/core `8574d545...`;
December compact unfiltered evidence is `216ccf8...`/core `c2b1bf62...`.
Both refer to the same frozen specs/baseline, but are not the same execution.
November quality is `88,500 / 8,387`; December unfiltered rule is
`88,500 / 19,647`. the 11,260 missing-doc difference is a check-scope change,
not failed capture or inferred TypeSpec regression. Parameter default contribution is now 1,027 confirmed raw occurrences with
upper bound 2,788; its source-group range is 1,027-2,636. Member blank
contribution cannot be added twice to the combined quality total.

Independent recount preserves 8,351 + 10 = 8,361 quality groups, 204
project/diagnostic-source-file pairs, all 490 project raw differences and signed
directional excess. The read-only [baseline recovery](baseline-recovery.json)
confirms all 7,841 Swagger groups using actual string descriptions, actual node
names/context keys, placeholder handling and the pinned normalization predicate.
Parsed documents are cached, not reread for 88,500 repeats. It also recovers 4,338
unique spec-owned `.tsp` frozen project-snapshot paths from shared metadata; this
excludes unlisted compiler imports and is not an exhaustive compiler-input union.
Historical reports with 462/468 successful/attempted projects,
older configured-only data and the companion's separate CI targets are not added.
The tested companion consumer SHA and first-failing entrypoint remain unknown.
See [recount](refresh-recount.json), [original boundaries](evidence-details.md),
and [companion causality](companion/causality.md).

Coverage of source predicates, raw-count equality, complete emitted
correspondence and migration acceptance are separate conclusions. No unapproved
scope restriction or pending gap is retired by this refresh.
