# Verified response-applicability evidence

**Current assessment:**[403/417 = 96.64% exact original recall](numeric-coverage.md). Original attribution and validity are complete;14 required original gaps remain. The original raw/suppression tables below keep their own channel/input scopes, not the current scoped source denominator. [Current source/schema examples](current-recovery-examples.md) and [current signed causes](signed-cause-ledger.md) supersede earlier unresolved-attribution conclusions.

## Non-Read secret annotation policy

**Project/event:** `specification/sql/resource-manager/Microsoft.Sql/SQL` / `@azure-tools/typespec-azure-resource-manager/secret-prop:1`. Nine SQL and five SqlVirtualMachine targets comprise all14 known non-Read properties.

**Pinned source:** https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/sql/resource-manager/Microsoft.Sql/SQL/models.tsp#L7295.

```typespec
  @visibility(Lifecycle.Create, Lifecycle.Update)
  storageContainerSasKey?: string
```

**Saved semantic metadata**

```json
{
  "targetTypeId": 3255,
  "lifecycle": ["Create", "Update"],
  "sourceModelUsage": {
    "input": true,
    "output": true,
    "basis": "exact compiler source UsageFlags; its helper follows derivedModels, so this is not actual selected HTTP/property reachability"
  },
  "actualSourceReadResponseRoots": [],
  "propertySecret": false
}
```

**Independently verified retained Swagger property**

```json
{
  "type": "string",
  "description": "A shared access signature (SAS Key) that has write access to the blob container specified in 'storageContainerPath' parameter. If 'storageAccountAccessKey' isn't specified, StorageContainerSasKey is required. Applies only if the storage account is not behind a Vnet or a firewall",
  "x-ms-mutability": ["update", "create"]
}
```

Original document: `dataset/projects/specification/sql/resource-manager/Microsoft.Sql/SQL/swagger/preview/2026-08-01-preview/common.json`; SHA256 `bf705a2257f85350cf8d9138ac6f6e9830e4976da47265938657f60d07d8ec29`. This retained schema example has create/update mutability; it does not itself establish an exact source-Type3255/emitted-instance pair.

**Explanation and decision:** all14 actual properties exclude Read and have no source Read-response root witness. The implementation's model-level Output gate nevertheless diagnoses their sensitive unannotated builtin-string names. These are known outside-original-response applicability targets, counted once under Outside comparison scope. Broader annotation-policy validity/approval remains pending, not a confirmed false-positive or approved retirement. Keep the431 confirmed source Read groups and431–445 policy bound separate.

**Signed SQL example:**800 Swagger raw/15 TypeSpec raw gives+785. There are30 retained member/path/message signatures,22 independently confirmed Swagger false positives and9 non-Read source policy targets. The decomposition is `(800−30)+22−9+(8−6)=770+22−9+2=785`; neither the residual2 nor signature equality proves individual matches.

[Exact metadata and retained schema proof](review-examples.json). [Every signed project cause](signed-cause-ledger.md).
