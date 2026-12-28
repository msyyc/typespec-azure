# Evidence Details: `scope-path-segment-casing`

The table below preserves the historical observed population. The fresh
PR6487 candidate `79f0139ffafa5d11fc05bccc72fb114acd914b5f` / core
`b2a2faf41ffed43c2cb790c14691709c2b090c2a` now has independent actual
operation/path/check/version evidence at the same frozen specs SHA.
[Current relation ledger](runs/refresh-20261228-pr6487/comparison.json) proves
34 valid Swagger path/check groups, 49 valid TypeSpec operation/check groups,
34 common relations and no unmatched checks. Equal old/new raw totals do not
prove source equivalence or control redundancy.

## 1. Per-path vs. per-operation multiplicity

Swagger evaluates `SubscriptionsAndResourceGroupCasing` on `$.paths` keys.
In this corpus each path has one wrong checked segment, so there are 34
path/check warnings. TypeSpec checks each actual operation and each mismatch;
the corpus contains one mismatch per operation and 49 distinct source keys.
Seven affected projects overlap, but the equivalently covered count is proved
from exact path/check relations, not project intersection.

Resources.moveResources and validateMoveResources explicitly rename
resourceGroupName to sourceResourceGroupName. The fresh captured source
annotations, selected-version runtime identity and actual Swagger path/verb
explain exactly those two bridges; no generic parameter-name normalization
is allowed. The [current main report](migration.md) retains all 49 endpoints,
the common display count 34, actual compiler-input union 4,342, fourteen
owning tests and six canonical/instrumented control compilations. Public
download replay, defaults, green CI and migration acceptance remain separate.

## 2. Full per-project comparison

| Project                                                                                                   | Swagger raw | Swagger file-indep | TypeSpec raw | Diff (S - N) |
| --------------------------------------------------------------------------------------------------------- | ----------: | -----------------: | -----------: | -----------: |
| `specification/resources/resource-manager/Microsoft.Resources/resources`                                  |           7 |                  7 |           15 |           -8 |
| `specification/resources/resource-manager/Microsoft.Resources/deploymentScripts`                          |           4 |                  4 |            7 |           -3 |
| `specification/resources/resource-manager/Microsoft.Resources/deployments`                                |           8 |                  8 |           11 |           -3 |
| `specification/serialconsole/resource-manager/Microsoft.SerialConsole/SerialConsole`                      |           3 |                  3 |            4 |           -1 |
| `specification/maintenance/resource-manager/Microsoft.Maintenance/Maintenance`                            |           7 |                  7 |            7 |           +0 |
| `specification/monitor/resource-manager/Microsoft.Insights/Insights/AlertRulesIncidentsApi`               |           2 |                  2 |            2 |           +0 |
| `specification/policyinsights/resource-manager/Microsoft.PolicyInsights/PolicyInsights/PolicyInsightsApi` |           3 |                  3 |            3 |           +0 |
