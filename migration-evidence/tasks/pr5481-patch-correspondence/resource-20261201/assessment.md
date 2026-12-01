# Resource-associated PATCH assessment

## Differing project and diagnostic groups

The [complete grouped difference inventory](differences.md) starts with every
project whose observed in-scope count differs, followed by its exact Swagger
and TypeSpec target identities. All 487 projects remain in [analysis.json](analysis.json).
323 projects have more Swagger findings,
13 more TypeSpec findings and 151 equal counts.
Directional excesses are 1166 and 38;
their net is 1128, not an equivalent-defect measurement.

Conservative location summaries retain 740
Swagger occurrence keys and 740
file-independent path keys; TypeSpec has
210 configured and
186 scoped observed source keys.
These are not equivalent-defect identities and do not replace raw counts.

These are related check-family/source groups, not a canonical cross-engine
defect identity. The old schema-only assessment remains 1,132 excluded metadata/
input-schema findings and 182 retained occurrences. The latter comprise 148
name/input records, 32 value records and two missing-body occurrences. No old
TypeSpec conclusion is silently relabelled as a final-source execution.
All historical report directories remain immutable.

## Counting and suppression

- Registered full-run observations: 210 warnings. Include 182 membership,
  one type, one missing-body and one empty-body finding; exclude 23 tags and
  two generic object-body warnings from this singleton correspondence mapping.
  No mapping to `ConsistentPatchProperties` is added.
- [analysis.json](analysis.json) keeps every configured warning's original
  index, scope decision, source observation, predicate/decision indexes and
  path/type contexts. Distinct warnings sharing a position are not collapsed.
- The source observer reexecutes instrumented production logic. Its 80
  configured diagnostic multisets reproduce the rejected candidate exactly;
  its exact admission-head rule shadows reproduce all 80 historical multisets.
  The final source differs only in the repaired type helper. Unchanged resource
  branches and surviving exact warning identities can reuse those observations;
  rejected type decisions are labelled provisional, not final verdicts.
- Four **source-reexecution suppression probes** were observed in that 80-project
  subset: Quota's missing body and tags in Automation, DomainServices and
  RecoveryServicesBackup. These are not registered pre-suppression callbacks.
  They remain separate from the 185 configured in-scope findings.
- A bounded [actual registered capture](registered-capture/capture-1.json)
  independently observes Quota's missing-body callback before forwarding the
  unchanged diagnostic to the original linter context. The compiler suppresses
  it. The two inspected projects are Quota and MachineLearningServices;
  their configured diagnostic arrays and runtime-package receipts equal the
  full-run arrays exactly. The public registered factory is invoked once per
  project; no direct rule replay supplies these callbacks. Thus the reported
  observed total is **185 + 1 = 186**. It is not an exhaustive suppression-inclusive
  corpus total. MachineLearningServices also confirms the surviving type warning.
- Four historical route-context gaps were checked directly against pinned
  authored source and the prior source-reference ledger: Automation, DataBoxEdge,
  OffAzure and ServiceFabric. They are explicitly labelled source inspection,
  not invented historical observer traces. OffAzure is restricted to the exact
  `VmwareSiteUpdate.properties` declaration, not all similarly named properties.
- Prior/current location summaries additionally include message family **and
  reported property name**. Otherwise old `createdBy` and new `systemData`
  warnings sharing a spread/fallback position would be falsely matched.

## Membership policy and reporting

The 182 final membership findings comprise 89 absent-at-resource-JSON-path
and 93 non-updateable-resource-input findings. This is diagnostic classification,
not a claim that the actual service API violates its contract. The primary
source is the associated ARM resource, not the PUT body.

Relative to the 85-warning name-only run, 49 named target/family observations
remain, 36 disappear and 161 are added (including 25 excluded tags/body warnings).
Of the 36 removed, 32 leaf reports become seven ancestor reports and four are
accepted because the resource permits them even though PUT does not.
The final 185 configured in-scope warnings can also be accounted as:
**85 - 32 - 4 + 7 + 128 + 1 = 185**. The 128 are additional membership findings;
the last one is the narrow identity-map type warning.

| Project                 | Former leaf warnings | Final ancestor warnings | Authored ancestor                                                       |
| ----------------------- | -------------------: | ----------------------: | ----------------------------------------------------------------------- |
| Automation              |                    6 |                       1 | `RuntimeEnvironmentUpdateParameters.systemData`                         |
| DataBox                 |                    3 |                       1 | `UpdateJobDetails.returnToCustomerPackageDetails`                       |
| DataBoxEdge             |                    1 |                       1 | `DataBoxEdgeDevicePropertiesPatch.edgeProfile`                          |
| KubernetesRuntime       |                   12 |                       1 | `StorageClassPropertiesUpdate.typeProperties`                           |
| MachineLearningServices |                    3 |                       1 | `ClusterUpdateProperties.properties`                                    |
| OffAzure                |                    1 |                       1 | `VmwareSiteUpdate.properties`                                           |
| ServiceFabric           |                    6 |                       1 | `PatchProxyResource.systemData`                                         |
| Total                   |                   32 |                       7 | Same source contract, earlier stopping point; not 32 independent fixes. |

### Ancestor example

**Classification:** count-only/resource-policy change. **Status:** implemented
under the requested resource direction; consumer contract correction remains
the model owner's decision.

KubernetesRuntime `storageclass.tsp:145-150` declares:

```typespec
@visibility(Lifecycle.Read, Lifecycle.Create)
typeProperties: StorageClassTypeProperties;
```

Its PATCH source at 259-263 writes:

```typespec
typeProperties?: StorageClassTypePropertiesUpdate;
```

The old source check emitted 12 leaf reports. The final resource check emits
one `typeProperties` ancestor warning. This is not a polymorphism failure:
the authored resource ancestor is not Update-visible. The saved source decisions
retain the exact operation, resource, path and visibility predicate.
Canonical control: `does not accept a leaf behind a Read-only resource ancestor`.
Sibling declarations and paired recursive shapes retain separate controls.

### Actual PUT tradeoff

**Classification:** changed authority, not a refactor. **Status:** qualified
adoption of review 02; full Swagger/PUT equivalence is not claimed.

Four old warnings are accepted: API Management `expirationDate` and
`stateComment` (each used by service/workspace routes), and Automation
`isEnabled` and webhook `description`. They represent
[six exact retained Swagger occurrences](provenance/qualified-delta-verified.json).
Their final resource counterparts are Update-visible, but the
separate PUT inputs omit them. The exact old pair, current resource counterpart
and accepted path are in `removedDispositions` in [analysis.json](analysis.json).
Canonical control: `accepts Update-only resource input absent from a Create-only PUT`.

The converse also occurs. API Management `UserUpdateParametersProperties`
(`models.tsp:10573-10585`) declares:

```typespec
password?: string;
```

The current associated `UserContract` resource has no `properties.password`,
so the TypeSpec linter reports it. Both
[saved Swagger leaf inventories](../staging-comparison/schema-investigation.json) contain
`password`; Swagger's warning there is instead a **description** difference.
Thus compatible custom PUT membership does not establish resource membership,
and matching physical names does not establish the same defect. This is a
concrete false-positive risk if resource models intentionally omit write-only
API inputs. Do not call the API invalid: owners must align the resource input
model or decide an explicit exception/policy change. No automatic consumer
suppression or broader solver is introduced. Generic absent-member and partial-
resource controls prove the implemented requirement; corpus evidence establishes
the real-service tradeoff, not a new predicate branch.

Unassociated custom HTTP pairs and missing/void PUT bodies are no longer
comparison authorities. Existing fixtures prove both associated-resource
violations and deliberate unassociated exclusion.

## Type regressions

**Originating findings:** 02, 06, 07; 07 remains partly valid.
The first candidate's 271 configured warnings included 62 type warnings.
The final 210 include one; the 61 removals are repairs, not a drop of the old
19 property-constraint warnings.

| Corpus cause                                       | Rejected behavior                                                       | Qualified behavior / canonical evidence                                                                     |
| -------------------------------------------------- | ----------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| Independent `armResourceIdentifier` instantiations | Nominal assignment rejects identically authored identifiers.            | Normalize scalar standard bases; direct/array identifier controls pass.                                     |
| Partial array/dictionary object elements           | Whole-object assignment requires omitted and Read-only resource fields. | Defer model/nested collection contents; array partial/read-only and dictionary read-only controls pass.     |
| Nullable dictionary values                         | Rejects legitimate per-key deletion.                                    | Accept map/property null resets; preserve rejection of null array items unless allowed by the element type. |
| Unknown map value versus identity object           | Accepting names alone misses arbitrary values.                          | Preserve primitive/unknown-to-object mismatch; one shared real-source warning remains.                      |

Five minimized canonical regressions first failed with the earlier 46 cases
still passing; the qualified suite now passes 54. Red/green receipts are under
[validation](validation/5481-fix-dec01-corpus-regressions-red.log).
The helper uses public TypeKit standard-base and assignment APIs. No property
constraint solver or collection-object schema projection is reintroduced.

## Identity-map example

**Classification:** value-check coverage and source/emission multiplicity.
**Status:** narrowly covered.

MachineLearningServices `models.tsp:5735` contains:

```typespec
userAssignedIdentities?: Record<unknown>;
```

The corresponding resource/old PUT value type is
`Record<Azure.ResourceManager.CommonTypes.UserAssignedIdentity | null>`.
Saved Swagger reasons show one same-named PUT candidate and differences in
`additionalProperties`, `title` and `x-nullable`. BatchEndpoints, OnlineEndpoints
and ServerlessEndpoints contribute retained diagnostic indexes 7, 13 and 18.
Each exact operation/path points to the same source declaration and same one
final type warning. Full context links are in `retainedRecordContexts`.
Canonical violating control: `Record<unknown>` versus `Record<{ name?: string }>`;
contrasting partial-object dictionaries are accepted.

## Value boundary

Three of the original 32 omitted value records now have that type warning.
The other 29 have no corresponding value-comparison warning. Some also acquire
resource-membership findings; those do not prove their original value constraint
is covered. Format, numeric/length/item bounds, full enum/encoding contracts
and collection-object contents are not fully compared.

The [historical removed-constraint example](../names-20261117/assessment.md#gap-example-deliberately-omitted-constraint-comparison)
retains the pinned authored/schema excerpts: six string-length, ten item-count,
one numeric-bound and two ARM-resource-ID-format warnings were removed under
the user-approved simplicity tradeoff. None is restored here. The canonical
`does not compare property-level format or value constraints` case protects
that boundary. **Gap analysis and decision:** retain the narrow primitive
checker, defer the solver; reviewers judge this partial migration, not parity.

## Body checks

ProviderHub reports missing body at `ProviderMonitorSetting.tsp:42`.
Quota's corresponding `GroupQuotaSubscriptionId.tsp:98` body is `void` and
has an authored suppression. Its actual registered callback is captured and
included once in the observed total; it is not merely the earlier source probe.
Both explain the two retained missing-body Swagger occurrences. NetApp `Snapshot.tsp:116` supplies
an empty Update-visible input: one additional TypeSpec warning, despite a Swagger
body parameter being present. Existing pinned source examples are in
[body correspondence](../gap-investigation.md#missing-body-correspondence).
Canonical absent/void and effectively empty model controls remain.
The 23 tags and two generic object-body warnings are outside this correspondence check.

## Version selection

The previously identified 13 historical source targets remain source-program
evidence, not selected-version API defects. Pinned examples and removal/version
metadata are retained in
[the historical selection investigation](../names-20261117/assessment.md#historical-declarations-0-swagger--13-typespec).
Twelve ManagedNetworkFabric targets were removed at `2025-07-15`, and NetApp's
`usageThreshold20250901` at `2026-06-15-preview`. No projection or rule-local
history solver is introduced; defer shared support to
[#5875](https://github.com/Azure/typespec-azure/issues/5875).

## Validation and decisions

Final assessed production source `56f741591`, core `41e2a4e70` and all 20 exact-source
archives are pinned. The final corpus is fresh; the Swagger baseline and
staging supplement are unchanged. Nineteen archives match the rejected run
byte-for-byte; only the ARM artifact changed. Built/packed/installed selected
JavaScript equality and every archive member hash are retained in
[artifact provenance](provenance/artifact-members.json).

Executed: 54 canonical cases; ARM build and production no-emit; root format and
type-aware lint; generated rule pages and actual incorrect/correct snippets
(1/0 intended warnings; zero compiler errors); 19 injected, 37 portable controls;
487/487 final projects. Six unrelated portable resource-group fixtures were
predeclared not applicable. Chronus coverage passed without a changeset change.
One-time snippet execution is not continuous documentation testing.

The ad hoc broad test-config no-emit command failed on unrelated pre-existing
rootDir/test/config inputs. Its receipt is retained alongside the passing
production configuration; it is not misrepresented as a passing command.

**Gap analysis and decision:** retain the reviewer-requested resource direction
only with its explicit PUT/source-version/write-only-input tradeoffs; repair
the demonstrated nominal/collection noise; keep the narrow type boundary.
No new rule ID, enablement, dependency or suppression policy was added.
Do not treat raw count alignment as functional equivalence. Native/API policy
acceptance and consumer modeling corrections remain reviewers'/owners' decisions.
The historical public/private suppression proposals are not refreshed or
credited as validation of the redesigned policy.
