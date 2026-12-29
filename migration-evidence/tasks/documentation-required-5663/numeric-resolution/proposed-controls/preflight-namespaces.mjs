import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import fs from "node:fs";
import { createRequire } from "node:module";
import path from "node:path";
import { pathToFileURL } from "node:url";

export async function capture({
  program, compiler, load, project, projectDir, specsRepo,
  rawDiagnostics, suppressedDiagnostics, location,
}) {
  const canonicalKey = (d) => JSON.stringify([d.rule, d.message, d.sourceFile, d.line, d.column]);
  const multiset = (rows) => {
    const counts = new Map();
    for (const row of rows) {
      const key = canonicalKey(row);
      counts.set(key, (counts.get(key) ?? 0) + 1);
    }
    return [...counts].sort(([a], [b]) => a.localeCompare(b));
  };
  if (project.expectedCanonicalResult) {
    const expected = JSON.parse(fs.readFileSync(project.expectedCanonicalResult, "utf8"));
    assert.deepEqual(multiset(rawDiagnostics), multiset(expected.diagnostics),
      "Configured canonical multiset changed BEFORE metadata derivation");
    assert.deepEqual(multiset(suppressedDiagnostics), multiset(expected.suppressedDiagnostics ?? []),
      "Suppressed canonical multiset changed BEFORE metadata derivation");
  }
  const require = createRequire(path.join(projectDir, "main.tsp"));
  const versioning = await load("@typespec/versioning");
  const http = await load("@typespec/http");
  const openapi = await load("@typespec/openapi");
  const tcgc = await load("@azure-tools/typespec-client-generator-core");
  const experimental = await import(pathToFileURL(require.resolve("@typespec/compiler/experimental")).href);
  const rawBefore = structuredClone(rawDiagnostics);
  const suppressedBefore = structuredClone(suppressedDiagnostics);
  const diagnosticsBefore = [...program.diagnostics];
  const sourceTypes = [];
  const sourceSignatures = new Map();
  const stateFiles = new Map();
  const services = compiler.listServices(program);
  const members = (type) => [...(type.kind === "Enum" ? type.members.values() : type.variants.values())];
  const signature = (type) => JSON.stringify([
    type.name, compiler.getTypeName(type), compiler.getDoc(program, type),
    members(type).map((m) => [m.name.toString(), m.kind === "EnumMember" ? m.value ?? m.name : m.type.kind,
                             compiler.getDoc(program, m), location(m)]),
  ]);
  const sourceLocation = (type) => {
    const result = location(type);
    const source = compiler.getSourceLocation(type);
    if (source?.file?.path && fs.existsSync(source.file.path)) {
      const filename = source.file.path;
      if (!stateFiles.has(filename)) {
        stateFiles.set(filename, createHash("sha256").update(fs.readFileSync(filename)).digest("hex"));
      }
      return { ...result, absolutePath: filename, sha256: stateFiles.get(filename),
               start: source.pos, end: source.end };
    }
    return result;
  };
  const serialize = (type, ancestors = new Set()) => {
    if (ancestors.has(type)) return { kind: type.kind, typeName: compiler.getTypeName(type), recursive: true };
    const next = new Set([...ancestors, type]);
    return ({
    kind: type.kind, name: type.name, typeName: compiler.getTypeName(type),
    namespace: type.namespace ? compiler.getNamespaceFullName(type.namespace) : null,
    doc: compiler.getDoc(program, type) ?? null, source: sourceLocation(type),
    locationContext: compiler.getLocationContext(program, type).type,
    members: members(type).map((m) => ({
      kind: m.kind, name: typeof m.name === "string" ? m.name : null,
      value: m.kind === "EnumMember" ? m.value ?? m.name : m.type.kind === "String" ? m.type.value : null,
      valueKind: m.kind === "EnumMember" ? typeof (m.value ?? m.name) : m.type.kind,
      doc: compiler.getDoc(program, m) ?? null, source: sourceLocation(m),
      locationContext: compiler.getLocationContext(program, m).type,
      declaredOwner: m.enum ? compiler.getTypeName(m.enum) : m.union ? compiler.getTypeName(m.union) : null,
      nestedType: m.kind === "UnionVariant" && ["Enum", "Union"].includes(m.type.kind)
        ? serialize(m.type, next) : null,
    })),
  }); };
  const sourceSeen = new Set();
  compiler.navigateTypesInNamespace(program.getGlobalNamespaceType(), {
    enum(type) { if (!sourceSeen.has(type)) { sourceSeen.add(type); sourceTypes.push(type); sourceSignatures.set(type, signature(type)); } },
    union(type) { if (type.name && !sourceSeen.has(type)) { sourceSeen.add(type); sourceTypes.push(type); sourceSignatures.set(type, signature(type)); } },
  });
  const results = [];
  const errors = [];
  for (const service of services) {
    const identity = new Map();
    const observe = (mutator) => {
      const result = { ...mutator };
      for (const [kind, entry] of Object.entries(mutator)) {
        const wrap = (fn, replacing = false) => function (...args) {
          const output = Reflect.apply(fn, this, args);
          identity.set(replacing ? output : args[1], args[0]);
          return output;
        };
        if (typeof entry === "function") result[kind] = wrap(entry);
        else if (entry && typeof entry === "object") {
          result[kind] = { ...entry };
          if (entry.mutate) result[kind].mutate = wrap(entry.mutate);
          if (entry.replace) result[kind].replace = wrap(entry.replace, true);
        }
      }
      return result;
    };
    const mutators = versioning.getVersioningMutators(program, service.type);
    let namespace = service.type;
    let projection = "unversioned";
    if (mutators?.kind === "versioned") {
      const snapshot = mutators.snapshots.find((s) => s.version.value === project.apiVersion);
      assert.ok(snapshot, `Missing selected version ${project.apiVersion}`);
      namespace = experimental.unsafe_mutateSubgraphWithNamespace(program, [observe(snapshot.mutator)], namespace).type;
      projection = "actual-selected-version-mutator";
    } else if (mutators?.kind === "transient") {
      namespace = experimental.unsafe_mutateSubgraphWithNamespace(program, [observe(mutators.mutator)], namespace).type;
      projection = "actual-transient-mutator";
    }
    const context = tcgc.createTCGCContext(program, "@azure-tools/typespec-autorest", { mutateNamespace: false });
    assert.equal(context.emitterName, "autorest");
    const selected = [];
    const selectedModels = [];
    const record = (type) => {
      const source = identity.get(type) ?? (sourceSignatures.has(type) ? type : null);
      const normalName = openapi.getOpenAPITypeName(program, type, {
        namespaceFilter(ns) { return !compiler.isService(program, ns); },
      });
      const explicitServiceName = openapi.getOpenAPITypeName(program, type, {
        namespaceFilter(ns) { return ns !== namespace && ns !== service.type; },
      });
      const override = tcgc.getClientNameOverride(context, type);
      const nameOnly = openapi.getOpenAPITypeName(program, type, { namespaceFilter() { return false; } });
      selected.push({
        ...serialize(type), sourceType: source ? serialize(source) : null,
        sourceBinding: source ? identity.has(type) ? "actual-mutator-source" : "same-semantic-object" : "not-recorded",
        defaultOpenAPIName: normalName, serviceRelativeOpenAPIName: explicitServiceName,
        actualAutoRestClientName: override ?? null, defaultSchemaName: override ?? normalName,
        nameOnlyOpenAPIName: nameOnly,
        namespaceMemberTraversal: true, canonicalVisibility: "READ",
      });
    };
    const recordModel = (type) => {
      if (compiler.getLocationContext(program, type).type !== "project") return;
      selectedModels.push({
        name: type.name, typeName: compiler.getTypeName(type), source: sourceLocation(type),
        namespace: type.namespace ? compiler.getNamespaceFullName(type.namespace) : null,
        sourceBinding: identity.has(type) ? "actual-mutator-source" : "same-semantic-object-or-unrecorded",
        sourceTypeName: identity.has(type) ? compiler.getTypeName(identity.get(type)) : null,
        externalReferenceArguments: (type.decorators ?? [])
          .filter((d) => d.decorator.name === "$useRef" || d.decorator.name === "useRef")
          .map((d) => d.args.map((a) => typeof a.jsValue === "string" ? a.jsValue : null)),
        baseModel: type.baseModel ? compiler.getTypeName(type.baseModel) : null,
        properties: [...type.properties.values()].map((p) => ({
          name: p.name, jsonName: compiler.resolveEncodedName(program, p, "application/json"),
          typeName: compiler.getTypeName(p.type), typeKind: p.type.kind,
          doc: compiler.getDoc(program, p) ?? null, source: sourceLocation(p),
        })),
      });
    };
    compiler.navigateTypesInNamespace(namespace, { enum: record, union: record, model: recordModel });
    const [selectedHttp, diagnostics] = http.getHttpService(program, namespace);
    results.push({ namespace: compiler.getNamespaceFullName(namespace), apiVersion: project.apiVersion,
      projection, types: selected, models: selectedModels,
      emitterOptions: program.compilerOptions?.options?.["@azure-tools/typespec-autorest"] ?? {},
      selectedOperations: selectedHttp.operations.map((o) => ({
        name: compiler.getTypeName(o.operation), path: o.path, method: o.verb,
        responseBodies: o.responses.flatMap((r) => r.responses.map((v) => ({
          status: r.statusCodes, typeName: v.body?.type ? compiler.getTypeName(v.body.type) : null,
        }))),
      })), diagnostics: diagnostics.map(({ code, severity, message }) => ({ code, severity, message })) });
  }
  for (const [type, before] of sourceSignatures) assert.equal(signature(type), before, "Source type/documentation mutated");
  for (const [filename, before] of stateFiles) {
    assert.equal(createHash("sha256").update(fs.readFileSync(filename)).digest("hex"), before, "Source input changed");
  }
  assert.deepEqual(rawDiagnostics, rawBefore);
  assert.deepEqual(suppressedDiagnostics, suppressedBefore);
  const incidental = program.diagnostics.slice(diagnosticsBefore.length).map(({ code, severity, message }) => ({ code, severity, message }));
  program.diagnostics.length = 0;
  program.diagnostics.push(...diagnosticsBefore);
  return {
    schemaVersion: 1, project: project.sourcePath, apiVersion: project.apiVersion, status: "success",
    purpose: "One authorized selected namespace/member/name metadata preflight; no Swagger generation",
    canonicalMultisetsVerifiedBeforeMetadata: Boolean(project.expectedCanonicalResult),
    selectedServices: results, sourceTypes: sourceTypes.map((type) => serialize(type)), errors,
    canonicalConfigured: multiset(rawDiagnostics), canonicalSuppressed: multiset(suppressedDiagnostics),
    originalArraysUnchanged: true, originalSourceTypesUnchanged: true,
    sourceInputHashes: [...stateFiles].map(([filename, sha256]) => ({ filename, sha256 })),
    incidentalMetadataDiagnostics: incidental, noEmission: true,
  };
}
