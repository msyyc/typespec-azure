import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { execFileSync } from "node:child_process";
import * as fs from "node:fs";
import * as path from "node:path";
import { createRequire } from "node:module";
import { pathToFileURL } from "node:url";

const [inputFile, outputFile] = process.argv.slice(2);
assert.ok(inputFile && outputFile && !fs.existsSync(outputFile));
const input = JSON.parse(fs.readFileSync(inputFile, "utf8"));
const startedAt = new Date().toISOString();
const started = performance.now();
const hash = (value) => createHash("sha256").update(value).digest("hex");
const normalize = (value) => path.resolve(value).replaceAll("\\", "/");
const requireRuntime = createRequire(path.join(input.runtime, "package.json"));
const load = async (name) => import(pathToFileURL(requireRuntime.resolve(name)).href);
const compiler = await load("@typespec/compiler");
const http = await load("@typespec/http");
const autorest = await load("@azure-tools/typespec-autorest");
const arm = await load("@azure-tools/typespec-azure-resource-manager");
const openapiEntry = requireRuntime.resolve("@azure-tools/typespec-autorest");
const openapiInternal = await import(
  pathToFileURL(path.join(path.dirname(openapiEntry), "openapi.js")).href
);
const emitInternal = await import(
  pathToFileURL(path.join(path.dirname(openapiEntry), "emit.js")).href
);
const compilerEntry = requireRuntime.resolve("@typespec/compiler");
const yaml = await import(
  pathToFileURL(createRequire(compilerEntry).resolve("yaml")).href
);
const packageRoot = (entry, name) => {
  let directory = path.dirname(entry);
  while (true) {
    const file = path.join(directory, "package.json");
    if (fs.existsSync(file)) {
      const pkg = JSON.parse(fs.readFileSync(file, "utf8"));
      if (pkg.name === name) return { root: directory, pkg };
    }
    const parent = path.dirname(directory);
    assert.notEqual(parent, directory);
    directory = parent;
  }
};
const compilerPackage = packageRoot(compilerEntry, "@typespec/compiler");
const autorestPackage = packageRoot(openapiEntry, "@azure-tools/typespec-autorest");
assert.equal(compilerPackage.pkg.version, "1.18.0");
assert.equal(autorestPackage.pkg.version, "0.74.0");
const specs = normalize(input.specsRepo);
const projectDir = normalize(path.join(specs, input.project));
const configPath = normalize(path.join(projectDir, "tspconfig.yaml"));
const main = normalize(path.join(projectDir, "main.tsp"));
const oldModules = normalize(path.join(specs, "node_modules"));
const runtimeModules = normalize(path.join(input.runtime, "node_modules"));
const remap = (filename) => {
  const normal = normalize(filename);
  if (normal.toLowerCase() === oldModules.toLowerCase()) return runtimeModules;
  if (normal.toLowerCase().startsWith(oldModules.toLowerCase() + "/")) {
    return runtimeModules + normal.slice(oldModules.length);
  }
  return filename;
};
const host = { ...compiler.NodeHost };
for (const name of ["readFile", "readDir", "stat", "realpath", "getJsImport"]) {
  if (compiler.NodeHost[name]) {
    host[name] = (filename, ...args) => compiler.NodeHost[name](remap(filename), ...args);
  }
}
const originalConfig = fs.readFileSync(configPath, "utf8");
const config = yaml.parse(originalConfig);
if (config.kind === "project") {
  delete config.kind;
  delete config.entrypoint;
  delete config.features;
}
config.options ??= {};
const emitterOptions = (config.options["@azure-tools/typespec-autorest"] ??= {});
const dataset = normalize(input.dataset);
const outputDirectory = normalize(path.join(dataset, "projects", input.project, "swagger"));
emitterOptions["emitter-output-dir"] = outputDirectory;
emitterOptions["arm-types-dir"] = normalize(path.join(dataset, "common-types", "resource-management"));
emitterOptions["service-yaml"] = "never";
if (typeof emitterOptions["output-file"] === "string") {
  emitterOptions["output-file"] = emitterOptions["output-file"].replace(
    /^(?:(?:\.\.\/)+|\{project-root\}\/)+/,
    "",
  );
}
const normalizedConfig = yaml.stringify(config);
const baseReadFile = host.readFile;
host.readFile = async (filename) =>
  normalize(filename).toLowerCase() === configPath.toLowerCase()
    ? compiler.createSourceFile(normalizedConfig, filename)
    : baseReadFile(filename);
host.writeFile = async () => { throw new Error("Trace host forbids writes."); };
host.mkdirp = async () => { throw new Error("Trace host forbids directory writes."); };
assert.equal(
  execFileSync("git", ["-C", specs, "rev-parse", "HEAD"], { encoding: "utf8" }).trim(),
  "6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc",
);
assert.equal(
  execFileSync("git", ["-C", specs, "diff", "--name-only", "HEAD", "--", "*.tsp"], { encoding: "utf8" }).trim(),
  "",
);
const [options, optionDiagnostics] = await compiler.resolveCompilerOptions(host, {
  cwd: projectDir,
  entrypoint: main,
  overrides: { emit: [] },
});
assert.ok(!optionDiagnostics.some((diagnostic) => diagnostic.severity === "error"),
  optionDiagnostics.map((d) => `${d.code}: ${d.message}`).join("\n"));
const program = await compiler.compile(host, main, {
  ...options,
  emit: [],
  noEmit: true,
  warningAsError: false,
});
const compileErrors = program.diagnostics.filter((d) => d.severity === "error");
assert.equal(compileErrors.length, 0, compileErrors.map((d) => `${d.code}: ${d.message}`).join("\n"));
const compileMs = performance.now() - started;
const resolved = autorest.resolveAutorestOptions(program, outputDirectory, {
  ...options.options?.["@azure-tools/typespec-autorest"],
  version: input.apiVersion,
  "service-yaml": "never",
});
const normalRecords = await autorest.getAllServicesAtAllVersions(program, resolved);
const normal = normalRecords.flatMap((record) => record.versioned ? record.versions : [record]);
assert.ok(normal.length > 0, `No selected service document for ${input.apiVersion}`);
const sourceHashes = new Map();
const location = (target) => {
  try {
    const loc = compiler.getSourceLocation(target, { locateId: true });
    if (!loc || loc.isSynthetic) return undefined;
    const filename = normalize(loc.file.path);
    if (!filename.toLowerCase().startsWith(specs.toLowerCase() + "/") ||
        filename.toLowerCase().startsWith(oldModules.toLowerCase() + "/")) return undefined;
    const point = loc.file.getLineAndCharacterOfPosition(loc.pos);
    if (!sourceHashes.has(filename)) sourceHashes.set(filename, hash(fs.readFileSync(filename)));
    return {
      file: path.relative(specs, filename).replaceAll("\\", "/"),
      sourceFile: path.relative(projectDir, filename).replaceAll("\\", "/"),
      line: point.line + 1,
      column: point.character + 1,
      sha256: sourceHashes.get(filename),
    };
  } catch {
    return undefined;
  }
};
const describe = (type, edge) => {
  const loc = location(type);
  if (!loc) return undefined;
  return {
    edge,
    kind: type.kind,
    name: type.name,
    fullName: compiler.getTypeName(type),
    owner: type.kind === "ModelProperty" ? compiler.getTypeName(type.model) : undefined,
    ...loc,
  };
};
const lineage = (type) => {
  const result = [];
  const seen = new Set();
  const visit = (value, edge, depth) => {
    if (!value || seen.has(value) || depth > 12) return;
    seen.add(value);
    const item = describe(value, edge);
    if (item) result.push(item);
    visit(value.sourceProperty, "sourceProperty", depth + 1);
    visit(value.sourceModel, "sourceModel", depth + 1);
    visit(value.projectionSource, "projectionSource", depth + 1);
    for (const source of value.sourceModels ?? []) visit(source.model, `sourceModels.${source.usage}`, depth + 1);
    if (value.kind === "Model") visit(value.baseModel, "baseModel", depth + 1);
    if (value.kind === "Union") {
      for (const variant of value.variants.values()) {
        visit(variant, "unionVariant", depth + 1);
        visit(variant.type, "variantType", depth + 1);
      }
    }
    if (value.kind === "Model" && compiler.isArrayModelType(value)) {
      visit(value.indexer?.value, "arrayElement", depth + 1);
    }
  };
  visit(type, "actual", 0);
  return result;
};
const shape = (type, seen = new Set()) => {
  if (!type || seen.has(type)) return [];
  seen.add(type);
  if (type.kind === "Union") {
    return [...type.variants.values()].flatMap((variant) => shape(variant.type, new Set(seen)));
  }
  if (type.kind !== "Model") return [];
  if (compiler.isRecordModelType(type)) return [[]];
  if (compiler.isArrayModelType(type)) return shape(type.indexer?.value, seen).map((suffix) => ["items", ...suffix]);
  return [];
};
const allProperties = (model) => {
  const result = new Map();
  const seen = new Set();
  for (let current = model; current && !seen.has(current); current = current.baseModel) {
    seen.add(current);
    for (const [name, property] of current.properties) if (!result.has(name)) result.set(name, property);
  }
  return [...result.values()];
};
const definitions = [];
const bindings = [];
const operationRecords = [];
const documents = [];
const selectedGraphs = [];
const seenContexts = new Set();
for (const record of normal) {
  const context = record.context;
  if (seenContexts.has(context)) continue;
  seenContexts.add(context);
  if (input.focus) {
    const samePoint = (source, focus) =>
      source && source.sourceFile === focus.sourceFile &&
      source.line === focus.line && source.column === focus.column &&
      source.kind === focus.targetKind;
    const reachable = [];
    const declarations = [];
    const recordFocus = (target, route, destination) => {
      const source = describe(target, "selected-semantic-type");
      if (!input.focus.some((focus) => samePoint(source, focus))) return;
      const value = target.kind === "ModelProperty" || target.kind === "UnionVariant"
        ? target.type : target.kind === "Operation" ? target.returnType : target;
      destination.push({
        source, route, typeKind: value.kind, typeName: compiler.getTypeName(value),
        dictionaryPaths: shape(value),
      });
    };
    const visited = new Set();
    const externalReference = (type) =>
      autorest.getRef(program, type) ||
      arm.getExternalTypeRef(program, type) ||
      (arm.isArmCommonType(type) && arm.getArmCommonTypeOpenAPIRef(program, type, {
        version: context.version, service: context.service,
      }));
    const walk = (type, route) => {
      if (!type || visited.has(type)) return;
      visited.add(type);
      recordFocus(type, route, reachable);
      if (type.kind === "Model") {
        for (const property of type.properties.values()) {
          recordFocus(property, [...route, property.name], reachable);
          walk(property.type, [...route, property.name, "value"]);
        }
        walk(type.indexer?.value, [...route, "indexer"]);
        walk(type.baseModel, [...route, "base"]);
        if (!externalReference(type)) {
          for (const derived of type.derivedModels ?? []) {
            if (!externalReference(derived) && !compiler.isTemplateDeclaration(derived) &&
                (!derived.templateMapper?.args?.length || derived.derivedModels.length > 0)) {
              walk(derived, [...route, "derived"]);
            }
          }
        }
      } else if (type.kind === "Union") {
        for (const variant of type.variants.values()) {
          recordFocus(variant, [...route, "variant"], reachable);
          walk(variant.type, [...route, "variantValue"]);
        }
      } else if (type.kind === "Tuple") {
        for (const value of type.values) walk(value, [...route, "tuple"]);
      }
    };
    const [service, diagnostics] = http.getHttpService(program, context.service.type);
    for (const operation of service.operations) {
      recordFocus(operation.operation, [compiler.getTypeName(operation.operation)], reachable);
      walk(operation.operation.parameters, [compiler.getTypeName(operation.operation), "parameters"]);
      walk(operation.operation.returnType, [compiler.getTypeName(operation.operation), "return"]);
    }
    const visitNamespace = (namespace) => {
      for (const model of namespace.models.values()) {
        recordFocus(model, ["namespace-declaration"], declarations);
        for (const property of model.properties.values()) recordFocus(property, ["namespace-declaration"], declarations);
      }
      for (const union of namespace.unions.values()) {
        recordFocus(union, ["namespace-declaration"], declarations);
        for (const variant of union.variants.values()) recordFocus(variant, ["namespace-declaration"], declarations);
      }
      for (const child of namespace.namespaces.values()) visitNamespace(child);
    };
    visitNamespace(context.service.type);
    selectedGraphs.push({
      service: compiler.getNamespaceFullName(context.service.type), version: context.version,
      operationCount: service.operations.length, visitedTypes: visited.size,
      diagnostics: diagnostics.map((d) => ({ code: d.code, severity: d.severity })),
      reachable, declarations, focus: input.focus,
      followsSourceModelsOrHistoricalTypes: false,
      derivedTraversal: "Emitter includeDerivedModel predicate; never expand externally referenced/common-type base models.",
      omitUnreachableTypes: resolved.omitUnreachableTypes,
    });
  }
  const baseProxy = openapiInternal.createDocumentProxy(program, context.service, resolved, context.version);
  const typed = [];
  const proxy = {
    ...baseProxy,
    writeDefinition(name, processed, schema) {
      typed.push({ name, processed, schema });
      return baseProxy.writeDefinition(name, processed, schema);
    },
    createOrGetEndpoint(operation, localContext) {
      operationRecords.push({
        path: operation.path, verb: operation.verb,
        sources: lineage(operation.operation),
        returnType: compiler.getTypeName(operation.operation.returnType),
      });
      return baseProxy.createOrGetEndpoint(operation, localContext);
    },
  };
  const tracedContext = { ...context, proxy };
  const results = await autorest.getOpenAPIForService(tracedContext, resolved);
  for (const result of results) {
    const filename = emitInternal.resolveOutputFile(
      program, context.service, context.multiService, resolved, context.version, result.feature,
    );
    const sorted = autorest.sortOpenAPIDocument(result.document);
    const text = JSON.stringify(sorted, null, 2) + "\n";
    const relative = path.relative(dataset, filename).replaceAll("\\", "/");
    assert.ok(!relative.startsWith("../"), relative);
    const expected = fs.readFileSync(filename);
    const equal = hash(Buffer.from(text)) === hash(expected);
    documents.push({
      file: relative, version: context.version, feature: result.feature,
      generatedSha256: hash(Buffer.from(text)), retainedSha256: hash(expected), byteEqual: equal,
      semanticEqual: JSON.stringify(sorted) === JSON.stringify(JSON.parse(expected)),
    });
  }
  const visited = new Set();
  const bind = (type, schema, pointer, visibility, ownerSources = []) => {
    if (!type || !schema || typeof schema !== "object" || pointer.length > 30) return;
    const signature = JSON.stringify([pointer, type.kind, compiler.getTypeName(type)]);
    if (visited.has(signature)) return;
    visited.add(signature);
    const sources = [...ownerSources, ...lineage(type)];
    if (schema.additionalProperties || schema.$ref || shape(type).length) {
      bindings.push({
        path: pointer, visibility, schema, typeKind: type.kind,
        typeName: compiler.getTypeName(type), dictionaryPaths: shape(type), sources,
      });
    }
    if (schema.$ref) return;
    if (type.kind === "Union") {
      const nonNull = [...type.variants.values()].filter((v) => !compiler.isNullType(v.type));
      if (nonNull.length === 1) bind(nonNull[0].type, schema, pointer, visibility, sources);
      return;
    }
    if (type.kind !== "Model") return;
    if (schema.items && compiler.isArrayModelType(type)) {
      bind(type.indexer?.value, schema.items, [...pointer, "items"], visibility, sources);
    }
    if (schema.additionalProperties && type.indexer) {
      bind(type.indexer.value, schema.additionalProperties, [...pointer, "additionalProperties"], visibility, ownerSources);
    }
    for (const [wireName, value] of Object.entries(schema.properties ?? {})) {
      const matches = allProperties(type).filter((p) => compiler.resolveEncodedName(program, p, "application/json") === wireName);
      if (matches.length !== 1) continue;
      const property = matches[0];
      let origins = lineage(property);
      if (wireName === "properties" && arm.getArmResource(program, type) && shape(property.type).length) {
        origins = [...origins, ...lineage(type).map((s) => ({ ...s, edge: "resource-properties-owner" }))];
      }
      bind(property.type, value, [...pointer, "properties", wireName], visibility, origins);
    }
  };
  for (const { name, processed, schema } of typed) {
    const plain = JSON.parse(JSON.stringify(schema));
    definitions.push({
      name, visibility: processed.visibility, typeKind: processed.type.kind,
      typeName: compiler.getTypeName(processed.type), sources: lineage(processed.type),
      schemaSha256: hash(JSON.stringify(plain)),
    });
    bind(processed.type, plain, ["definitions", name], processed.visibility);
  }
}
const output = {
  project: input.project, apiVersion: input.apiVersion, startedAt,
  compileMs, durationMs: performance.now() - started,
  compilerVersion: compilerPackage.pkg.version, autorestVersion: autorestPackage.pkg.version,
  compilerEntrySha256: hash(fs.readFileSync(compilerEntry)),
  emitterEntrySha256: hash(fs.readFileSync(openapiEntry)),
  emitterCoreSha256: hash(fs.readFileSync(path.join(path.dirname(openapiEntry), "openapi.js"))),
  sourceConfigSha256: hash(originalConfig), traceConfigSha256: hash(normalizedConfig),
  hostWritesForbidden: true, noBaselineReplaced: true,
  documents, definitions, bindings, operations: operationRecords, selectedGraphs,
  diagnostics: program.diagnostics.map((d) => ({ code: d.code, severity: d.severity, message: d.message })),
};
fs.mkdirSync(path.dirname(outputFile), { recursive: true });
fs.writeFileSync(outputFile, JSON.stringify(output, null, 2) + "\n", "utf8");
console.log(JSON.stringify({
  project: input.project, compileMs, durationMs: output.durationMs,
  documents, definitions: definitions.length, bindings: bindings.length,
}));
