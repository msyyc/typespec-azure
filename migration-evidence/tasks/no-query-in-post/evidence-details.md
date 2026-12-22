# Supporting evidence: POST query repair

## Member contract and source

One existing TypeSpec policy is repaired; no public lint ID, audience or enablement is added. [Original function](https://github.com/Azure/azure-openapi-validator/blob/55717c46eebaa1e25b403510c9f131f3aaa395e9/packages/rulesets/src/spectral/functions/parameters-in-post.ts), [registration](https://github.com/Azure/azure-openapi-validator/blob/55717c46eebaa1e25b403510c9f131f3aaa395e9/packages/rulesets/src/spectral/az-arm.ts), and [documentation](https://github.com/Azure/azure-openapi-validator/blob/55717c46eebaa1e25b403510c9f131f3aaa395e9/docs/parameters-in-post.md) were inspected before edits. Registration is ARM OpenAPI2, resolved POST parameter arrays under `paths` and `x-ms-paths`, error severity, RPC-POST-V1-05. The function reports each query parameter whose name is not exactly `api-version`; null/non-array/empty parameter lists produce none. TypeSpec supplies typed HTTP parameter lists rather than parsing emitted JSON.

The TypeSpec check remains a warning per invalid query parameter per eligible concrete ARM POST operation, on its authored property. Its existing provider-namespace predicate and exact serialized-name exemption remain unchanged. Production code uses only compiler/HTTP and owning-package helpers.

## Operation and query correspondence

Both executions assessed490 projects without failures. The same installed-rule listener was then evaluated over each complete34-project diagnosed population, with exact configured/pre-suppression warning multisets reconciled before recording operation, HTTP route, serialized query name, target, template predicates and source chain ([before](analysis/before-operation-correspondence/summary.json), [fixed](analysis/fixed-operation-correspondence/summary.json)).

The strict URI join exposed two opposing AppService label pairs despite equal counts. Frozen `AppServiceEnvironmentResource.tsp` explicitly applies `Legacy.renamePathParameter("name", "hostingEnvironmentName")` to the disable/reset POSTs. Actual HTTP metadata retains path label `name` while the semantic path property and saved Swagger use `hostingEnvironmentName`. The legacy implementation checks that the parameter is a path parameter and changes its property name only. The two exact source-target-bound mappings preserve every literal segment/case, POST, query name and raw finding ([proof](analysis/path-identifier-alignment.json), [read evidence](analysis/path-identifier-investigation.json)).

All474 resulting contexts contain a saved Swagger observation and exactly one actual fixed TypeSpec finding. The two mappings are comparison identities, not rule exemptions or count reductions. The full accounting retains all490 per-project signed/absolute/relative gaps, both excess directions, all original warning multiplicity and every removed/retained source pairing. Source diagnostics are unprojected; saved Swagger selects the latest emitted version.

## Network repeated validation observations

All726 original observations were checked against actual same-project/evaluated-version documents and resolved query declarations. All have unique document bindings;252 input-fallback observations require recovery from retained project/version/URI/POST/query evidence rather than treating the invoked input as the diagnosed document ([proof](analysis/swagger-declaration-proof.json)).

Network contributes286 observations for34 exact declaration contexts, an excess of252. All other33 affected projects contribute440 findings on both sides;456 projects have neither. SQL contributes3 observations for3 declaration contexts and is not a duplication category. Grouping preserves actual document and parameter indexes/origins, not merely JSON paths or property names ([origin grouping](analysis/swagger-origin-grouping.json)).

## Template-source repair

BEFORE reported476 findings; FIXED reports474. Exactly two removed occurrences belong to the unexposed project-defined `Microsoft.HybridConnectivity.ArmResourceActionSync` source, on `expiresin` at `EndpointResource.tsp:138` and `:167`. Its metadata path is the parent endpoint path rather than either exposed action. Every removal is linked to a retained concrete alias through the actual operation source chain. No eligible endpoint is removed or added.

```json
[
  {
    "operation": "Microsoft.HybridConnectivity.ArmResourceActionSync",
    "queryName": "expiresin",
    "sourceFile": "EndpointResource.tsp",
    "line": 138,
    "retainedConcreteAliases": [
      {
        "operation": "Microsoft.HybridConnectivity.EndpointResources.listCredentials",
        "httpPath": "/{resourceUri}/providers/Microsoft.HybridConnectivity/endpoints/{endpointName}/listCredentials",
        "source": {
          "sourceFile": "EndpointResource.tsp",
          "line": 125,
          "column": 3
        }
      }
    ]
  },
  {
    "operation": "Microsoft.HybridConnectivity.ArmResourceActionSync",
    "queryName": "expiresin",
    "sourceFile": "EndpointResource.tsp",
    "line": 167,
    "retainedConcreteAliases": [
      {
        "operation": "Microsoft.HybridConnectivity.EndpointResources.listIngressGatewayCredentials",
        "httpPath": "/{resourceUri}/providers/Microsoft.HybridConnectivity/endpoints/{endpointName}/listIngressGatewayCredentials",
        "source": {
          "sourceFile": "EndpointResource.tsp",
          "line": 154,
          "column": 3
        }
      }
    ]
  }
]
```

The production guard reuses `isTemplateDeclarationOrInstance(operation)` and `isTemplatedInterfaceOperation(operation)`. Blanket template-instance exclusion would lose valid inherited endpoints; source-location deduplication would merge independent endpoints sharing a parameter. The canonical and actual injected controls discriminate both mistakes.

## Validation and test claims

All original five canonical tests remain unchanged. Six additions prove one local alias warning, two invalid-parameter warnings rather than four, retained inherited generic-interface POST warning, two direct shared-property endpoints, two aliases sharing an instantiation, and compliant exact `api-version`. Authored targets/messages/severity are asserted. The existing mixed-case `API-Version` case continues to warn.

Focused11 and complete owning-package1479 tests in107 files pass at ordinary10000ms test/hook limits and maxWorkers1, with no skips or timeout exceptions. Rulesets34 tests, owning build/lint, generated documentation, exact actual incorrect/correct standard ARM snippets1/0, explicit formatting, Chronus and diff checks pass. Both actual injected-package control sets pass19 cases. Every one of817 published JS/TSP payloads in the tested native checkout equals the clean fixed artifact closure ([binding](receipts/functional-artifact-binding.json)).

The only changed runtime JS payload is `dist/src/rules/no-query-in-post.js`; the new ARM archive is built/packed from clean snapshot509584. Fourteen unchanged archives retain their originalB226 provenance, extended by current source/manifests/fresh compiled-payload identity proof. No dirty mutable source is called HEAD.

Original red counts and understood local failures are retained, including the marker-position correction, missing integration dependency-closure selector and read-only relative-path reader correction. These did not change production policy, test population or timeouts. Current counters are in [task metadata](task.json); earlier validation receipts retain their historical checkpoint counters.

## Provenance and recovery

Shared baseline `swagger-arm-20261117-6eeeaa99` is pinned by its published descriptor, source preservation ref and immutable archive identity ([reference](analysis/baseline-reference.json)). No Swagger was regenerated. Its old producer compiler/emitter context remains distinct from the current compiler1.19.0/core0c32 closure.

Exact before/fixed15-package archives and complete member payload hashes are retained under [assets](assets/fixed/artifacts.json). Combined fixed archives total2,090,883 bytes, suitable for Git rather than a new large asset. The full53,558,923-byte Swagger archive remains the existing shared release asset and is not duplicated here.

Portable saved-observation reanalysis uses [the dependency-free accounting tool](tools/analyze-saved-observations.py), before/fixed compact observations, operation details, actual-declaration proof and the explicit two-pair alignment proof. These inputs retain raw target findings and runtime identities; unrelated ambient diagnostics are represented by counts with original raw receipt hashes. Original raw receipts remain preserved locally.

Source regeneration requires the exact canonical source commit/tree, core0c32, toolingf3c2, frozen specs6eee, recorded package closure and lock/runtime receipts. Reinject the archived compatible packages with the inspected integration patch/install stages, rerun semantic controls, then the official full490 configured/source/frozen-reference/capture-suppressed coverage command in the recorded command receipts. Keep new output directories and investigate gaps before writing a new assessment. Version strings and package hashes do not claim complete transitive dependency locking or guaranteed future identical counts/prose.

The retained independent local development review accepted source/artifact/corpus/evidence, and the first canonical local source commit exactly matches the tested tree ([acceptance](receipts/final-local-development-review.json), [binding](receipts/native-source-commit.json)). Fresh-checkout recovery, publication, both separate GitHub review checkpoints and current CI/consumer assessment remain pending. No completed publication, green current-head CI or full regeneration rerun is claimed.
