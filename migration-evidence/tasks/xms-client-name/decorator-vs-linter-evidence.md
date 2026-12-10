# Real-Spec Evidence: Why `no-unnecessary-client-name` Cannot Be a Simple Check in `$clientName`

This document provides concrete, verified examples from `Azure/azure-rest-api-specs` (pinned at commit [`6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`](https://github.com/Azure/azure-rest-api-specs/tree/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc), the same baseline used in [`migration.md`](./migration.md)) in response to PR review discussions on [Azure/typespec-azure#6261](https://github.com/Azure/typespec-azure/pull/6261#discussion_r4857768929):

- **Question 1:** Are there real examples in `Azure/azure-rest-api-specs` where a simple decorator check (`value === entity.name` inside `$clientName`) produces false positives?
- **Question 2:** How many existing same-name `@clientName` occurrences exist in `Azure/azure-rest-api-specs` if an always-on diagnostic were added to `@clientName`?

---

## Summary

| Category | Real-spec evidence in `Azure/azure-rest-api-specs@6eeeaa99` | Impact of naive `$clientName` check |
| --- | --- | --- |
| **1. `ModelProperty` false positives** — competing unscoped/negated renames restored per language | **28** verified properties/parameters across `Microsoft.Batch`, `Search`, `EventGridSystemEvents`, and `Batch` (data-plane) | **False positives**: removing `@clientName` breaks SDK property/parameter names for the target language. |
| **2. `ModelProperty` false positives** — ARM `@key` copied path parameters | `Microsoft.AzureStackHCI/StackHCI` (`UpdateRun.name` -> `"updateRunName"`) | **False positive**: `@typespec/rest`'s `cloneKeyProperties` calls `cloneType -> finishType`, re-executing `$clientName` on the cloned `updateRunName` path parameter. |
| **3. `exact()` same-name overrides** | **14** occurrences (e.g., `MongoCluster`, `Foundry`, `ApplicationInsights`, `SAPVirtualInstance`) | Must preserve `exact()` marker; normalizing `exact()` without guarding causes false positives. |
| **4. All-target false positives** (if `@clientName` validates all targets, not just `ModelProperty`) | **10** cross-namespace stripping entries (`Maps`, `DevCenter`), **4** JS reserved-word ops (`Foundry`), plus model/op scoped restores (`SecurityInsights`, `Kusto`, etc.) | **False positives**: removing `@clientName` breaks AutoRest schema names, JS reserved-word method names, or scoped SDK names. |
| **5. Total same-name occurrences across specs** | **298** total (`14` `exact()`, **284** non-`exact()` across **54** `.tsp` files) | Making this an always-on decorator diagnostic would emit widespread warnings/noise across existing ARM and data-plane specs without ruleset rollout control. |

---

## 1. Real-World False Positives Even for `ModelProperty`-Only Scope

Even if the check is limited to model properties and operation parameters (matching `XmsClientName`), a per-application check inside `$clientName` (`value === entity.name`) produces real false positives in `Azure/azure-rest-api-specs`.

### 1.1 Language-scoped restore over an unscoped rename

#### Example A — `Microsoft.Batch/Batch` (ARM)

- Property definition: [`models.tsp:2489`](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/batch/resource-manager/Microsoft.Batch/Batch/models.tsp#L2485-L2490)
  ```tsp
  model ContainerRegistry {
    username?: string;
  }
  ```
- Unscoped rename: [`back-compatible.tsp:16`](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/batch/resource-manager/Microsoft.Batch/Batch/back-compatible.tsp#L16)
  ```tsp
  @@clientName(ContainerRegistry.username, "userName");
  ```
- Java restore: [`client.tsp:44`](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/batch/resource-manager/Microsoft.Batch/Batch/client.tsp#L44)
  ```tsp
  @@clientName(Microsoft.Batch.ContainerRegistry.username, "username", "java");
  ```
- **Why naive `$clientName` fails:** `value === entity.name` (`"username" === "username"`), so `client.tsp:44` is falsely flagged. Removing it causes Java to inherit `"userName"` from `back-compatible.tsp:16`, breaking the Java SDK.

#### Example B — `Search` (data-plane, 7 path parameters)

- Unscoped renames in [`models-shared.tsp:139-193`](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/search/data-plane/Search/models-shared.tsp#L139-L193):
  ```tsp
  alias indexNamePath = {
    @clientName("name")
    @path
    indexName: string;
  };
  // Same pattern for indexerName, skillsetName, synonymMapName, aliasName, sourceName, knowledgeBaseName
  ```
- C# restores in [`client.tsp:920-931`](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/search/data-plane/Search/client.tsp#L920-L931):
  ```tsp
  @@clientName(indexNamePath.indexName, "indexName", "csharp");
  @@clientName(indexerNamePath.indexerName, "indexerName", "csharp");
  @@clientName(skillsetNamePath.skillsetName, "skillsetName", "csharp");
  @@clientName(synonymMapNamePath.synonymMapName, "synonymMapName", "csharp");
  @@clientName(aliasNamePath.aliasName, "aliasName", "csharp");
  @@clientName(sourceNamePath.sourceName, "sourceName", "csharp");
  @@clientName(knowledgeBaseNamePath.knowledgeBaseName, "knowledgeBaseName", "csharp");
  ```
- **Why naive `$clientName` fails:** All 7 C# overrides match the TypeSpec property name, yet removing any of them would rename the C# parameter to `"name"`.

#### Example C — `EventGridSystemEvents` (data-plane, 20 properties)

- Property definitions in [`Microsoft.KeyVault/KeyVault.tsp:79-85`](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/eventgrid/data-plane/EventGridSystemEvents/Microsoft.KeyVault/KeyVault.tsp#L76-L86) (`NBF`, `EXP`, spread across 10 `KeyVault*EventData` models).
- Unscoped renames in [`propertyNameOverride.tsp:128-147`](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/eventgrid/data-plane/EventGridSystemEvents/propertyNameOverride.tsp#L128-L147):
  ```tsp
  @@clientName(KeyVaultAccessPolicyChangedEventData.NBF, "Nbf");
  @@clientName(KeyVaultAccessPolicyChangedEventData.EXP, "Exp");
  // ...18 more across KeyVault*EventData models
  ```
- Go restores in [`propertyNameOverrideGo.tsp:519-538`](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/eventgrid/data-plane/EventGridSystemEvents/propertyNameOverrideGo.tsp#L519-L538):
  ```tsp
  @@clientName(KeyVaultAccessPolicyChangedEventData.NBF, "NBF", "go");
  @@clientName(KeyVaultAccessPolicyChangedEventData.EXP, "EXP", "go");
  // ...18 more across KeyVault*EventData models
  ```
- **Why naive `$clientName` fails:** All 20 Go overrides match `NBF`/`EXP`, yet removing them would switch Go from `NBF`/`EXP` to `Nbf`/`Exp`.

---

### 1.2 Language-scoped restore over a negated-scope rename

#### Example D — `Batch` (data-plane)

- Negated-scope rename in [`models.tsp:974-975`](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/batch/data-plane/Batch/models.tsp#L972-L976):
  ```tsp
  model BatchNodeCounts {
    @clientName("upgradingOs", "!go")
    upgradingOS: int32;
  }
  ```
- C# restore in [`client.tsp:268`](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/batch/data-plane/Batch/client.tsp#L268):
  ```tsp
  @@clientName(Azure.Batch.BatchNodeCounts.upgradingOS, "upgradingOS", "csharp");
  ```
- **Why naive `$clientName` fails:** Because `"!go"` applies to `"csharp"`, C# must explicitly restore `"upgradingOS"`. Checking this inside `$clientName` also depends on decorator execution order (when `@clientName("name", "csharp")` appears before `@clientName("other", "!go")`, the competing rename has not executed yet).

---

### 1.3 ARM `@key` copied path parameters (`cloneType` re-executes `$clientName`)

#### Example E — `Microsoft.AzureStackHCI/StackHCI` (ARM)

- Resource key definition in [`UpdateRun.tsp:18-24`](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/azurestackhci/resource-manager/Microsoft.AzureStackHCI/StackHCI/UpdateRun.tsp#L18-L24):
  ```tsp
  model UpdateRun is Azure.ResourceManager.ProxyResource<UpdateRunProperties> {
    ...ResourceNameParameter<
      Resource = UpdateRun,
      KeyName = "updateRunName",
      SegmentName = "updateRuns",
      NamePattern = ""
    >;
  }
  ```
- Real rename on the model property in [`client.tsp:690`](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/azurestackhci/resource-manager/Microsoft.AzureStackHCI/StackHCI/client.tsp#L689-L690):
  ```tsp
  // CS0108 fix: UpdateRun.name hides ResourceData.Name
  @@clientName(UpdateRun.name, "updateRunName", "csharp");
  ```
- **Why `$clientName` itself hits this false positive:**
  1. The user wrote a genuine rename (`UpdateRun.name` -> `"updateRunName"`).
  2. When ARM constructs operation path parameters for `ArmResourceRead<UpdateRun>`, `@typespec/rest`'s [`cloneKeyProperties`](https://github.com/microsoft/typespec/blob/1196d38ac7051b8956ba6338ebcf8f718c579d66/packages/rest/src/resource.ts#L155-L163) clones `UpdateRun.name` with `name: "updateRunName"` and copies its decorators onto `newProp`.
  3. `program.checker.cloneType` calls `finishType(clone, { skipDecorators: !type.isFinished })`, which **re-executes `$clientName`** on the cloned path parameter where `entity.name === "updateRunName"` and `value === "updateRunName"`.
  4. This false positive occurred in our 490-spec ARM corpus run (`run-04`) until we added the original-target name check (`65099d8856`).

---

### 1.4 `exact()` with an identical name

- `Azure/azure-rest-api-specs` contains **14** same-name `@@clientName(..., exact("..."))` calls used to suppress emitter casing transforms, including:
  - [`MongoCluster/client.tsp:162-171`](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/mongocluster/resource-manager/Microsoft.DocumentDB/MongoCluster/client.tsp#L162-L171) (`FirewallRuleProperties.startIpAddress` -> `exact("startIpAddress")`, `endIpAddress` -> `exact("endIpAddress")`)
  - [`Foundry/src/sdk-python-js-azure-ai-projects/client.tsp:381,383,738`](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/ai-foundry/data-plane/Foundry/src/sdk-python-js-azure-ai-projects/client.tsp#L381-L383) (`a2a`, `a2a_version`, `items`)
  - [`ApplicationInsights/client.tsp:113`](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/applicationinsights/resource-manager/Microsoft.Insights/ApplicationInsights/client.tsp#L113) (`list::parameters.type` -> `exact("type")`)
- *(Note: raw `value === entity.name` happens to skip `exact()` because `exact()` prepends `EXACT_NAME_PREFIX`, so any implementation that normalizes `exact()` must guard with `hasExactNameMarker`.)*

---

## 2. Additional False Positives If Built Into `@clientName` for All Targets

A built-in diagnostic on `@clientName` would naturally apply to all targets `@clientName` accepts (models, operations, enums, scalars, namespaces), not only `ModelProperty`. Across non-property targets, `Azure/azure-rest-api-specs` has additional legitimate same-name usages:

### 2.1 Stripping cross-namespace qualification for AutoRest (10 occurrences)

- [`Microsoft.Maps/Maps/back-compatible.tsp:6-24`](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/maps/resource-manager/Microsoft.Maps/Maps/back-compatible.tsp#L6-L24) (6 entries)
- [`Microsoft.DevCenter/DevCenter/back-compatible.tsp:7-23`](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/devcenter/resource-manager/Microsoft.DevCenter/DevCenter/back-compatible.tsp#L7-L23) (4 entries)
  ```tsp
  // Remove namespace qualification from CommonTypes encryption types for OpenAPI compatibility
  @@clientName(
    Azure.ResourceManager.CommonTypes.CustomerManagedKeyEncryption,
    "CustomerManagedKeyEncryption",
    "!csharp,!java,!go"
  );
  @@clientName(Azure.Core.uuid, "uuid", "!csharp,!java,!go");
  ```
- Removing these changes the emitted OpenAPI v2 schema names because AutoRest qualifies cross-namespace definitions unless `@clientName` is present.

### 2.2 Preserving JavaScript reserved-word operation names (4 occurrences)

- [`Foundry/src/sdk-python-js-azure-ai-projects/client.tsp:342-343`](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/ai-foundry/data-plane/Foundry/src/sdk-python-js-azure-ai-projects/client.tsp#L342-L343) (plus lines [`899`](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/ai-foundry/data-plane/Foundry/src/sdk-python-js-azure-ai-projects/client.tsp#L899), [`906`](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/ai-foundry/data-plane/Foundry/src/sdk-python-js-azure-ai-projects/client.tsp#L906), [`945`](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/ai-foundry/data-plane/Foundry/src/sdk-python-js-azure-ai-projects/client.tsp#L945)):
  ```tsp
  // Preserve the existing JavaScript operation name.
  @@clientName(EvaluationRules.delete, "delete", "javascript");
  ```
- Removing this causes JavaScript reserved-word disambiguation to rename `delete`.

### 2.3 Scoped restores on models and operations

- **`Microsoft.SecurityInsights/SecurityInsights`**: [`back-compatible.tsp:760-763`](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/securityinsights/resource-manager/Microsoft.SecurityInsights/SecurityInsights/back-compatible.tsp#L760-L763) renames `AatpCheckRequirementsProperties` -> `"AATPCheckRequirementsProperties"` unscoped, and [`client.tsp:118-122`](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/securityinsights/resource-manager/Microsoft.SecurityInsights/SecurityInsights/client.tsp#L118-L122) restores `"AatpCheckRequirementsProperties"` for `"csharp"`.
- **`Microsoft.Kusto/Kusto`**: [`back-compatible.tsp:153`](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/azure-kusto/resource-manager/Microsoft.Kusto/Kusto/back-compatible.tsp#L153) vs [`client.tsp:725-729`](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/azure-kusto/resource-manager/Microsoft.Kusto/Kusto/client.tsp#L725-L729) (`Databases.dataConnectionValidation`).

---

## 3. Existing Same-Name Occurrences Already in `Azure/azure-rest-api-specs`

Scanning all 744 `.tsp` files containing `clientName` in `Azure/azure-rest-api-specs@6eeeaa99` finds **298** same-name occurrences (**14** using `exact()`, **284** non-`exact()` across **54** files).

Beyond the false positives in Sections 1 and 2, existing specs contain numerous same-name `@@clientName` decorators—mostly on operations and models in brownfield `back-compatible.tsp` and data-plane `client.tsp` files—that would immediately emit warnings if enabled unconditionally inside `@clientName`:

| Spec file | Non-`exact()` same-name count | Example(s) |
| --- | ---: | --- |
| [`search/data-plane/Search/client.tsp`](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/search/data-plane/Search/client.tsp#L4323) | 55 | 7 C# path param restores (Section 1.1) + 48 op/model entries such as `SearchIndexClient.listIndexes` -> `"listIndexes"`, `IndexBatch` -> `"IndexBatch"` |
| [`paloaltonetworks/.../Cloudngfw/back-compatible.tsp`](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/paloaltonetworks/resource-manager/PaloAltoNetworks.Cloudngfw/Cloudngfw/back-compatible.tsp#L13-L15) | 36 | `GlobalRulestackResources.commit` -> `"commit"`, `getChangeLog` -> `"getChangeLog"` |
| [`eventgrid/data-plane/EventGridSystemEvents/propertyNameOverrideGo.tsp`](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/eventgrid/data-plane/EventGridSystemEvents/propertyNameOverrideGo.tsp#L519-L538) | 20 | 20 Go `NBF`/`EXP` property restores (Section 1.1) |
| [`orbital/Microsoft.PlanetaryComputer/client.tsp`](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/orbital/Microsoft.PlanetaryComputer/client.tsp#L276-L281) | 14 | `Data.getTileNoTms` -> `"getTileNoTms"` (`"java"`) |
| [`azurearcdata/.../AzureArcData/back-compatible.tsp`](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/azurearcdata/resource-manager/Microsoft.AzureArcData/AzureArcData/back-compatible.tsp#L26-L34) | 13 | `SqlServerInstances.getTelemetry` -> `"getTelemetry"` |
| [`datamigration/.../DataMigration/back-compatible.tsp`](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/datamigration/resource-manager/Microsoft.DataMigration/DataMigration/back-compatible.tsp#L44-L47) | 12 | `DatabaseMigrationSqlDbs.cancel` -> `"cancel"`, `retry` -> `"retry"` |
| [`ai-foundry/.../sdk-python-azure-ai-finetuningsessions/client.tsp`](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/ai-foundry/data-plane/Foundry/src/sdk-python-azure-ai-finetuningsessions/client.tsp#L175-L176) | 12 | `Loom.CheckpointType` -> `"CheckpointType"` (`"python"`) |
| [`managednetworkfabric/.../back-compatible.tsp`](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/managednetworkfabric/resource-manager/Microsoft.ManagedNetworkFabric/ManagedNetworkFabric/back-compatible.tsp#L102-L111) | 10 | `L2IsolationDomains.updateAdministrativeState` -> `"updateAdministrativeState"` |
| [`securityinsights/.../SecurityInsights/client.tsp`](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/securityinsights/resource-manager/Microsoft.SecurityInsights/SecurityInsights/client.tsp#L118-L122) | 10 | `AatpCheckRequirementsProperties` -> `"AatpCheckRequirementsProperties"` (Section 2.3) |
| [`dns/.../Microsoft.Network/Dns/back-compatible.tsp`](https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/dns/resource-manager/Microsoft.Network/Dns/back-compatible.tsp#L6) | 1 | `RecordSetProperties.ARecords` -> `"ARecords"` (the 1 genuine ARM `ModelProperty` finding from the 490-spec run) |

---

## Takeaway

1. **Inside `$clientName` directly:** A simple `value === entity.name` check produces **real false positives** in `Azure/azure-rest-api-specs` even when restricted to `ModelProperty` (`Microsoft.Batch`, `Search`, `EventGridSystemEvents`, `Batch` data-plane, and `StackHCI` via ARM `@key` `cloneType`), because `$clientName` runs per decorator application without seeing later competing scopes or distinguishing cloned key parameters.
2. **In `$onValidate` vs. linter rule:** Moving the check post-decoration still requires the same false-positive guards already implemented in `no-unnecessary-client-name.ts` (and much more if expanded beyond `ModelProperty` to handle AutoRest cross-namespace stripping and JS reserved words). Keeping it as a configurable linter rule (consistent with [`#6207`](https://github.com/Azure/typespec-azure/issues/6207) and [`#5997`](https://github.com/Azure/typespec-azure/pull/5997)) avoids immediately breaking or noisily warning across **54 existing spec files** while allowing safe opt-in or staged enablement in `client-sdk`.
