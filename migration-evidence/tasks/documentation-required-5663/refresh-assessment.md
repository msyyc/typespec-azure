# Documentation same-check coverage assessment

## Current counts and finite correspondence

Frozen report commit `2fc8c339b45c0e0a7d1061736ac1d72e1db93f2d` is the publication base. Reused candidate `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, compiler 1.18.1 and specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc` retain all 490 successful project channels.

| Scope                          | Swagger valid groups | TypeSpec valid source/check groups | Swagger raw | TypeSpec scoped raw | Impacted projects |
| ------------------------------ | -------------------: | ---------------------------------: | ----------: | ------------------: | ----------------: |
| DescriptionMustNotBeNodeName   |                 7841 |                               8351 |       88500 |                8355 |               149 |
| DescriptiveDescriptionRequired |                    0 |                                 10 |           0 |                  32 |                 4 |
| ParameterDescriptionRequired   |                    0 |                               1290 |           0 |                1427 |                47 |
| Main unique union              |                 7841 |                               9648 |       88500 |                9792 |               171 |

Exactly **7840 original rule/project/JSON-path groups** have an actual same-check source/schema relation, with **7200 source/check endpoints**. Many emitted original paths can point to one source check. The symmetric Equivalent cases value is the original relation-group count, not an invented equality of endpoint domains.

One original valid group has a proved callback-retention gap. Every other original group has a completed same-check source/retained-schema decision. Exact same-check grouped-case recall is **99.99% (same-check grouped-case recall)**, from `7840/7841`. No original correspondence is pending. This is neither `9648/7841` nor an assertion of full equivalence or source-policy approval.

## Owner and control matrix

The saved-evidence resolver uses actual selected operation path/method/API version, request/response visibility and literal retained `$ref` identities. Source/projected semantic objects use actual AST identity plus their owning model/enum/union and concrete template arguments; sourceProperty ancestry remains separate. It also follows actual mutator-bound source operation payloads where their role/status/variant is unique. Similar text, names, project totals, usage flags or a shared source position cannot create an edge.

HTTP parameter enum copies use exact `in`/HTTP name and semantic parameter-type ownership. Advertised discriminator subtypes use only the captured public semantic edge plus exact retained `x-ms-discriminator-value` and `allOf` base-reference identity. Raw `derivedModels` are not expanded. Ambiguous composed properties, arbitrary union lowering, missing references and ambiguous subtype identities receive no fabricated match.

All 490 original and source project count rows are retained in [the signed cause ledger](documentation-causes.md), including positive equal-count cases. A difference-only inventory is not the baseline population. The verified cases below demonstrate finite recovery; they do not require a global original-producer/source bijection.

## Verified source/schema witnesses

### SQL enum member and repeated common references

- **Classification:** count-only.
- **Status:** VERIFIED finite same-check relation; no global producer/source bijection claimed.
- **Project/API version:** `specification/sql/resource-manager/Microsoft.Sql/SQL` / `2026-08-01-preview`.
- **Source:** `models.tsp:195:3`; semantic target `12112`, actual selected target `36085`.
- **Retained schema:** `projects/specification/sql/resource-manager/Microsoft.Sql/SQL/swagger/preview/2026-08-01-preview/common.json` / `["definitions", "ColumnDataType", "x-ms-enum", "values", 0, "description"]`.
- **Context:** `GET` `/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Sql/servers/{serverName}/databases/{databaseName}/schemas/{schemaName}/tables/{tableName}/columns/{columnName}`; selected visibility `1`.

**TypeSpec source**

```typespec
/**
   * image
   */
  image: "image"
```

**Actual retained Swagger node**

```json
{
  "name": "image",
  "value": "image",
  "description": "image"
}
```

| Engine          | Observed result                                                           |
| --------------- | ------------------------------------------------------------------------- |
| Swagger linter  | Original `DescriptionMustNotBeNodeName` on this exact retained JSON path. |
| TypeSpec linter | Actual captured `uninformative` event on the source declaration above.    |

**Explanation:** The selected operation/context and retained references establish the containing semantic owner. Actual receiving-property ancestry or literal enum value then identifies the documented node. Exact description equality and both executed name-quality predicates establish the same violation. A similar name alone is not the relation.

**Coverage status:** Included once in the common original-group subtotal. Its individual source endpoint and all emitted/source raw multiplicities remain in the exact ledger.

**analysis:** Reuse this finite source/schema witness. Do not require a global emitter bijection, delete distinct raw events, or credit an unrelated documentation-required message family.

### Actual HTTP parameter enum copy

- **Classification:** count-only.
- **Status:** VERIFIED finite same-check relation; no global producer/source bijection claimed.
- **Project/API version:** `specification/alertsmanagement/resource-manager/Microsoft.AlertsManagement/AlertsManagement` / `2025-05-25-preview`.
- **Source:** `models.tsp:145:3`; semantic target `321`, actual selected target `1139`.
- **Retained schema:** `projects/specification/alertsmanagement/resource-manager/Microsoft.AlertsManagement/AlertsManagement/swagger/preview/2025-05-25-preview/AlertsManagement.json` / `["paths", "/providers/Microsoft.AlertsManagement/alerts/{alertId}/changestate", "post", "parameters", 2, "x-ms-enum", "values", 0, "description"]`.
- **Context:** `POST` `/providers/Microsoft.AlertsManagement/alerts/{alertId}/changestate`; selected visibility `HTTP parameter`.

**TypeSpec source**

```typespec
/**
   * New
   */
  New: "New"
```

**Actual retained Swagger node**

```json
{
  "name": "New",
  "value": "New",
  "description": "New"
}
```

| Engine          | Observed result                                                           |
| --------------- | ------------------------------------------------------------------------- |
| Swagger linter  | Original `DescriptionMustNotBeNodeName` on this exact retained JSON path. |
| TypeSpec linter | Actual captured `uninformative` event on the source declaration above.    |

**Explanation:** The selected operation/context and retained references establish the containing semantic owner. Actual receiving-property ancestry or literal enum value then identifies the documented node. Exact description equality and both executed name-quality predicates establish the same violation. A similar name alone is not the relation.

**Coverage status:** Included once in the common original-group subtotal. Its individual source endpoint and all emitted/source raw multiplicities remain in the exact ledger.

**analysis:** Reuse this finite source/schema witness. Do not require a global emitter bijection, delete distinct raw events, or credit an unrelated documentation-required message family.

### Advertised discriminator body with a retained base reference

- **Classification:** count-only.
- **Status:** VERIFIED finite same-check relation; no global producer/source bijection claimed.
- **Project/API version:** `specification/alertsmanagement/resource-manager/Microsoft.AlertsManagement/AlertProcessingRules` / `2021-08-08`.
- **Source:** `models.tsp:177:3`; semantic target `174`, actual selected target `693`.
- **Retained schema:** `projects/specification/alertsmanagement/resource-manager/Microsoft.AlertsManagement/AlertProcessingRules/swagger/stable/2021-08-08/AlertProcessingRules.json` / `["definitions", "DaysOfWeek", "x-ms-enum", "values", 0, "description"]`.
- **Context:** `GET` `/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.AlertsManagement/actionRules/{alertProcessingRuleName}`; selected visibility `1048577`.

**TypeSpec source**

```typespec
/**
   * Sunday
   */
  Sunday: "Sunday"
```

**Actual retained Swagger node**

```json
{
  "name": "Sunday",
  "value": "Sunday",
  "description": "Sunday"
}
```

| Engine          | Observed result                                                           |
| --------------- | ------------------------------------------------------------------------- |
| Swagger linter  | Original `DescriptionMustNotBeNodeName` on this exact retained JSON path. |
| TypeSpec linter | Actual captured `uninformative` event on the source declaration above.    |

**Explanation:** The selected operation/context and retained references establish the containing semantic owner. Actual receiving-property ancestry or literal enum value then identifies the documented node. Exact description equality and both executed name-quality predicates establish the same violation. A similar name alone is not the relation.

**Coverage status:** Included once in the common original-group subtotal. Its individual source endpoint and all emitted/source raw multiplicities remain in the exact ledger.

**analysis:** Reuse this finite source/schema witness. Do not require a global emitter bijection, delete distinct raw events, or credit an unrelated documentation-required message family.

### Exact receiving property, not an equal-name owner

- **Classification:** count-only.
- **Status:** VERIFIED finite same-check relation; no global producer/source bijection claimed.
- **Project/API version:** `specification/paloaltonetworks/resource-manager/PaloAltoNetworks.Cloudngfw/Cloudngfw` / `2026-09-25-preview`.
- **Source:** `models.tsp:1156:3`; semantic target `2031`, actual selected target `6472`.
- **Retained schema:** `projects/specification/paloaltonetworks/resource-manager/PaloAltoNetworks.Cloudngfw/Cloudngfw/swagger/preview/2026-09-25-preview/PaloAltoNetworks.Cloudngfw.json` / `["definitions", "AppSeenInfo", "properties", "title", "description"]`.
- **Context:** `POST` `/providers/PaloAltoNetworks.Cloudngfw/globalRulestacks/{globalRulestackName}/postRules/{priority}/getCounters`; selected visibility `1048577`.

**TypeSpec source**

```typespec
/**
   * title
   */
  title: string
```

**Actual retained Swagger node**

```json
{
  "type": "string",
  "description": "title"
}
```

| Engine          | Observed result                                                           |
| --------------- | ------------------------------------------------------------------------- |
| Swagger linter  | Original `DescriptionMustNotBeNodeName` on this exact retained JSON path. |
| TypeSpec linter | Actual captured `uninformative` event on the source declaration above.    |

**Explanation:** The selected operation/context and retained references establish the containing semantic owner. Actual receiving-property ancestry or literal enum value then identifies the documented node. Exact description equality and both executed name-quality predicates establish the same violation. A similar name alone is not the relation.

**Coverage status:** Included once in the common original-group subtotal. Its individual source endpoint and all emitted/source raw multiplicities remain in the exact ledger.

**analysis:** Reuse this finite source/schema witness. Do not require a global emitter bijection, delete distinct raw events, or credit an unrelated documentation-required message family.

## Additional exact source name-quality scopes

Four unpaired source/check groups have concrete retained-schema witnesses, but the actual original node-name predicate does not violate there. Three Fleet source names are shorter than their qualified emitted definition names. MachineLearningServices' `backfill` source operation name differs from its emitted POST method. These are valid extra source checks, not original same-check matches, Swagger false positives, or approved retirement of an original requirement.

| Project                                                                                                            | Source name           | Actual emitted node name           | Exact retained JSON path                                                                                                                                                                                                       |
| ------------------------------------------------------------------------------------------------------------------ | --------------------- | ---------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `specification/containerservice/resource-manager/Microsoft.ContainerService/fleet`                                 | `ClusterSelector`     | `Placement.V1.ClusterSelector`     | `["definitions", "Placement.V1.ClusterSelector", "description"]`                                                                                                                                                               |
| `specification/containerservice/resource-manager/Microsoft.ContainerService/fleet`                                 | `ClusterSelectorTerm` | `Placement.V1.ClusterSelectorTerm` | `["definitions", "Placement.V1.ClusterSelectorTerm", "description"]`                                                                                                                                                           |
| `specification/containerservice/resource-manager/Microsoft.ContainerService/fleet`                                 | `TaintEffect`         | `Core.V1.TaintEffect`              | `["definitions", "Core.V1.TaintEffect", "description"]`                                                                                                                                                                        |
| `specification/machinelearningservices/resource-manager/Microsoft.MachineLearningServices/MachineLearningServices` | `backfill`            | `post`                             | `["paths", "/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.MachineLearningServices/workspaces/{workspaceName}/featuresets/{name}/versions/{version}/backfill", "post", "description"]` |

The [source/schema controls](numeric-resolution/verified-cases.json) retain the actual selected operation/version/visibility, source declaration and exact emitted node for each. The known additional-name subtotal is four; 1147 other unpaired source name-check groups stay separately pending rather than being automatically declared improvements.

## Blank checks: four emitted defects and six source/retained differences

Four exact source/schema relations retain blank emitted descriptions: DataProtection `findRestorableTimeRanges`, plus RecoveryServicesBackup `BackupResourceEncryptionConfigExtendedResource`, `BackupResourceEncryptionConfigResource` and `ResourceGuardProxyBaseResource`. The original truthy description selector skips `""` before its descriptive function runs. These are four Swagger-responsibility affected groups, not TypeSpec bugs or 32 emitted misses.

The five Network source/check-location groups produce 27 semantic events. Selected source/model/visibility paths are now explicitly recovered in [the Network witnesses](numeric-resolution/network-blank-resolution.json). Actual retained `name` fields have nonempty standard resource documentation, even where the source property has an explicit blank augmentation. Three singleton key groups also have eight actual selected parameter contexts whose paths use literal `default` segments and whose dynamic key parameter is absent. Their 22 parameter events overlap three of the five blank groups; do not add them again.

The two actual empty Network `firewallPolicyName` descriptions belong instead to `listIdpsFilterOptions` and `listIdpsSignatures`. They are not counterparts of the five source groups. ResourceHealth's blank `AvailabilityStatus.name` augmentation has no retained emitted empty description. Thus all ten source blank groups are independently valid: four expose the Swagger selector defect and six are additional source/retained-document checks. None of the five Network groups remains a generic matching-pending placeholder.

### Network source/retained documentation counterexample

**TypeSpec source, verified in the frozen source file**

```typespec
@singleton("default")
```

The actual `FirewallPolicyDraft` declaration has `@path`, `@key("firewallPolicyDraft")`, `@segment("firewallPolicyDrafts")` and `name: string`; its later augmentation is:

```typespec
@@doc(FirewallPolicyDraft.name, "");
```

The actual selected GET/PUT/DELETE paths end with `.../firewallPolicyDrafts/default`; no corresponding `firewallPolicyDraft` dynamic parameter is retained. Its selected response schema's inherited resource `name` carries nonempty documentation. The saved witness retains exact owner IDs, schema document/path, response visibility, actual field contents and all eight selected singleton parameter contexts across the three applicable groups.

**Coverage status:** additional valid source blank checks, not original name-quality matches and not inferred empty emitted descriptions.

**analysis:** keep existing source suppressions and the exact source/retained boundary. No new TypeSpec blank predicate is needed. Do not port the truthy-selector defect or pair a different empty parameter by its filename.

## Exact library-origin retention gap

Original `definitions.GroupQuotasEntity.properties.properties.description = "Properties"` is independently valid. Its selected context is GET `/providers/Microsoft.Management/managementGroups/{managementGroupId}/providers/Microsoft.Quota/groupQuotas/{groupQuotaName}` at `2026-09-01-preview`, status 200. Actual source target 15 and selected target 1311 are the same library-origin generic property in source model 4 and selected model 1301.

**Project-authored augmentation**

```typespec
@@doc(GroupQuotasEntity.properties, "Properties");
```

**Actual retained Swagger field**

```json
{ "description": "Properties" }
```

The saved actual rule callback is `uninformative`, with name `properties` and description `Properties`, but `targetContext` is `library`. It is absent from both canonical configured and captured-suppressed arrays. The compiler project-location filter therefore prevents a retained warning. This is one confirmed TypeSpec target-retention gap, not an authored suppression or an unexecuted predicate.

The project warning on `Microsoft.Quota.GroupQuotasEntityPatch.properties` at `models.tsp:213` belongs to a different model and does not cover this original field. [The complete retention witness](numeric-resolution/retention-gap.json) preserves this same-name negative control, actual callback, source/model/template ancestry, selected operation and canonical arrays' hashes.

**Coverage status:** one valid original unmatched group, excluded from the maximum match numerator. No policy retirement is approved.

**analysis:** review the existing rule's project-owned receiving-model or authored augmentation target instead of duplicating the predicate. A regression must retain the generic library-origin source field, project override, compliant control and distinct same-name patch model, while preventing duplicate/noisy warnings. This report makes no production edit; acceptance and target-policy decisions remain reviewers' work.

## Parameter member and independent validity

The original global-parameter selector supplies objects to its string-only descriptive function. Its actual configured denominator is zero. Exact operation.parameters membership, template eligibility and receiving/sourceProperty ownership establish 1290 TypeSpec groups: 1287 default and three explicit blank. Eight uninformative parameter events belong only to name quality.

The main includes the 1287 default groups once plus all ten blank groups once. It does not add `1290 + 10`, and it excludes 9855 unrelated default non-parameter raw checks from the unfiltered contextual total 19647. Independently valid source findings do not inflate original recall or prove emitted parameter retention.

## Remaining concrete original relationships

The [remaining original inventory](numeric-resolution/residual-original-groups.json) contains only the confirmed Quota retention gap, with exact document/JSON path/node/message and raw multiplicity. All original enum identities are resolved. The table below preserves that unmatched original group.

| Project                                                      | Valid original groups | Confirmed same-check original groups | Unpaired original groups |
| ------------------------------------------------------------ | --------------------: | -----------------------------------: | -----------------------: |
| `specification/quota/resource-manager/Microsoft.Quota/Quota` |                     2 |                                    1 |                        1 |

The earlier SecurityInsights4/SQL7 prerequisite failures were reader/hash-basis errors, not source drift. All six raw working files equal the frozen Git blobs. Historical capture-metadata.mjs hashes compiler SourceFile.text, which the pinned NodeHost reads without a UTF8 BOM. [Exact raw/text hashes](numeric-resolution/isolated-source-hash-diagnosis.json) retain every failed path and expected/actual hash; no line endings were normalized and no mismatch was ignored.

Under separate authorization, isolated frozen Git closures retained all raw bytes, including BOMs. The actual pinned NodeHost verified all45SecurityInsights and116SQL original source-text hashes. Individual package junctions bound the unchanged14prepared package entrypoints per project and their JS/TSP source-peer closure; no shared source or dependency was changed. Both new captures succeeded in35.26seconds, with exact original16-rule configured/suppressed multisets checked before derived metadata, unchanged source/diagnostic invariants and no emission. [Actual selected member/source/owner witnesses](numeric-resolution/isolated-metadata-correspondence.json) resolve4and7original groups respectively.

[The original authorized request](numeric-resolution/broader-metadata-request.json) names10projects. Eight succeeded with unchanged original16-rule diagnostic multisets; two failed prerequisites. [The compact immutable recovery packet](numeric-resolution/compact-metadata/manifest.json) includes metadata, hashes and a [replay recipe](numeric-resolution/compact-metadata/replay-recipe.md). The single DataFactory preflight independently recovered79cases and was not rerun. No Swagger generation, shared repair or package installation occurred.

[Common/Vmss27same-check proofs](numeric-resolution/common-dependency-proof.json) use the actual selected NetworkInterface payload's Common clone namespace, its source-namespace AST, exact enum/member containing-owner ASTs, name-only emission and complete retained literal sets. An unrelated added Service literal cannot admit a warning on that literal; Basic/Standard/Gateway remain separately proven stable targets. Absence from payload traversal is not evidence of non-emission. No global source/emission bijection or whole-service sibling admission is assumed.

## Gap analysis and decision

**Coverage status:** exact independent original/source totals and 7840 proven original same-check relations; one confirmed retained-warning gap; zero pending original enum relationships. Empty-source and parameter-member behavior retain distinct actual predicates and zero-denominator limits.

**Cause/evidence:** selected HTTP enum copies, actual selected namespace/dependency declarations, advertised discriminator/base-reference branches and repeated original reference roots explain proven many-original-to-source relations. Four exact additional source-name groups differ from their qualified-definition/HTTP-method wire names and are not original violations. Four exact emitted blanks expose the original truthy selector. Six source blanks have different retained documentation/route contexts. Quota's library-origin callback is filtered before retention; a same-name patch warning is not its counterpart. All original enum definitions/copies now have concrete identities; unpaired source name checks retain separate policy/retained-emission questions.

**Analysis/proposed action:** use the exact original-scope recall and resolved finite cases; no further original-source recovery is needed. Review the single target-retention gap with an owning-rule/target control, not a new duplicate lint. Preserve source suppressions, stronger-policy reviews, discriminator-sibling missing-doc behavior and companion CI/consumer/default-activation limits. No blanket equivalence, source-policy approval or migration acceptance follows.

## Retained revisions, controls and tracking

No production source changed, no package was installed, no full corpus was run, and no Swagger input was copied or regenerated. One DataFactory preflight, eight successful named captures and two separately authorized isolated captures passed exact canonical configured/suppressed multiset and source/package invariants. The two older BOM/hash-reader failures are retained, not overwritten or disguised as successful attempts. The complete prior canonical capture and public packet audits keep their own revisions. Focused saved-evidence, namespace/dependency admission, BOM/source-closure and existing DOC regressions run in this author folder; [validation receipts](numeric-resolution/validation.json) state exact gates.

The Coverage schema and its 4342 full-population compiler-input value remain unchanged for the queued all-57-report file-column task. The [impacted-source inventory](numeric-resolution/impacted-source-files.json) records main 301, name member 196, blank member 9 and parameter member 106 unique compiling-project-qualified diagnostic source paths, using the same scoped configured/suppressed inclusion as impacted projects.

Preserve [Azure/typespec-azure#6440](https://github.com/Azure/typespec-azure/issues/6440), the merged [Azure/azure-rest-api-specs#48090](https://github.com/Azure/azure-rest-api-specs/pull/48090), and distinct [Azure/azure-rest-api-specs#48628](https://github.com/Azure/azure-rest-api-specs/pull/48628). The [retained companion follow-up](companion/followup-20261202/causality.md) is December evidence, not the November 7901-target proposal. Consumer SHA, CI, stronger policy and acceptance remain separate from numeric corpus analysis.

## Completed finite recovery and single preflight

### DataFactory current producer provenance

The original preflight input/result/metadata remain historical and unchanged. A bounded search found its original Add File tool record but no recorded collector SHA, so no reconstructed bytes were admitted. The separately authorized [known-producer control](numeric-resolution/datafactory-provenance-control/provenance.md) binds the frozen current collector, original package/specs closure, full 16-rule multisets and all 79 retained source/selected-namespace/name/enum facts. It passed with zero fact differences and the same numeric case hash. This completes current producer support without relabeling or reconstructing the historical producer.

Pinned original emitter code confirms intentional unreferenced-type namespace traversal, standard schema names and primitive READ visibility. Nominal proofs require actual selected namespaces or individually selected objects, closed unique literal sets, source declaration identity, actual documentation and both original/source name-quality predicates. CSharp-only client names do not apply to AutoRest; exact added-version declarations are included only when their actual version equals the selected API version. No whole-namespace admission is inferred from one active sibling.

The [single preflight receipt](numeric-resolution/preflight-summary.json) confirms 154 actual DataFactory namespace enum/union entries and exact original16-rule configured/suppressed diagnostic multisets. [Its79same-check relations](numeric-resolution/preflight-correspondence.json) finish that project. [Seven inline enum cases](numeric-resolution/inline-enum-proof.json) use directly owned properties on actual selected active models, not bare definition-name matches. The remaining named namespace/source bindings are in [the exact residual ledger](numeric-resolution/remaining-exact-cases.json).
