# Resolved source-to-Swagger relationships

This supplement replaces the earlier assessment's **technical** pending/pairing
conclusions. It preserves all C2/003 diagnostic identities, original scope
decisions and the immutable Swagger baseline. The [summary](summary.json),
[complete case/edge ledger](case-ledger.json.gz), [emitter witnesses](new-edge-witnesses.json.gz)
and [26 resolved scope questions](resolved-scope-questions.json) are replayable.
One external-schema **policy decision**, not an unknown serialization relationship,
remains.

## Result

| Measurement                                                   |                                           Result |
| ------------------------------------------------------------- | -----------------------------------------------: |
| Previously unmatched valid Swagger dictionary keys now paired |                                         83 of 83 |
| Swagger / TypeSpec paired keys                                |                                    1,108 / 1,061 |
| Recorded edges                                                |             1,110, including 84 additional edges |
| TypeSpec valid keys                                           |                  1,070; no validity-pending keys |
| TypeSpec valid source-only union keys                         |                                                9 |
| Swagger valid keys                                            | 1,117 confirmed; one external-policy key pending |
| Swagger dependency-only exempt keys                           |                                                3 |
| Documented literal-name checks not independently enforced     |                                                9 |

The relation is not a raw-occurrence bijection. The 60 additional paired
TypeSpec keys are 56 previously confirmed keys plus four formerly pending keys.
The generic DataFactory union adds one independently valid source-only key.
Eight other formerly pending keys are outside the selected API policy. Thus
`1,065 + 4 + 1 = 1,070` valid TypeSpec keys and `787 + 8 = 795` outside-policy
keys account for every one of the 1,865 captured location/message keys.

The exact coverage bounds are `1108/1118 .. 1108/1117`, displayed outward as
**99.10%-99.20% predicate-aligned key coverage**. Only the external-policy
denominator remains variable. Nine literal-name predicates are not independently
enforced. This is not operation-level recall or full functional equivalence.

## Shared overlap groups

The report's Equivalent cases row counts **1,059** on both sides. A display
group is one connected portion of the confirmed same-check source-to-wire
relation within one project. It is not the independent number of keys on either
side. [Complete group membership and actual edges](overlap-groups.json.gz)
preserve the distinction:

| Swagger keys in a group | TypeSpec keys in a group | Groups |
| ----------------------: | -----------------------: | -----: |
|                       1 |                        1 |  1,017 |
|                       2 |                        1 |     35 |
|                       3 |                        1 |      4 |
|                       6 |                        1 |      1 |
|                       2 |                        2 |      1 |
|                       1 |                        2 |      1 |
|                   Total |                    Total |  1,059 |

These members reconstruct exactly 1,108 Swagger endpoints, 1,061 TypeSpec
endpoints and 1,110 existing edges. Graph traversal and an independent
disjoint-set partition agree. No edge is added and no raw warning is removed.
The Network group contains two independent LRO operations reaching one
generated dictionary; those operations remain separate. Discovery's two-by-two
relation retains only its recorded edges, not an inferred Cartesian product.
Display grouping does not approve general many-to-many semantic equivalence or
claim that every member is one actionable defect.

Coverage's independent valid-key totals, one-sided key counts and the
Swagger-key percentage keep their existing domains. Only Equivalent cases uses
this shared display unit. Units, multiplicity and pending qualifications belong
in the Explanation column, not in numeric count cells.

## Reading the comparison categories

The columns count **affected grouped findings**, not bugs owned by the named
linter. Functional issues is reserved for confirmed required-behavior gaps.
The earlier `10 / 0` mixed nine literal-name keys with the pending external
pricing decision; its confirmed count is corrected to **9 / 0**. That is one
missing independent TypeSpec predicate across nine observed Swagger keys, not
nine Swagger bugs. No new production defect or diagnostic was created by this
classification repair.

| One-sided primary cause                          | Why diagnostic counts differ row                                   | Swagger / TypeSpec           | Meaning                                                                                                                                                                                                  |
| ------------------------------------------------ | ------------------------------------------------------------------ | ---------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Literal-name checks not independently enforced   | Functional issues                                                  | 9 / 0                        | The selected TypeSpec rule does not independently forbid the literal field name. A dictionary-value warning on that field is a separate predicate.                                                       |
| Unreferenced shared dependency definitions       | Swagger False positives                                            | 3 / -                        | The same dependency definition is unreferenced in three compiled projects. In One-sided cases its TypeSpec counterpart count is zero; in this linter-specific category the other column is inapplicable. |
| Reachable external pricing schema                | No confirmed functional subtotal; pending in One-sided cases/Notes | 1 policy-pending Swagger key | Whether the predefined-reference exception applies is not yet a confirmed implementation gap.                                                                                                            |
| Source union branches erased by Swagger emission | TypeSpec Improvements                                              | - / 9                        | These are confirmed source-only checks, not missing captured Swagger dictionary warnings.                                                                                                                |
| Captured keys outside selected comparison policy | Observed grouping/raw accounting, not automatic false positives    | 795 TypeSpec keys            | Comparison scope is separate from finding validity.                                                                                                                                                      |

[Machine-readable membership and counts](comparison-categories.json) reconstruct
all 13 Swagger-only and 804 TypeSpec-only keys without changing any edge, source
validity decision or raw observation. The report links its named one-sided causes
back to the exact comparison rows.

In the reader-facing One-sided cases table, those mechanisms are indented
children of aligned category parents. Unreferenced Compute definitions belong
under **Swagger False positives**. The missing name predicate belongs under
**Functional issues - TypeSpec**, even though its unmatched observations are
Swagger-only. A true Swagger behavior gap, if present, belongs under
**Functional issues - Swagger**. Pending ownership remains under **Needs
investigation**; exclusions remain under **Outside comparison scope**.
Bold parent totals alone are additive. Their child rows are breakdowns, not
extra cases. Zero parents apply only to this assessed unpaired-key population.

### Real example: two checks on one field

SecurityInsights `RecommendationProperties` has this retained field (other
members and descriptions omitted):

```json
{
  "properties": {
    "additionalProperties": {
      "type": "object",
      "x-nullable": true,
      "additionalProperties": { "type": "string" }
    }
  }
}
```

The field name triggers the Swagger check at
`definitions.RecommendationProperties.properties`
(`swagger-7b93b1c5d57ae48d0abb`). Its dictionary value triggers a separate check
at the child `...properties.additionalProperties`
(`swagger-b5a9ce3146ed7c606c16`).
The latter is paired to the captured suppressed TypeSpec value warning at
`models.tsp:7147:3` (`typespec-66f6bd3cfa33f1920041`), whose actual declaration is
`additionalProperties?: Record<string> | null`.
Thus the `0` name-check counterpart count does **not** claim that TypeSpec
reported nothing on these fields.

The selected Swagger document is
`SecurityInsights/preview/2025-10-01-preview/openapi.json`, SHA-256
`3ffcb1f1db991e68777b11450f0cde60bf7a69d0710f7d8763e9ef7a804d28b5`.
Its exact dataset-relative path and both case IDs remain in the full ledger.

## Method and cost

The pinned producer is compiler **1.18.0**, AutoRest/ARM **0.74.0**, and specs
`6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`. This is distinct from C2's
compiler 1.19.0/ARM 0.75.0. All **2,911 installed file members of 15 internal
packages** match their sealed producer tarballs. External dependencies belong
to the isolated trace installation; whole-closure equivalence is not assumed.
The full-document byte checks below are required before using its relationships.

The existing specs worktree had compiler 1.18.1, so it was not used as the
original 1.18.0 runtime. The isolated host redirects library resolution only,
rejects compiler/emitter writes, and normalizes config exactly for the selected
document layout. The TypeSpec source tree and baseline are not changed.

The public `getAllServicesAtAllVersions` supplies the actual projected service
context. A fresh document proxy wraps `writeDefinition(name, processed, schema)`.
It records the **actual semantic type, visibility, JSON name, sourceProperty,
sourceModel and sourceModels ancestry**, rather than guessing schema names.
The data-only `getOpenAPIForService` then runs in memory. `$onEmit` and the
filesystem-writing emission entrypoint are never called.

Every selected generated document in all **22 target projects** is byte-equal
to its retained Swagger. There are also four final projected-graph captures,
again with byte-equal documents. **341 distinct source bodies** represented in
the traces match the frozen source manifest or exact specs-commit blobs.
These checks do not recapture or relabel C2 linter diagnostics.

The cold Chaos pilot took 25.5 seconds. The bounded 22-project pass took
**182.2 seconds**, including reuse of that pilot. Four final graph probes took
26.2 seconds. Earlier four graph probes were superseded: following derived
models through an external ARM common-type base incorrectly brought unrelated
resources into the apparent closure. One failed API wiring probe is also not
counted as successful evidence. All successful final captures are retained;
these were not repeated full-corpus runs.

The [capture projection](captures.json.gz) includes helper hashes, package
verification, source hashes and document receipts. It summarizes unrelated
diagnostics and operation records; their local raw-capture hashes remain distinct.
The byte-exact executed capture helpers are
[006](capture-emitter-006.mjs) and [007](capture-selected-graph-007.mjs).

## Remaining-questions table, resolved

These are the original **26 raw scope-pending occurrences**, not 26 unknown
valid groups. The supplemental classification is **14 included / 12 excluded**.
The original ledger's `1113 / 825 / 26` remains immutable; the separate completed
scope is `1127 / 837 / 0`. Per-observation IDs and captured owners remain in
the [resolution ledger](resolved-scope-questions.json).

| Project / source                                                     | Occurrences | Resolution                                                                                                                                                                                                                                 |
| -------------------------------------------------------------------- | ----------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| ContainerApps: `Object`; `DaprSubscriptionProperties.metadata`       |           2 | Excluded from the selected API comparison. Both declarations exist, but neither is in the selected HTTP type closure or emitted typed definitions. `omit-unreachable-types` is true.                                                       |
| Bulkactions: both `baseProfile` / `resourceOverrides` owners         |           4 | Excluded. The payload declarations and copied fields exist at the selected version but have no selected HTTP exposure; both concrete owner identities are retained. Historical type changes alone did not establish exposure.              |
| AKS: copied `nodeLabels` owner                                       |           1 | Excluded SDK-only alternate owner. `BackCompatible.tsp` builds `AgentPoolCustomize` and substitutes it for Python. The ordinary `ManagedClusterAgentPoolProfileProperties.nodeLabels` key remains valid and paired.                        |
| DataFactory: generic `Dfe<T>` variant                                |           1 | Included source-only. Concrete `Dfe<Record<string>>` uses are emitted as untyped properties; the generic `T` source position is not a missing `Dfe` definition.                                                                            |
| Discovery: client `environmentVariables`; copied `definitionContent` |           2 | Both captured `ToolUpdateProperties` owners are JavaScript alternate SDK types, not OpenAPI payload owners. Their occurrences are excluded; the shared `definitionContent` key remains valid through `ToolProperties` and its Update view. |
| Edge/configurationmanager                                            |           7 | Included source-only. Actual selected `string \| Record<unknown>` values are erased by the unsupported-union emitter branch, including Read/Update views where present.                                                                    |
| Edge/configurations                                                  |           1 | Same union-erasure result for `DynamicConfigurationVersionProperties.values`.                                                                                                                                                              |
| EventHub: anonymous response `tags`                                  |           1 | Excluded by the immediate `tags` exception. The actual owner is emitted `EHNamespace`, not an unresolved anonymous schema.                                                                                                                 |
| HybridAks: `AgentPoolProfile.nodeLabels`                             |           1 | Included. Actual `sourceProperty` ancestry reaches `AgentPoolProperties.nodeLabels` and `NamedAgentPoolProfile.nodeLabels`.                                                                                                                |
| Waves: parent `MigrateProject` summary fields                        |           2 | Excluded. Parent-resource metadata does not make the parent's body a selected operation payload. The fields are absent from the qualified selected closure and emitted definitions.                                                        |
| ResourceConnector: list-keys fields                                  |           2 | Included and paired. The explicit unscoped client-name override makes the wire owner `applianceListKeysResults`.                                                                                                                           |
| DeploymentStacks: generic `before` / `after`                         |           2 | Included and paired under the inline `resourceConfigurationChanges` object, with concrete Record type arguments preserved.                                                                                                                 |

The selected-graph walk follows actual projected HTTP parameter/return roots.
It does not follow historical types or source-model graphs. Derived-model
expansion uses the emitter's `includeDerivedModel` condition and stops at
external/predefined references. An ordinary all-version graph or a path through
`Resource.base.derived` is not proof of selected payload exposure.

## Reusable cases

The owning skill now includes a
[reusable investigation catalog](https://github.com/Azure/typespec-azure/blob/f6cc3f718c92fd58128257728bffc5a600e5154a/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/diagnostic-gap-cases.md),
linked from both migration workflows. It turns these pinned cases into
conditional investigation steps, not reusable counts or automatic classifications.
Its guide/template/checks also require a common overlap unit, numeric comparison
cells and feedback-to-skill maintenance.

### Resource-template fields belong to the authored resource

Chaos `target.models.tsp:20` actually declares:

```typespec
model Target is Azure.ResourceManager.ProxyResource<Record<unknown>, false>;
```

The proxy receives the real `Target` model and serializes
`definitions.Target.properties.properties` as:

```json
{ "type": "object", "additionalProperties": {}, "x-ms-client-flatten": true }
```

The schema excerpt omits only its description. C2's resource-body fallback
reports the authored `Target` model because the `properties` field is library-owned.
This proves the formerly missing pair without treating a library field location
as project source or adding a second warning.

### Client names and visibility change wire owners

ResourceConnector's frozen `back-compatible.tsp:25` explicitly has:

```typespec
@@clientName(ApplianceListKeysResults, "applianceListKeysResults");
```

The actual processed source properties at `models.tsp:545,559` therefore map to
`definitions.applianceListKeysResults.properties.artifactProfiles` and `.sshKeys`.
Case-insensitive guessing is unnecessary and would be unsafe elsewhere.
DeviceRegistry's 31, HCP's four, and SecurityInsights' 33 dictionary keys likewise
bind through actual processed types and visibility variants; the two additional
SecurityInsights **literal-name** checks remain a different predicate.

### Inline generic fields retain concrete arguments and ancestry

DeploymentStacks `models-whatIf.tsp:182,189` declares `before?: T` and `after?: T`
on `DeploymentStacksChangeBase<T>`. For the actual
`DeploymentStacksChangeDelta<Record<unknown>>` instance, the emitter writes:

```json
{
  "resourceConfigurationChanges": {
    "type": "object",
    "properties": {
      "before": { "type": "object", "additionalProperties": {} },
      "after": { "type": "object", "additionalProperties": {} }
    }
  }
}
```

This structural excerpt omits descriptions and other sibling fields. Its exact
parent is `definitions.DeploymentStacksWhatIfResourceChange.properties`.
Both the concrete Delta owner and the Base sourceProperty are recorded.
Non-Record instantiations at the same source positions serialize differently;
they are not counted as additional dictionary diagnostics.

### An untyped wire value can still have a valid source warning

DataFactory's actual declaration is `union Dfe<T> { T, DataFactoryElement }`.
For example, the concrete `T = Record<string>` variant at `models.tsp:29`
feeds `ODataLinkedServiceTypeProperties.authHeaders`; its retained schema has
only a description. Other instantiations at the same declaration are not all
Record violations. Edge's eight actual scalar/Record unions have the same
information-loss outcome.

The pinned emitter's
[`getSchemaForUnion`](https://github.com/Azure/typespec-azure/blob/42a033215c7512522f4117a71b02dc60b8aff060/packages/typespec-autorest/src/openapi.ts#L1902-L1939)
returns `{}` after `union-unsupported` for a non-enum union with multiple
non-null branches. The final proxy traces show the actual union/source targets,
not a guessed absent canonical schema. These **nine retained source keys** are
genuine source-only enforcement, not nine extra Swagger findings or nine
newly executed linter diagnostics. [Complete views](source-only-unions.json).

### SDK alternate types do not change the OpenAPI payload

AKS uses
`@@alternateType(AgentPool, AgentPoolCustomize, "python")`.
Discovery uses
`@@alternateType(Microsoft.Discovery.Tools.update::parameters.properties, ToolUpdate, "javascript")`.
Both alternate owners contain copied dictionary fields, but the OpenAPI emitter
uses the original API owners. Source positions can therefore identify a valid
group while failing to establish that every copied semantic occurrence is an
API warning. The [captured source excerpts](captures.json.gz) preserve the exact
decorators and source hashes.

### Resolve fragments, not entire dependency files

Each Compute root references `../../common-types/v1/common.json#/definitions/CloudError`.
Recursive resolution of all references anywhere in the selected roots visits
938 / 190 / 283 targets, with **zero unresolved references**. None reaches that
file's `definitions.UserAssignedIdentities`. The three reported keys come from
an unreferenced shared dependency definition, not an API dictionary that needs
a made-up TypeSpec counterpart. They are exempt/dependency-only false positives
for this comparison, consistent with the original predefined-reference exception.
The original `input-fallback` diagnostic provenance is not rewritten.

### A nonempty external reference is not an authored dictionary

The frozen BatchPricings source actually says:

```typespec
@useRef("./pricings.json#/definitions/PricingProperties")
model PricingPropertiesReference {}
```

The earlier description of an **empty `@useRef` argument was incorrect**.
The model body is empty; the reference is not. The reachable dependency has
`PricingProperties.extensions.items -> Extension`, whose
`additionalExtensionProperties` is a dictionary. The 53-target reference
closure has zero unresolved references. Two raw observations occupy one key.

There is no authored TypeSpec Record on this opaque stub, so no selected-rule
counterpart is invented. The remaining question is **whether the predefined
reference exception admits this sibling pricing contract**. If allowed, exclude
the key. If not, the pricing API owner must remove/approve the dictionary.
The ARM guideline/API owners must decide; another compile cannot approve it.
This is the sole validity bound in the current report.

The selected project is
`specification/security/resource-manager/Microsoft.Security/Security/BatchPricingsAPI`
at API version `2026-07-01`. The exact chain is:

1. Authored `PricingBatchProperties.plansConfigurations` contains
   `PricingBatchPlanItem[]`.
2. `PricingBatchPlanItem.properties` has the opaque TypeSpec type
   `PricingPropertiesReference`.
3. In `batchPricings.json`,
   `definitions.PricingBatchPlanItem.properties.properties` is
   `{"$ref":"./pricings.json#/definitions/PricingProperties"}` (description omitted).
4. `pricings.json` defines `PricingProperties.extensions` as an array whose
   items reference `#/definitions/Extension`.
5. `Extension.additionalExtensionProperties` is exactly this dictionary
   (description omitted):

```json
{
  "type": "object",
  "additionalProperties": {}
}
```

The field name here is **additionalExtensionProperties**, not the literal
`additionalProperties` name from the separate nine-key gap. The inner JSON
Schema keyword permits arbitrary key/value pairs.

Both `batchPricings.json` and `pricings.json` were selected Swagger inputs.
Their SHA-256 values are respectively
`66be54b3ed05cafb33521fe9f7e66a0d83ead942f17a30b9b4c5e58f45e60dde`
and `148418b10edb6ad09bf0ac8cfdc481cdfe757f09acd324c924bc82874aaa9cbe`.
The original batch-input diagnostic has `input-fallback` provenance; the
pricing-input diagnostic directly reports `pricings.json`. Those observations
remain unchanged. Both have the same project/rule/JSON-path key, so they are
**two raw observations but one pending group**.

What is missing is an approved exception/applicability decision, not a reference,
schema, source owner or diagnostic count. If the referenced dictionary is
approved as exempt for the assessed comparison scope, exclude the key from valid
Swagger findings. If at least one captured occurrence is a nonexempt violation,
the key is valid and the confirmed Swagger total becomes 1,118 instead of 1,117.
An exception must address the dictionary and scope, not merely the existence of
a consumer `$ref`. A valid external-schema violation does not automatically
assign a production bug to `arm-no-record`: the reviewer must choose the owning
schema correction, native modeling or separate external-Swagger validation path.

## Replay and integrity

Run the stdlib-only accounting replay with Python 3.12+:

```powershell
python -B report-authoring\relationships-20261222\reconcile.py `
  --output "<new-directory>" --verify-published
```

The [reference-closure helper](capture-references.py) separately repeats the
four dependency traversals with `--dataset`, `--baseline`, and an unused
`--output` path. It checks every read document against the full sealed file
index, not only an enrichment subset.

The accounting replay verifies [input hashes](input-receipt.json), frozen prior ledgers, all document
identity assertions, exact source/kind matching, explicit decisions, nine
source-only union cases, all seven selected-graph exclusions, and arithmetic.
It also verifies the category membership against the actual comparison cells
and requires the two questioned causes to be named in their corresponding
Explanation cells. The earlier mixed Functional issues count of ten fails
this focused regression; the corrected count of nine passes.
One-sided parent totals are also recomputed from the exact mechanism membership;
an unbucketed table or a misplaced cause fails the same replay check.
Negative checks reject changed source coordinates, file identities and scalar
targets. Literal-name predicates never receive dictionary-predicate edges.
The final outputs are compared structurally with published JSON, not mistaken
for byte-equal pretty-printing.

To repeat a capture, use the matching preserved MJS helper with an input JSON
containing `runtime`, `specsRepo`, `dataset`, `project`, and `apiVersion`, then
an unused output filename. Helper 007 additionally takes the recorded `focus`
array from its selected-graph capture. Recover the exact sealed packages and
specs/baseline through the existing [pinned recovery descriptors](../assessment-20261222/README.md#offline-reproduction).
Do not install into the shared specs tree. For pnpm12, internal tarball
overrides belong in `pnpm-workspace.yaml`; `package.json`'s `pnpm.overrides`
field is ignored.

Frozen helper bytes are intentionally not reformatted. New prose/JSON are
formatted separately. [Publication receipt](published-receipt.json) binds the
published bytes. No production rule change, baseline replacement, full corpus
run, new issue, CI dispatch, suppression refresh, or acceptance decision is
part of this supplement.
