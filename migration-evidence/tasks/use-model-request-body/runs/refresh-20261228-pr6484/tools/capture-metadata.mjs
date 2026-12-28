import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { createRequire } from "node:module";
import path from "node:path";
import { pathToFileURL } from "node:url";

export async function capture({
  program,
  compiler,
  load,
  project,
  projectDir,
  specsRepo,
  targetRules,
  targetOptions,
  rawDiagnostics,
  suppressedDiagnostics,
  location,
}) {
  const http = await load("@typespec/http");
  const versioning = await load("@typespec/versioning");
  const openapi = await load("@typespec/openapi");
  const experimental = await import(
    pathToFileURL(
      createRequire(path.join(projectDir, "main.tsp")).resolve("@typespec/compiler/experimental"),
    ).href
  );
  const operations = new Map();
  const records = new Map();
  const nodes = new WeakMap();
  const events = [];
  const metadataErrors = [];
  let nextNode = 0;
  const nodeId = (node) => {
    if (!node) return null;
    if (!nodes.has(node)) nodes.set(node, nextNode++);
    return nodes.get(node);
  };
  const typeName = (type) => (type?.kind ? compiler.getTypeName(type) : null);
  const targetData = (target) => ({
    kind: target?.kind ?? null,
    name: typeof target?.name === "string" ? target.name : null,
    ...location(target),
  });
  const responses = (operation) =>
    operation.responses.map((response) => ({
      statusCodes: response.statusCodes,
      variants: response.responses.map((variant) => ({
        hasBody: variant.body !== undefined,
        bodyKind: variant.body?.bodyKind ?? null,
        bodyTypeKind: variant.body?.type.kind ?? null,
        bodyType: typeName(variant.body?.type),
        headers: Object.keys(variant.headers ?? {}),
      })),
    }));
  const parameters = (operation) =>
    operation.parameters.parameters.map((parameter) => ({
      kind: parameter.type,
      name: parameter.name,
      property: targetData(parameter.param),
      propertyType: typeName(parameter.param?.type),
      sourceProperty: parameter.param?.sourceProperty
        ? targetData(parameter.param.sourceProperty)
        : null,
    }));
  const httpData = (operation) => ({
    verb: operation.verb,
    path: operation.path,
    parameters: parameters(operation),
    body: operation.parameters.body
      ? {
          kind: operation.parameters.body.bodyKind,
          type: typeName(operation.parameters.body.type),
          typeKind: operation.parameters.body.type.kind,
          hasIndexer: Boolean(operation.parameters.body.type.indexer),
          property: operation.parameters.body.property
            ? targetData(operation.parameters.body.property)
            : null,
        }
      : null,
    responses: responses(operation),
  });
  function record(operation) {
    if (operations.has(operation)) return records.get(operations.get(operation));
    const id = operations.size;
    operations.set(operation, id);
    const [resolved, diagnostics] = http.getHttpOperation(program, operation);
    const context = compiler.getLocationContext(program, operation).type;
    const source = compiler.getSourceLocation(operation);
    const row = {
      id,
      name: typeName(operation),
      ...location(operation),
      node: nodeId(operation.node),
      interfaceNode: nodeId(operation.interface?.node),
      namespace: operation.namespace ? compiler.getNamespaceFullName(operation.namespace) : null,
      locationContext: context,
      isTemplateInstance: compiler.isTemplateInstance(operation),
      isTemplateDeclarationOrInstance: compiler.isTemplateDeclarationOrInstance(operation),
      explicitOperationId: openapi.getOperationId(program, operation) ?? null,
      sourceOperation: operation.sourceOperation ? targetData(operation.sourceOperation) : null,
      ...httpData(resolved),
      selectedMatches: [],
      httpDiagnostics: diagnostics.map((diagnostic) => ({
        code: diagnostic.code,
        severity: diagnostic.severity,
        message: diagnostic.message,
      })),
    };
    if (context === "project" && source && !source.isSynthetic) {
      row.sourceRange = {
        pos: source.pos,
        end: source.end,
        textSha256: createHash("sha256").update(source.file.text).digest("hex"),
        excerpt: source.file.text.slice(source.pos, Math.min(source.end, source.pos + 4000)),
        excerptComplete: source.end - source.pos <= 4000,
      };
    }
    records.set(id, row);
    return row;
  }
  for (const fullName of targetRules) {
    const separator = fullName.lastIndexOf("/");
    const packageName = fullName.slice(0, separator);
    const shortName = fullName.slice(separator + 1);
    const library = await load(packageName);
    const rule = library.$linter.rules.find((definition) => definition.name === shortName);
    assert.ok(rule, `Missing actual rule ${fullName}`);
    let activeOperation;
    const listener = rule.create({
      program,
      options: targetOptions[fullName] === true ? {} : (targetOptions[fullName] ?? {}),
      reportDiagnostic(args) {
        const message = rule.messages[args.messageId ?? "default"];
        assert.ok(message, `Missing actual message for ${fullName}`);
        const context = compiler.getLocationContext(program, args.target).type;
        events.push({
          rule: fullName,
          messageId: args.messageId ?? "default",
          format: args.format ?? null,
          operation: activeOperation ? record(activeOperation).id : null,
          target: targetData(args.target),
          targetContext: context,
          diagnostic: {
            rule: fullName,
            message: typeof message === "string" ? message : message(args.format),
            ...location(args.target),
          },
        });
      },
    });
    const wrapped = {};
    for (const [name, callback] of Object.entries(listener)) {
      wrapped[name] = (target) => {
        const previous = activeOperation;
        if (name === "operation") activeOperation = target;
        try {
          return callback(target);
        } finally {
          activeOperation = previous;
        }
      };
    }
    compiler.navigateProgram(program, wrapped);
  }
  function multiset(rows) {
    const counts = new Map();
    for (const diagnostic of rows) {
      const key = JSON.stringify([
        diagnostic.rule,
        diagnostic.message,
        diagnostic.sourceFile ?? null,
        diagnostic.line ?? null,
        diagnostic.column ?? null,
      ]);
      counts.set(key, (counts.get(key) ?? 0) + 1);
    }
    return [...counts].sort(([left], [right]) => left.localeCompare(right));
  }
  const retainedEvents = events.filter((event) => event.targetContext === "project");
  assert.deepEqual(
    multiset(retainedEvents.map((event) => event.diagnostic)),
    multiset([...rawDiagnostics, ...suppressedDiagnostics]),
    "Actual-rule project events differ from the original configured/suppressed capture.",
  );
  const [services, serviceDiagnostics] = http.getAllHttpServices(program);
  for (const service of services) {
    for (const operation of service.operations) {
      if (compiler.getLocationContext(program, operation.operation).type === "project") {
        record(operation.operation);
      }
    }
  }
  const originals = [...operations.keys()].map((operation) => ({
    operation,
    namespace: operation.namespace,
    interface: operation.interface,
    name: operation.name,
    http: JSON.stringify(httpData(http.getHttpOperation(program, operation)[0])),
  }));
  const sourceNodes = new Map();
  for (const row of records.values()) {
    const key = JSON.stringify([row.node, row.interfaceNode]);
    if (!sourceNodes.has(key)) sourceNodes.set(key, []);
    sourceNodes.get(key).push(row);
  }
  const selected = [];
  const selectedServices = [];
  for (const service of compiler.listServices(program)) {
    try {
      const mutators = versioning.getVersioningMutators(program, service.type);
      let namespace = service.type;
      let projection = "unversioned";
      if (mutators?.kind === "versioned") {
        const snapshot = mutators.snapshots.find(
          (item) => item.version.value === project.apiVersion,
        );
        if (!snapshot) {
          selectedServices.push({
            namespace: compiler.getNamespaceFullName(namespace),
            status: "no-selected-version",
          });
          continue;
        }
        namespace = experimental.unsafe_mutateSubgraphWithNamespace(
          program,
          [snapshot.mutator],
          namespace,
        ).type;
        projection = "selected-version-clone";
      } else if (mutators?.kind === "transient") {
        namespace = experimental.unsafe_mutateSubgraphWithNamespace(
          program,
          [mutators.mutator],
          namespace,
        ).type;
        projection = "transient-dependency-clone";
      }
      const [serviceHttp, diagnostics] = http.getHttpService(program, namespace);
      selectedServices.push({
        namespace: compiler.getNamespaceFullName(namespace),
        projection,
        diagnostics: diagnostics.map((diagnostic) => ({
          code: diagnostic.code,
          severity: diagnostic.severity,
          message: diagnostic.message,
        })),
      });
      for (const operation of serviceHttp.operations) {
        const row = {
          id: selected.length,
          name: typeName(operation.operation),
          ...location(operation.operation),
          ...httpData(operation),
          sourceOperations: [],
        };
        for (const source of sourceNodes.get(
          JSON.stringify([
            nodeId(operation.operation.node),
            nodeId(operation.operation.interface?.node),
          ]),
        ) ?? []) {
          row.sourceOperations.push(source.id);
          source.selectedMatches.push(row.id);
        }
        selected.push(row);
      }
    } catch (error) {
      metadataErrors.push({
        namespace: compiler.getNamespaceFullName(service.type),
        error: String(error),
      });
    }
  }
  for (const original of originals) {
    assert.equal(original.operation.namespace, original.namespace);
    assert.equal(original.operation.interface, original.interface);
    assert.equal(original.operation.name, original.name);
    assert.equal(
      JSON.stringify(httpData(http.getHttpOperation(program, original.operation)[0])),
      original.http,
      "Selected-version metadata changed the original source HTTP graph.",
    );
  }
  const inputFiles = [];
  for (const [key, file] of program.sourceFiles ?? []) {
    const source = file.path ?? key;
    if (typeof source !== "string" || !source.endsWith(".tsp")) continue;
    const relative = path.relative(specsRepo, source).replaceAll("\\", "/");
    if (relative.startsWith("../") || relative.split("/").includes("node_modules")) continue;
    inputFiles.push(relative);
  }
  return {
    project: project.sourcePath,
    apiVersion: project.apiVersion,
    status: metadataErrors.length === 0 ? "success" : "partial-selected-metadata",
    method:
      "Post-diagnostic actual-rule provenance replay; exact project-event multiset; source/selected HTTP identity and original graph invariants. Not a second compilation.",
    reconciliation: {
      configured: rawDiagnostics.length,
      suppressed: suppressedDiagnostics.length,
      projectEvents: retainedEvents.length,
      exactMultiset: true,
    },
    events,
    operations: [...records.values()],
    selected,
    selectedServices,
    metadataErrors,
    sourceServiceDiagnostics: serviceDiagnostics.map((diagnostic) => ({
      code: diagnostic.code,
      severity: diagnostic.severity,
      message: diagnostic.message,
    })),
    inputFiles: [...new Set(inputFiles)].sort(),
    inputFileBasis:
      "Actual spec-owned .tsp compiler inputs; node_modules and escaping files excluded.",
    originalSourceAndHttpMetadataUnchanged: true,
  };
}
