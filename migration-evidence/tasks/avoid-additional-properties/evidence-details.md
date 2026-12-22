# AvoidAdditionalProperties — final LRO-aware scoped evidence

> Historical attribution005/class006 supporting evidence. The source examples,
> raw scope decisions and recovery records below remain frozen. Current
> independent validity, matching, file counts and remaining questions are in the
> [source-to-wire supplement](report-authoring/relationships-20261222/README.md).
> In particular, the nine containing-map selections must not be called false
> positives solely because they are not schema nodes: the original documented
> rule also forbids the literal `additionalProperties` field name.

Attribution005 uses final class006 over unchanged frozen C2/003 full-population observations. Recorded bounded no-emission passes covered 369 base/103 extended/23 target-node/86 rename/24 emitter-root program subsets and ran the frozen C2 linter, exactly reconciling captured 003 findings. These overlapping subsets are not 605 distinct projects or a new full-population comparison. No source revision, 003 observation or Swagger generation is relabeled.

## Scoped difference groups

All 30 differing scoped projects are represented; the 460 equal-count projects retain 748 findings per engine without parity credit. The complete sum is `330+83+5+2+2+2+(12−U)+6+2+3−25=422−U`, with `0≤U≤26`. Every contribution has source/wire evidence, not an unexplained balancing bucket.

| Group                                                      | Projects | Swagger raw | Included TypeSpec | Excluded | Pending | Difference bounds |
| ---------------------------------------------------------- | -------: | ----------: | ----------------: | -------: | ------: | ----------------- |
| SQL repeated inputs                                        |        1 |         341 |                11 |       15 |       0 | 330               |
| Network repeated inputs and explicit shared LRO definition |        1 |          94 |                11 |       19 |       0 | 83                |
| Other unassessed-scope projects                            |       12 |         190 |               178 |       63 |      26 | -14…12            |
| SecurityInsights selector collision                        |        1 |          35 |                33 |        0 |       0 | 2                 |
| Other Swagger-higher scoped counts                         |       11 |          68 |                57 |       59 |       0 | 11                |
| DeviceRegistry Update/copy multiplicity                    |        1 |          31 |                26 |        2 |       0 | 5                 |
| Other TypeSpec-higher scoped counts                        |        1 |          22 |                47 |        1 |       0 | -25               |
| HCP Update multiplicity                                    |        1 |           4 |                 2 |        0 |       0 | 2                 |
| BatchPricings external dictionary                          |        1 |           2 |                 0 |        1 |       0 | 2                 |

[Browsable complete project bounds](attribution/005/projects.md) retain all 490 rows. Policy classification does not establish exact source-to-each-fallback-input ownership or equivalent-defect counts.

## Method and existing functional controls

The final method has 41 controls and independently qualified review covering the LRO edge and final conservative guard. The 1,899 previously unassessed occurrences have actual semantic metadata from 369 programs; 65 prior reviewed decisions remain explicit. All five bounded subsets succeeded, preserving 605 raw JSON outputs and five executed MJS scripts byte-exact.

| Scope      | Occurrences | Configured | Suppressed |
| ---------- | ----------: | ---------: | ---------: |
| Included   |        1113 |        118 |        995 |
| Excluded   |         825 |          5 |        820 |
| Unassessed |          26 |          8 |         18 |
| Unfiltered |        1964 |        131 |       1833 |

The 49 unreachable-type exclusions require explicit omitUnreachableTypes=true, error-free recorded HTTP metadata, both ownerReachable=false and diagnosticTargetReachable=false, and emitterLroFinalResultRootsIncluded=true. Every HTTP operation's getLroMetadata.finalResult is seeded because AutoRest can enqueue final-state schemas outside ordinary parameter/return roots. The 24-program pass added that proof without rerunning the full 369/103 subsets or generating Swagger.

The legacy raw runner flag allEarlierSemanticMetadataExactlyPreserved is qualified by emission-root-reconciliation-005.json: it preserves base diagnostic and non-closure guard metadata only. Closure roots, statistics and reachability were intentionally recomputed; they are not claimed byte-identical. The 49 exclusion decisions remain unchanged after the stronger proof.

Immediate-key shortcuts additionally require complete noncyclic resolved getRenamedFrom history across the target and entire sourceProperty ancestry, directly inline values, no friendly-name/reference overrides and no historical type change. If any eligible literal definition root could be Record*/TypeSpec.Record*, the unwitnessed-key shortcut is withheld conservatively. This is never fuzzy positive credit; none of the 113 actual key-shortcut decisions changed. An inline-only response remains unknown without explicit ownership proof; default/error-only response credit is blocked by controls.

Every raw source/message/capture multiplicity and prior-ID group remains. No one-to-one semantic bijection to indistinguishable old coordinates is invented. The independent parent check found zero raw-coordinate groups mixing configured and suppressed captures, so capture totals do not depend on arbitrary old ordinal assignment.

Existing [C2 functional evidence](https://github.com/msyyc/typespec-azure/blob/a70dc555f84c76aa7921d741b64ea3fde5840a90/migration-evidence/tasks/avoid-additional-properties/evidence-details.md#validation-and-test-mapping) remains immutable: 42 rule cases within 1,506 package tests at original 10-second limits, 25 injected controls, 41 portable controls and eight actual documentation examples. Those package tests were not rerun by this attribution publication. Availability decisions use pinned semantic APIs; no selected-version mutator projection is claimed.

## Code-backed scope evidence

The pinned original [AvoidAdditionalProperties selector](https://github.com/Azure/azure-openapi-validator/blob/55717c46eebaa1e25b403510c9f131f3aaa395e9/packages/rulesets/src/spectral/az-arm.ts#L304-L321) selects truthy additionalProperties under unresolved OAS2 definitions, except exact case-sensitive immediate keys tags/delegatedResources/userAssignedIdentities. Empty objects are truthy; false is not selected. Descendant subtrees are not globally exempt.

Examples below use approved semantic metadata, source hashes and literal retained JSON/reference paths. Full IDs and guards remain in the asset.

### Cause: exact-semantic-wire-witness

- **Classification/status:** included original-policy scope; suppressedDiagnostics occurrence retained.
- **Project:** `specification/advisor/resource-manager/Microsoft.Advisor/Advisor`.
- **Source:** `specification/advisor/resource-manager/Microsoft.Advisor/Advisor/models.tsp`, snippet line 670; SHA-256 `65ec6af6363fd132f3d2b6ecb2f82d07ceee8946e4a6b5cfa77cbb3ad2900880`.

```typespec
   */
  #suppress "@azure-tools/typespec-azure-resource-manager/arm-no-record" "FIXME: Update justification, follow aka.ms/tsp/conversion-fix for details"
  metadata?: Record<unknown>;

  /**
   * The recommendation-type GUID.
```

Retained `projects/specification/advisor/resource-manager/Microsoft.Advisor/Advisor/swagger/stable/2026-10-01/openapi.json`, literal path `["definitions", "RecommendationProperties", "properties", "metadata"]`:

```json
{
  "type": "object",
  "additionalProperties": {},
  "description": "The recommendation metadata."
}
```

**Explanation:** The actual semantic owner/schema identity, encoded JSON property and first-dictionary path have retained emitted witnesses in the original rule's scope.

**Coverage status:** Literal original-check scope established.

**Analysis/proposed action:** Retain the finding and exact path without extrapolating per-input defect ownership.

### Cause: retained-wire-predicate-exemption

- **Classification/status:** excluded original-policy scope; suppressedDiagnostics occurrence retained.
- **Project:** `specification/alertsmanagement/resource-manager/Microsoft.AlertsManagement/AlertProcessingRules`.
- **Source:** `specification/alertsmanagement/resource-manager/Microsoft.AlertsManagement/AlertProcessingRules/models.tsp`, snippet line 349; SHA-256 `711ee4baeadb34dabc50bb1b5911f179fce5689537b25c00921bd95682d63fd3`.

```typespec
   */
  #suppress "@azure-tools/typespec-azure-resource-manager/arm-no-record" "FIXME: Update justification, follow aka.ms/tsp/conversion-fix for details"
  tags?: Record<string>;
}

/**
```

Retained `projects/specification/alertsmanagement/resource-manager/Microsoft.AlertsManagement/AlertProcessingRules/swagger/stable/2021-08-08/AlertProcessingRules.json`, literal path `["definitions", "ManagedResource", "properties", "tags"]`:

```json
{
  "type": "object",
  "additionalProperties": {
    "type": "string"
  },
  "description": "Resource tags"
}
```

**Explanation:** The retained emitted dictionary witnesses at the actual semantic target are outside the original selector's definitions, truthiness or exact immediate-key predicate.

**Coverage status:** Literal retained target outside the original predicate.

**Analysis/proposed action:** Exclude only that proved occurrence from the scorecard; preserve its raw warning.

### Cause: exact-encoded-immediate-key-policy

- **Classification/status:** excluded original-policy scope; suppressedDiagnostics occurrence retained.
- **Project:** `specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement`.
- **Source:** `specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement/models.tsp`, snippet line 1889; SHA-256 `72c436f440e51f6b8eb6f088a4326756e3d6702072d4dae430c89310dd2ce468`.

```typespec
   */
  #suppress "@azure-tools/typespec-azure-resource-manager/arm-no-record" "FIXME: Update justification, follow aka.ms/tsp/conversion-fix for details"
  tags?: Record<string>;
}

/**
```

No emitted counterpart is asserted for this exclusion/unknown. Actual semantic metadata proof:

```json
{
  "semanticJsonProperty": "tags",
  "firstDictionaryPaths": [[]],
  "sourceVersionRename": false,
  "serializationGuard": {
    "resolvedRenameProof": {
      "completeTargetAndSourcePropertyAncestryQueried": true,
      "cycleDetected": false,
      "entries": [
        {
          "source": {
            "sourceFile": "models.tsp",
            "line": 1891,
            "column": 3
          },
          "renames": []
        },
        {
          "source": {
            "sourceFile": "models.tsp",
            "line": 1891,
            "column": 3
          },
          "renames": []
        },
        {
          "source": {
            "sourceFile": "models.tsp",
            "line": 1891,
            "column": 3
          },
          "renames": []
        }
      ]
    },
    "ownerSerialization": {
      "kind": "Model",
      "typeName": "CSharpApiGatewayPatch",
      "inline": false,
      "friendlyName": null,
      "autorestReference": null,
      "externalTypeReference": null
    },
    "valueSerialization": {
      "kind": "Model",
      "typeName": "Record<string>",
      "inline": true,
      "friendlyName": null,
      "autorestReference": null,
      "externalTypeReference": null
    },
    "firstDictionaryTypes": [
      {
        "kind": "Model",
        "typeName": "Record<string>",
        "inline": true,
        "friendlyName": null,
        "autorestReference": null,
        "externalTypeReference": null
      }
    ],
    "propertyReference": null,
    "propertyExternalReference": null,
    "historicalPropertyTypes": [],
    "allVersionHttpClosure": {
      "method": "All HTTP operation parameter/return roots; properties, indexers, bases, derived/source models, anonymous/named unions, tuples and every recorded historical property/return type. Authored-node matches retained conservatively.",
      "omitUnreachableTypesExplicitlyTrue": false,
      "httpMetadataErrors": [],
      "httpServices": 1,
      "httpOperations": 636,
      "reachableTypes": 23749,
      "historicalTypeEdges": 1885,
      "ownerReachable": true,
      "diagnosticTargetReachable": true
    }
  }
}
```

**Explanation:** The compiler-resolved JSON key is an exact original-rule exemption and the first dictionary is a directly inline property value. Actual compiler/emitter metadata excludes friendly-name hoisting, reference overrides and historical property-type changes; source version-renaming does not apply.

**Coverage status:** Conservative exact-key policy exclusion.

**Analysis/proposed action:** Require complete rename ancestry and serialization/history/reference guards; a source spelling or AST flag alone is insufficient.

### Cause: no-exact-wire-or-policy-proof

- **Classification/status:** unassessed original-policy scope; suppressedDiagnostics occurrence retained.
- **Project:** `specification/app/resource-manager/Microsoft.App/ContainerApps`.
- **Source:** `specification/app/resource-manager/Microsoft.App/ContainerApps/models.tsp`, snippet line 19; SHA-256 `ef791176ac3492e469f8ca6c6fdb8236aa80c6d9966c0b2aabc825414c5cb8cd`.

```typespec
 */
#suppress "@azure-tools/typespec-azure-resource-manager/arm-no-record" "FIXME: Update justification, follow aka.ms/tsp/conversion-fix for details"
model Object is Record<unknown>;

/**
 * Custom domain verification Id of a subscription
```

No emitted counterpart is asserted for this exclusion/unknown. Actual semantic metadata proof:

```json
{
  "method": "All HTTP operation parameter/return roots; properties, indexers, bases, derived/source models, anonymous/named unions, tuples and every recorded historical property/return type. Authored-node matches retained conservatively.",
  "omitUnreachableTypesExplicitlyTrue": true,
  "httpMetadataErrors": [],
  "httpServices": 1,
  "httpOperations": 209,
  "reachableTypes": 8394,
  "historicalTypeEdges": 689,
  "ownerReachable": true,
  "diagnosticTargetReachable": true
}
```

**Explanation:** The enriched semantic target has no exact retained first-dictionary witness or independently sufficient policy/version exclusion.

**Coverage status:** Saved evidence leaves this representation unassessed.

**Analysis/proposed action:** Keep the residual; it is neither compliant, excluded nor automatically a missing production check.

### Cause: absent-selected-version

- **Classification/status:** excluded original-policy scope; suppressedDiagnostics occurrence retained.
- **Project:** `specification/app/resource-manager/Microsoft.App/ContainerApps`.
- **Source:** `specification/app/resource-manager/Microsoft.App/ContainerApps/models.tsp`, snippet line 7949; SHA-256 `ef791176ac3492e469f8ca6c6fdb8236aa80c6d9966c0b2aabc825414c5cb8cd`.

```typespec
  @added(Versions.v2026_03_02_preview)
  @removed(Versions.v2026_07_01)
  customizedKeys?: Record<string>;
}

/**
```

No emitted counterpart is asserted for this exclusion/unknown. Actual semantic metadata proof:

```json
[
  {
    "selectedVersionValue": "2026-07-01",
    "selectedEnumMember": "v2026_07_01",
    "state": "Removed",
    "added": [
      {
        "name": "v2026_03_02_preview",
        "value": "2026-03-02-preview"
      }
    ],
    "removed": [
      {
        "name": "v2026_01_01",
        "value": "2026-01-01"
      },
      {
        "name": "v2026_07_01",
        "value": "2026-07-01"
      }
    ],
    "noMapMeansUnavailable": false
  }
]
```

**Explanation:** The pinned versioning API marks this declaration or its containing model absent at the exact retained API version.

**Coverage status:** Exact semantic availability proves absence at the retained version.

**Analysis/proposed action:** Keep the source-mode finding raw while excluding this absent target only from the stated emitted-version policy.

### Cause: outside-all-version-http-type-closure

- **Classification/status:** excluded original-policy scope; suppressedDiagnostics occurrence retained.
- **Project:** `specification/monitor/resource-manager/Microsoft.Insights/Insights/ActionGroupsApi`.
- **Source:** `specification/monitor/resource-manager/Microsoft.Insights/Insights/Common/main.tsp`, snippet line 326; SHA-256 `514eb6b343dd2eee007bded46593d2dd83a4608167c9b3e571a3a94858d01640`.

```typespec
   */
  #suppress "@azure-tools/typespec-azure-resource-manager/arm-no-record" "FIXME: Update justification, follow aka.ms/tsp/conversion-fix for details"
  info?: Record<unknown>;
}

#suppress "@azure-tools/typespec-azure-core/documentation-required" "FIXME: Update justification, follow aka.ms/tsp/conversion-fix for details"
```

No emitted counterpart is asserted for this exclusion/unknown. Actual semantic metadata proof:

```json
{
  "method": "All HTTP operation parameter/return roots; properties, indexers, bases, derived/source models, anonymous/named unions, tuples and every recorded historical property/return type. Authored-node matches retained conservatively.",
  "omitUnreachableTypesExplicitlyTrue": true,
  "httpMetadataErrors": [],
  "httpServices": 1,
  "httpOperations": 9,
  "reachableTypes": 711,
  "historicalTypeEdges": 43,
  "ownerReachable": false,
  "diagnosticTargetReachable": false,
  "emitterLroFinalResultRootsIncluded": true,
  "emitterLroFinalResultRoots": 1
}
```

**Explanation:** With omit-unreachable-types explicitly enabled, neither the owner nor the actual diagnostic target/source node occurs in the conservative HTTP type closure, including historical property/return types and every HTTP operation's LRO finalResult emission root. No exact retained dictionary witness exists.

**Coverage status:** Both owner and target are outside the qualified HTTP/historical/LRO-final-result closure.

**Analysis/proposed action:** Require the explicit omission policy and emitter-root flag. Do not extrapolate absence from the owner alone or call all possible emission routes proven.

### Cause: lro-final-state-wire-witness

- **Classification/status:** included original-policy scope; rawDiagnostics occurrence retained.
- **Project:** `specification/network/resource-manager/Microsoft.Network/Network/Network`.
- **Source:** `specification/network/resource-manager/Microsoft.Network/Network/Network/BgpConnection.tsp`, snippet line 108; SHA-256 `0cfa3e6fcedd4be1fce41146d963ed9c4a3add9b7a4a116fee3512924904d4fd`.

```typespec
  listLearnedRoutes is VirtualHubBgpConnectionOps.ActionAsync<
    BgpConnection,
    void,
    void,
    Response =
      | Record<PeerRoute[]>
      | ArmAcceptedLroResponse<LroHeaders = ArmLroLocationHeader<FinalResult = PeerRouteList> &
          Azure.Core.Foundations.RetryAfterHeader>,
    OverrideErrorType = CloudError
  >;
```

Retained `projects/specification/network/resource-manager/Microsoft.Network/Network/Network/swagger/stable/2026-03-01/virtualWan.json`, literal path `["definitions", "Record<PeerRoute[]>"]`:

```json
{
  "type": "object",
  "additionalProperties": {
    "items": {
      "$ref": "#/definitions/PeerRoute"
    },
    "type": "array"
  }
}
```

Actual reference chain:

```json
[
  {
    "from": [
      "paths",
      "/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Network/virtualHubs/{hubName}/bgpConnections/{connectionName}/learnedRoutes",
      "post",
      "x-ms-long-running-operation-options",
      "final-state-schema"
    ],
    "to": ["definitions", "Record<PeerRoute[]>"],
    "kind": "explicit-lro-final-state-schema"
  }
]
```

Strict frozen-C2 metadata identifies the actual diagnosed return dictionary as getLroMetadata.finalResult, with computed name Record<PeerRoute[]>; the actual operation extension resolves to that exact retained pointer:

```json
{
  "finalResultMetadata": {
    "serialization": {
      "kind": "Model",
      "typeName": "Record<Microsoft.Network.PeerRoute[]>",
      "inline": true,
      "friendlyName": null,
      "autorestReference": null,
      "externalTypeReference": null
    },
    "schemaName": "Record<PeerRoute[]>",
    "firstDictionaryPaths": [[]],
    "matchesDiagnosedReturnDictionary": true
  },
  "actualFinalStateSchemaReference": "#/definitions/Record%3CPeerRoute%5B%5D%3E"
}
```

**Explanation:** The actual semantic owner/schema identity, encoded JSON property and first-dictionary path have retained emitted witnesses in the original rule's scope.

**Coverage status:** Actual operation-to-generated-definition relation establishes scope.

**Analysis/proposed action:** Retain both independent operation occurrences sharing the literal definition; no name guess, 2→1 inference or deduplication.

### Cause: local-reference-wire-witness

- **Classification/status:** included original-policy scope; suppressedDiagnostics occurrence retained.
- **Project:** `specification/recoveryservicesbackup/resource-manager/Microsoft.RecoveryServices/RecoveryServicesBackup`.
- **Source:** `specification/recoveryservicesbackup/resource-manager/Microsoft.RecoveryServices/RecoveryServicesBackup/models.tsp`, snippet line 4109; SHA-256 `28ecf1e631cde1208d72835162ec934b6f832ba581ee77cc9abeae0444ca2731`.

```typespec
   */
  #suppress "@azure-tools/typespec-azure-resource-manager/arm-no-record" "FIXME: Update justification, follow aka.ms/tsp/conversion-fix for details"
  kpisHealths?: Record<KPIResourceHealthDetails>;

  /**
   * Last backup operation status.
```

Retained `projects/specification/recoveryservicesbackup/resource-manager/Microsoft.RecoveryServices/RecoveryServicesBackup/swagger/stable/2026-11-01/bms.json`, literal path `["definitions", "AzureIaaSVMProtectedItem", "properties", "kpisHealths"]`:

```json
{
  "type": "object",
  "additionalProperties": {
    "$ref": "#/definitions/KPIResourceHealthDetails"
  },
  "description": "Health details of different KPIs"
}
```

Actual reference chain:

```json
[
  {
    "from": ["definitions", "AzureIaaSClassicComputeVMProtectedItem", "allOf", 0, "$ref"],
    "to": ["definitions", "AzureIaaSVMProtectedItem"]
  }
]
```

**Explanation:** The actual semantic owner/schema identity, encoded JSON property and first-dictionary path have retained emitted witnesses in the original rule's scope.

**Coverage status:** Exact local allOf/ref chain reaches an eligible base dictionary.

**Analysis/proposed action:** Keep each copied-owner warning. Shared emission is not permission to deduplicate or approve ownership policy.

## SQL and Network

### SQL

SQL has 341 raw observations over 11 file-independent literal paths: three paths each occur in 111 recorded inputs and eight occur once. Eleven TypeSpec findings are confirmed in scope; 15 raw findings are excluded. The gap is `341−11=3×(111−1)=330`. Original input-fallback provenance remains intact; repeated input observations do not prove exact source-to-each-input defect ownership.

### Network

Nine property targets account for 83 raw observations (16+16+9+9+15+15+1+1+1), contributing 74 repeated-property occurrences. The remaining 11 observations are one selector-parent artifact and ten occurrences of the generated Record<PeerRoute[]> definition. Two captured Bgp operations now have explicit final-state-schema ownership witnesses, so Network has 11 included findings and `94−11=74+1+(10−2)=83`.

Both operations' saved x-ms-long-running-operation-options.final-state-schema values are `#/definitions/Record%3CPeerRoute%5B%5D%3E`. The frozen metadata proves strict finalResult identity with each diagnosed return dictionary, and the computed OpenAPI name resolves to that exact pointer. This is an actual operation-to-definition relation, not name similarity. The two independent operation diagnostics are retained even though they share a definition.

The input-fallback count also happens to be 83, but it is a different provenance unit and is not substituted for the scoped gap. Exact source ownership of every fallback input occurrence remains unassessed; the explicit LRO relation does not rewrite sourceDocuments or reported-source provenance.

#### Actual source: listLearnedRoutes

`specification/network/resource-manager/Microsoft.Network/Network/Network/BgpConnection.tsp:108–117` (full file SHA-256 `0cfa3e6fcedd4be1fce41146d963ed9c4a3add9b7a4a116fee3512924904d4fd`):

```typespec
  listLearnedRoutes is VirtualHubBgpConnectionOps.ActionAsync<
    BgpConnection,
    void,
    void,
    Response =
      | Record<PeerRoute[]>
      | ArmAcceptedLroResponse<LroHeaders = ArmLroLocationHeader<FinalResult = PeerRouteList> &
          Azure.Core.Foundations.RetryAfterHeader>,
    OverrideErrorType = CloudError
  >;
```

Actual `post` operation `/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Network/virtualHubs/{hubName}/bgpConnections/{connectionName}/learnedRoutes` uses final-state-schema `#/definitions/Record%3CPeerRoute%5B%5D%3E`. Both the Record response and ArmAcceptedLroResponse/FinalResult lines are retained.

#### Actual source: listAdvertisedRoutes

`specification/network/resource-manager/Microsoft.Network/Network/Network/BgpConnection.tsp:123–132` (full file SHA-256 `0cfa3e6fcedd4be1fce41146d963ed9c4a3add9b7a4a116fee3512924904d4fd`):

```typespec
  listAdvertisedRoutes is VirtualHubBgpConnectionOps.ActionAsync<
    BgpConnection,
    void,
    void,
    Response =
      | Record<PeerRoute[]>
      | ArmAcceptedLroResponse<LroHeaders = ArmLroLocationHeader<FinalResult = PeerRouteList> &
          Azure.Core.Foundations.RetryAfterHeader>,
    OverrideErrorType = CloudError
  >;
```

Actual `post` operation `/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Network/virtualHubs/{hubName}/bgpConnections/{connectionName}/advertisedRoutes` uses final-state-schema `#/definitions/Record%3CPeerRoute%5B%5D%3E`. Both the Record response and ArmAcceptedLroResponse/FinalResult lines are retained.

## Retained special groups

[Previously investigated source/schema examples](https://github.com/msyyc/typespec-azure/blob/a70dc555f84c76aa7921d741b64ea3fde5840a90/migration-evidence/tasks/avoid-additional-properties/evidence-details.md#deviceregistry) remain immutable and applicable to the unchanged C2/003 raw observations:

- **DeviceRegistry:**31 Swagger versus26 included TypeSpec;21 authored dictionary sites plus ten Swagger Update occurrences versus21 source-site and five additional copied-source warnings. Two tags warnings stay excluded. Difference+5, not a reason to drop copied diagnostics.
- **HCP:**4 Swagger versus2 TypeSpec: the same two controlPlaneOperators/dataPlaneOperators dictionaries occur in normal and Update schemas. Difference+2; no extra authored warning is fabricated.
- **SecurityInsights:**35 versus 33; literal fields named additionalProperties also cause two containing properties maps to satisfy the recursive selector. Difference+2. The analogous six additional parent artifacts below remain literal predicate observations, not additional authored dictionaries.

## Selector and nested dictionary differences

The 11 other Swagger-higher scoped projects total68 Swagger versus57 included TypeSpec. Their+11is disjoint: six selector-parent artifacts, two nested dictionary-node/field differences, and three shared Compute identity-schema observations. The latter have a separate external-source qualification below.

| Project                                                                                    | Swagger | Included TypeSpec | Difference | Evidenced cause / proposed action                                                                                                                                                                                                                                                                                                        |
| ------------------------------------------------------------------------------------------ | ------: | ----------------: | ---------: | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `specification/datamigration/resource-manager/Microsoft.DataMigration/DataMigration`       |      34 |                33 |         +1 | The selected properties container is not itself a dictionary schema: a literal field named additionalProperties makes the containing map satisfy the recursive selector. Propose no fabricated TypeSpec parent warning; policy acceptance remains with reviewers.                                                                        |
| `specification/compute/resource-manager/Microsoft.Compute/Compute/ComputeGallery`          |       9 |                 8 |         +1 | The identical retained common-types/v1/common.json contains this literal dictionary at the recorded path/range. Preserve original input-fallback provenance; do not rewrite it as a reported source or credit an unrelated name-exempt native identity-field warning. External/shared-schema responsibility remains a reviewer decision. |
| `specification/hdinsight/resource-manager/Microsoft.HDInsight/HDInsight`                   |       8 |                 7 |         +1 | Retain both emitted dictionary-node observations and the one property-target diagnostic. The outer Record is diagnosed; do not manufacture a second source warning to equalize nested emitted-node counts.                                                                                                                               |
| `specification/resources/resource-manager/Microsoft.Resources/deployments`                 |       7 |                 6 |         +1 | Retain both emitted dictionary-node observations and the one property-target diagnostic. The outer Record is diagnosed; do not manufacture a second source warning to equalize nested emitted-node counts.                                                                                                                               |
| `specification/compute/resource-manager/Microsoft.Compute/Compute/Compute`                 |       2 |                 1 |         +1 | The identical retained common-types/v1/common.json contains this literal dictionary at the recorded path/range. Preserve original input-fallback provenance; do not rewrite it as a reported source or credit an unrelated name-exempt native identity-field warning. External/shared-schema responsibility remains a reviewer decision. |
| `specification/consumption/resource-manager/Microsoft.Consumption/Consumption`             |       2 |                 1 |         +1 | The selected properties container is not itself a dictionary schema: a literal field named additionalProperties makes the containing map satisfy the recursive selector. Propose no fabricated TypeSpec parent warning; policy acceptance remains with reviewers.                                                                        |
| `specification/impact/resource-manager/Microsoft.Impact/Impact`                            |       2 |                 1 |         +1 | The selected properties container is not itself a dictionary schema: a literal field named additionalProperties makes the containing map satisfy the recursive selector. Propose no fabricated TypeSpec parent warning; policy acceptance remains with reviewers.                                                                        |
| `specification/azurestackhci/resource-manager/Microsoft.AzureStackHCI/StackHCI`            |       1 |                 0 |         +1 | The selected properties container is not itself a dictionary schema: a literal field named additionalProperties makes the containing map satisfy the recursive selector. Propose no fabricated TypeSpec parent warning; policy acceptance remains with reviewers.                                                                        |
| `specification/billingbenefits/resource-manager/Microsoft.BillingBenefits/BillingBenefits` |       1 |                 0 |         +1 | The selected properties container is not itself a dictionary schema: a literal field named additionalProperties makes the containing map satisfy the recursive selector. Propose no fabricated TypeSpec parent warning; policy acceptance remains with reviewers.                                                                        |
| `specification/compute/resource-manager/Microsoft.Compute/Compute/ComputeDisk`             |       1 |                 0 |         +1 | The identical retained common-types/v1/common.json contains this literal dictionary at the recorded path/range. Preserve original input-fallback provenance; do not rewrite it as a reported source or credit an unrelated name-exempt native identity-field warning. External/shared-schema responsibility remains a reviewer decision. |
| `specification/subscription/resource-manager/Microsoft.Subscription/Subscription`          |       1 |                 0 |         +1 | The selected properties container is not itself a dictionary schema: a literal field named additionalProperties makes the containing map satisfy the recursive selector. Propose no fabricated TypeSpec parent warning; policy acceptance remains with reviewers.                                                                        |

For the six parent-map artifacts (DataMigration,Consumption,Impact,StackHCI,BillingBenefits,Subscription), the exact retained properties map contains a field literally named additionalProperties. The map is selected even though it is not itself a dictionary schema. The original SecurityInsights source/JSON example proves the same predicate behavior; each additional literal map is retained in count-gap-details-006.json.

Representative retained parent-map fragment:

```json
{
  "additionalProperties": {
    "type": "object",
    "description": "Unmatched properties from the message are deserialized in this collection.",
    "additionalProperties": {},
    "readOnly": true
  }
}
```

Do not add a fabricated TypeSpec parent-map diagnostic to equalize those six observations. This is a proposed non-duplication decision, not approval of a policy retirement.

### Nested dictionary values

Actual deployments source at models.tsp:629:

```typespec
extensionConfigs?: Record<Record<DeploymentExtensionConfigItem>>;
```

Actual HDInsight source at models.tsp:1922,1932:

```typespec
alias ClusterConfiguration = Record<string>;
configurations?: Record<ClusterConfiguration>;
```

Each outer object contains an inner additionalProperties dictionary node, so the Swagger predicate reports two nodes while the source rule reports one field target. Keep both emitted observations and the captured field warning (+1perproject); do not manufacture another warning. Full literal paths/schema fragments and original source hashes are retained in the grouped asset.

## Shared and external schema responsibility

The Compute,ComputeDisk and ComputeGallery extra observations each have retained common-types/v1/common.json containing literal definitions.UserAssignedIdentities at recorded lines227–245. All three source files have SHA-256 `0339076f3c6bbbeaa6a4d017b3216c50b92c4bf8d7282807480e682afe3e13c1`; the new hash index records the three exact retained paths without copying their bodies.

Their original sourceDocuments remain[] and attribution remains input-fallback. Locating the literal shared file is corroboration, not rewriting the original linter provenance as reported-source evidence.

Actual ComputeGallery GalleryIdentity source at models.tsp:617–618 includes an authored arm-no-record suppression and:

```typespec
userAssignedIdentities?: Record<UserAssignedIdentitiesValue>;
```

That captured lowercase immediate-key warning is excluded from the original policy. It is not credited to the distinct capitalized external definitions.UserAssignedIdentities. The+3 shared-schema responsibility remains a reviewer decision, not automatic retirement or production JSON/reference parsing.

BatchPricings has two external Extension.additionalExtensionProperties occurrences and zero corresponding authored source dictionary warnings. The earlier description of an empty `@useRef` argument was incorrect: the frozen source has `@useRef("./pricings.json#/definitions/PricingProperties")` on an empty model body. The [current dependency proof and policy question](report-authoring/relationships-20261222/README.md#a-nonempty-external-reference-is-not-an-authored-dictionary) supersede that source interpretation. Its unrelated tags warning remains excluded; no project-overlap credit is taken.

## Copied semantic owners

RecoveryServicesBackup has 22 Swagger versus47 included TypeSpec observations. All 25 additional captured copied-owner diagnostics have exact allOf/ref chains to already represented base-property dictionary nodes. The source property, selected semantic owner and reference-chain evidence are retained separately for every occurrence.

For example, the actual copied owner AzureIaaSClassicComputeVMProtectedItem.kpisHealths reaches definitions.AzureIaaSVMProtectedItem.properties.kpisHealths through its literal allOf reference. The code-backed local-reference example above retains source models.tsp:4111 and the exact chain.

**Coverage status:** observed shared emission with distinct captured owners. **Analysis/proposed action:** retain−25without deduplicating by location/path or treating it automatically benign. Authored-owner diagnostic policy remains pending; any implementation change needs its own admitted semantic case/control, not count equalization.

## Remaining 26 occurrences

This is the frozen raw scope inventory, not a claim that all 26 are unknown
valid grouped findings. The current reassessment confirms eight active-source
union keys independently of wire matching; three other keys already have
ordinary valid witnesses. Thirteen additional group-validity outcomes remain
pending. Original occurrences and scope decisions below are not rewritten.

The 26 residuals span 12 projects, with 190 Swagger and 178 confirmed TypeSpec observations plus an unknown scoped contribution `0≤U≤26`. This group contributes `12−U`. These selected-version operation reachability, generic schema identity, visibility and union representations remain genuine saved-evidence limits. The two Network operations are no longer in this residual set because actual LRO-definition relations now prove their scope.

| Project                                                                                            | Exact source target                                                                                                 | Capture               | Saved reason                  |
| -------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- | --------------------- | ----------------------------- |
| `specification/app/resource-manager/Microsoft.App/ContainerApps`                                   | `specification/app/resource-manager/Microsoft.App/ContainerApps/models.tsp:21:7`                                    | suppressedDiagnostics | no-exact-wire-or-policy-proof |
| `specification/app/resource-manager/Microsoft.App/ContainerApps`                                   | `specification/app/resource-manager/Microsoft.App/ContainerApps/models.tsp:3599:3`                                  | suppressedDiagnostics | no-exact-wire-or-policy-proof |
| `specification/compute/resource-manager/Microsoft.Compute/Bulkactions`                             | `specification/compute/resource-manager/Microsoft.Compute/Bulkactions/models.tsp:367:3`                             | suppressedDiagnostics | no-exact-wire-or-policy-proof |
| `specification/compute/resource-manager/Microsoft.Compute/Bulkactions`                             | `specification/compute/resource-manager/Microsoft.Compute/Bulkactions/models.tsp:373:3`                             | suppressedDiagnostics | no-exact-wire-or-policy-proof |
| `specification/compute/resource-manager/Microsoft.Compute/Bulkactions`                             | `specification/compute/resource-manager/Microsoft.Compute/Bulkactions/models.tsp:367:3`                             | suppressedDiagnostics | no-exact-wire-or-policy-proof |
| `specification/compute/resource-manager/Microsoft.Compute/Bulkactions`                             | `specification/compute/resource-manager/Microsoft.Compute/Bulkactions/models.tsp:373:3`                             | suppressedDiagnostics | no-exact-wire-or-policy-proof |
| `specification/containerservice/resource-manager/Microsoft.ContainerService/aks`                   | `specification/containerservice/resource-manager/Microsoft.ContainerService/aks/AgentPoolModels.tsp:269:3`          | suppressedDiagnostics | no-exact-wire-or-policy-proof |
| `specification/datafactory/resource-manager/Microsoft.DataFactory/DataFactory`                     | `specification/datafactory/resource-manager/Microsoft.DataFactory/DataFactory/models.tsp:29:3`                      | suppressedDiagnostics | no-exact-wire-or-policy-proof |
| `specification/discovery/Discovery.Management`                                                     | `specification/discovery/Discovery.Management/client.tsp:123:3`                                                     | suppressedDiagnostics | no-exact-wire-or-policy-proof |
| `specification/discovery/Discovery.Management`                                                     | `specification/discovery/Discovery.Management.Shared/control-plane.tsp:77:3`                                        | suppressedDiagnostics | no-exact-wire-or-policy-proof |
| `specification/edge/resource-manager/Microsoft.Edge/configurationmanager`                          | `specification/edge/resource-manager/Microsoft.Edge/configurationmanager/SchemaVersion.tsp:25:3`                    | rawDiagnostics        | no-exact-wire-or-policy-proof |
| `specification/edge/resource-manager/Microsoft.Edge/configurationmanager`                          | `specification/edge/resource-manager/Microsoft.Edge/configurationmanager/SolutionVersion.tsp:40:3`                  | rawDiagnostics        | no-exact-wire-or-policy-proof |
| `specification/edge/resource-manager/Microsoft.Edge/configurationmanager`                          | `specification/edge/resource-manager/Microsoft.Edge/configurationmanager/SolutionVersion.tsp:47:3`                  | rawDiagnostics        | no-exact-wire-or-policy-proof |
| `specification/edge/resource-manager/Microsoft.Edge/configurationmanager`                          | `specification/edge/resource-manager/Microsoft.Edge/configurationmanager/SolutionTemplateVersion.tsp:33:3`          | rawDiagnostics        | no-exact-wire-or-policy-proof |
| `specification/edge/resource-manager/Microsoft.Edge/configurationmanager`                          | `specification/edge/resource-manager/Microsoft.Edge/configurationmanager/ConfigTemplateVersion.tsp:24:3`            | rawDiagnostics        | no-exact-wire-or-policy-proof |
| `specification/edge/resource-manager/Microsoft.Edge/configurationmanager`                          | `specification/edge/resource-manager/Microsoft.Edge/configurationmanager/SolutionSchema.tsp:28:3`                   | rawDiagnostics        | no-exact-wire-or-policy-proof |
| `specification/edge/resource-manager/Microsoft.Edge/configurationmanager`                          | `specification/edge/resource-manager/Microsoft.Edge/configurationmanager/ConfigTemplateSchema.tsp:28:3`             | rawDiagnostics        | no-exact-wire-or-policy-proof |
| `specification/edge/resource-manager/Microsoft.Edge/configurations`                                | `specification/edge/resource-manager/Microsoft.Edge/configurations/DynamicConfigurationVersion.tsp:26:3`            | rawDiagnostics        | no-exact-wire-or-policy-proof |
| `specification/eventhub/resource-manager/Microsoft.EventHub/Eventhub`                              | `specification/eventhub/resource-manager/Microsoft.EventHub/Eventhub/EHNamespace.tsp:46:3`                          | suppressedDiagnostics | no-exact-wire-or-policy-proof |
| `specification/hybridaks/resource-manager/Microsoft.HybridContainerService/HybridContainerService` | `specification/hybridaks/resource-manager/Microsoft.HybridContainerService/HybridContainerService/models.tsp:503:3` | suppressedDiagnostics | no-exact-wire-or-policy-proof |
| `specification/migrate/resource-manager/Microsoft.Migrate/Waves`                                   | `specification/migrate/resource-manager/Microsoft.Migrate/Waves/Common/ArmModels/MigrateProject.tsp:34:3`           | suppressedDiagnostics | no-exact-wire-or-policy-proof |
| `specification/migrate/resource-manager/Microsoft.Migrate/Waves`                                   | `specification/migrate/resource-manager/Microsoft.Migrate/Waves/Common/ArmModels/MigrateProject.tsp:69:3`           | suppressedDiagnostics | no-exact-wire-or-policy-proof |
| `specification/resourceconnector/resource-manager/Microsoft.ResourceConnector/ResourceConnector`   | `specification/resourceconnector/resource-manager/Microsoft.ResourceConnector/ResourceConnector/models.tsp:545:3`   | suppressedDiagnostics | no-exact-wire-or-policy-proof |
| `specification/resourceconnector/resource-manager/Microsoft.ResourceConnector/ResourceConnector`   | `specification/resourceconnector/resource-manager/Microsoft.ResourceConnector/ResourceConnector/models.tsp:559:3`   | suppressedDiagnostics | no-exact-wire-or-policy-proof |
| `specification/resources/resource-manager/Microsoft.Resources/deploymentStacks`                    | `specification/resources/resource-manager/Microsoft.Resources/deploymentStacks/models-whatIf.tsp:182:3`             | suppressedDiagnostics | no-exact-wire-or-policy-proof |
| `specification/resources/resource-manager/Microsoft.Resources/deploymentStacks`                    | `specification/resources/resource-manager/Microsoft.Resources/deploymentStacks/models-whatIf.tsp:189:3`             | suppressedDiagnostics | no-exact-wire-or-policy-proof |

## Unfiltered audit

The frozen raw comparison remains 1,535 Swagger versus 1,964 TypeSpec (131 configured+1,833 suppressed). Its independent project audit remains 272 equal-count projects, six Swagger-higher projects totaling +387, and 212 TypeSpec-higher totaling −816: `1535−1964=387−816=−429`, absolute gap 1,203. That is not the new scoped 396–422 comparison. SQL's raw 26 and Network's raw 30 are not substituted for scoped 11 and 11. All 825 exclusions and 26 residuals remain accounted for.

## Inputs, immutable history and replay

Assessed source remains [C2 `5c78ca491d810a3fbefbcd8e4fc43b76031c82a4`](https://github.com/Azure/typespec-azure/commit/5c78ca491d810a3fbefbcd8e4fc43b76031c82a4), tree874f9e43a9423bd05436ea5e8b076262e8f31bc4; ARM JavaScript1043bb27f3189fa21cbe21347a40506cb5c734d302a622590706ddae36361511; compiler1.19.0/coreb2a2faf41ffed43c2cb790c14691709c2b090c2a. Frozen specs6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc and baseline swagger-arm-20261117-6eeeaa99, identity7eebd1aed4f40d8305c29be3ecbf6b4ee4585db2f4b3b1b4fe5c800fac7583d8, remain by reference. Latest-emitted Swagger versus unprojected source-mode and frozen-reference closure limitations are not erased.

[Historical E6 assessment](https://github.com/msyyc/typespec-azure/blob/a70dc555f84c76aa7921d741b64ea3fde5840a90/migration-evidence/tasks/avoid-additional-properties/migration.md), [complete semantic/test/count evidence](https://github.com/msyyc/typespec-azure/blob/a70dc555f84c76aa7921d741b64ea3fde5840a90/migration-evidence/tasks/avoid-additional-properties/evidence-details.md), [source binding](https://github.com/msyyc/typespec-azure/blob/a70dc555f84c76aa7921d741b64ea3fde5840a90/migration-evidence/tasks/avoid-additional-properties/runs/full-native-003/source-binding.json), [raw run manifest](https://github.com/msyyc/typespec-azure/blob/a70dc555f84c76aa7921d741b64ea3fde5840a90/migration-evidence/tasks/avoid-additional-properties/runs/full-native-003/manifest.json), [validation](https://github.com/msyyc/typespec-azure/blob/a70dc555f84c76aa7921d741b64ea3fde5840a90/migration-evidence/tasks/avoid-additional-properties/runs/full-native-003/validation/final-package-gate-003.json), [C1 review](https://github.com/msyyc/typespec-azure/blob/a70dc555f84c76aa7921d741b64ea3fde5840a90/migration-evidence/tasks/avoid-additional-properties/runs/full-native-002/review-A-round1.json), [A procedural audit](https://github.com/msyyc/typespec-azure/blob/a70dc555f84c76aa7921d741b64ea3fde5840a90/migration-evidence/tasks/avoid-additional-properties/evidence-data-003/review-audit-003.json), [recovery](https://github.com/msyyc/typespec-azure/blob/a70dc555f84c76aa7921d741b64ea3fde5840a90/migration-evidence/tasks/avoid-additional-properties/runs/full-native-003/recovery.json) and [failed administrative-wrapper/direct handoff](https://github.com/msyyc/typespec-azure/blob/a70dc555f84c76aa7921d741b64ea3fde5840a90/migration-evidence/tasks/avoid-additional-properties/runs/full-native-003/administrative-reconciliation.json) remain immutable direct links, not stale proposed-E4 prose. No original migration-PR identity is invented; legacy gist disposition categories are not the observation baseline here.

The new005 asset contains final class006, raw 369/103/23/86/24 proof subsets, the explicit closure-reconciliation supplement, all five actual MJS producers, final controls/driver/modules and current qualified method review. Two published exporters change only AREA to required argparse --area; their raw/published hashes are retained and both reproduce the approved reader/count-gap bytes exactly. LRO closure statistics are deliberately recomputed; legacy runner flags are qualified rather than silently asserted as full equality.

Recovery selects the old ledger/source/Swagger-observation/coverage members from the existing003 archive. Archived coverage is 47 bytes smaller than local raw coverage; separate hashes and exact classifier-used-field equality are recorded, not whole-byte equality. The new asset contains no old003 payload bodies, baseline Swagger bodies, full baseline metadata, large source catalog, dependencies, raw logs or private data.

Run `tools/run-attribution-replay-005.py --archive-003 <verified003asset> --dataset <already-recovered-baseline-dataset> --area <recovered-area> --receipt <new-result.json>`. Its compact dataset metadata contains only sourcePath/swaggerFiles/apiVersion plus the original metadata hash, and 530 primary plus three shared-source hash records. Offline replay passed 41 controls and 533 hash entries, with byte-exact equality of all five final result files, including the 9,209,393-byte ledger. This offline replay invokes no compiler/emitter; earlier bounded metadata passes did run the frozen C2 linter. That local preparation is now supplemented by the first actual published-asset recovery below; neither replay recompiles metadata or regenerates Swagger.

## Published attribution recovery

- **Reviewed initial commit:** [`539e6b2aee09cd2021d2cb9c896f2e56f046c3c4`](https://github.com/msyyc/typespec-azure/blob/539e6b2aee09cd2021d2cb9c896f2e56f046c3c4/migration-evidence/tasks/avoid-additional-properties/migration.md), tree `aa45481dcbc5a7ae217feb8245f91d043ddf9e09`. All six committed Git blob bytes/hashes and deterministic committed report links passed before the normal stable-branch push; actual remote/report/artifact readback matched. The initial commit accurately recorded new-asset recovery pending and remains immutable.
- **Unique release:** [evidence-arm-no-record-attribution-005-20261221-26ca62344f10](https://github.com/msyyc/typespec-azure/releases/tag/evidence-arm-no-record-attribution-005-20261221-26ca62344f10), release ID `RE_kwDOS0_vxc4dRA3g`, targets that actual commit. [Asset `arm-no-record-6460-attribution-005-26ca62344f10.tar.gz`](https://github.com/msyyc/typespec-azure/releases/download/evidence-arm-no-record-attribution-005-20261221-26ca62344f10/arm-no-record-6460-attribution-005-26ca62344f10.tar.gz), API asset 915148002, is 1,342,640 bytes with SHA-256 `402fae41cb4a588a22b1d0d24e47aa5376c6aea8e3f4aa9c1e740dfa6628e966`. It was uploaded once and its first actual download/hash matched; no overwrite or uncertain retry occurred.
- **First fresh recovery:** the actual remote commit/tree and all six blob hashes matched; 654 unique safe file members and 653 integrity entries passed. Using the already verified 003 archive and baseline by reference, the published helpers passed 41 controls, 533 selected hash entries, byte-exact equality of all five final result files and both AREA-parameterized exporters.
- **Retained evidence:** the downloaded new archive, all 654 original published payload members, replay receipt and published helper originals remain in the persistent ignored evidence role. Runtime-restored 003 inputs and the baseline were not republished or duplicated in the new asset. The full BGP Record-response contexts and two independent captured LRO operation findings remained intact.
- **Cleanup:** the [verification checkpoint](attribution/005/recovery-verification-checkpoint.json) preceded the **first** exact task-owned checkout cleanup. Recursive physical containment/no-reparse checks and process quiescence passed; temporary baseline references were removed. The [final recovery receipt](attribution/005/recovery.json) was recorded only after cleanup succeeded.

[Publication audit](attribution/005/publication.json) retains actual commit/tree, stable/immutable URLs, release/asset IDs and blob hashes. This is saved-evidence reading/offline classification proof, not another native coverage or Swagger run. Earlier bounded metadata passes did run the frozen C2 linter. Source A4/3 remains paused, B remains unrun and the distinct postmerge suite remains red; publication/recovery does not grant overall workflow acceptance.

## Public postmerge consumer execution

[Merged Azure/azure-rest-api-specs#49184](https://github.com/Azure/azure-rest-api-specs/pull/49184) retains135 annotations across 46 files. It is no longer described as draft. The previous [C2 consumer causality](https://github.com/msyyc/typespec-azure/blob/a70dc555f84c76aa7921d741b64ea3fde5840a90/migration-evidence/tasks/avoid-additional-properties/consumer-evidence/public-c2/causality.md) is historical pre-merge evidence, not rewritten.

[Postmerge attempt50746804290/1](https://github.com/Azure/typespec-azure/actions/runs/50746804290/attempts/1) has 0arm-no-record diagnostics,610 passed/2 failed of612 projects, and10 pre-existing use-operation-decorator warnings. The suite is still red. Four exact generated-file diff blocks recur in the older C2 run; their original root cause remains unresolved, so neither the counts nor repeated blocks prove all changes unrelated to every package/emitter/configuration effect.

Actual tested TypeSpec head06bbf992ffb32e115b724865b67244a780176bb2/ARM0.75.1 is distinct from frozenC2/0.75.0. Matching ARM/AutoRest source, core/lock and selected consumer tree do not erase auth/package-closure changes. Consumer source60c282578590572a6cd7989fbe91f7bb5ef3dbe3 is reconciled from stable branch/tree evidence, not an emitted cloned-SHA receipt. [Compact postmerge summary](consumer-evidence/postmerge/summary.json) links sanitized causal/addendum proof and raw input hashes in the asset. No new PR or generated-output repair is proposed.

## Gap analysis and decision

The final saved metadata reduces unassessed scope by 1,873 occurrences, leaving 26 genuine residuals without changing source or raw findings. It includes explicit operation-to-LRO-definition proof and qualified emitter-root closure, not broad Record-name matching. All scoped difference groups are accounted for; copied-owner policy and external/shared responsibility remain reviewer decisions.

No one-to-one defect pairing, full functional equivalence, approved retirement or automatic count-equalization fix is claimed. Source A remains procedurally paused after the real 4/3 source-fixer correction deviation; B has not run. Reviewed initial publication and first fresh asset recovery are verified. Administrative record publication remains a separate exact-approval step; it does not resume those actions or declare the workflow accepted. The distinct postmerge suite remains red independently of zero Record findings.
