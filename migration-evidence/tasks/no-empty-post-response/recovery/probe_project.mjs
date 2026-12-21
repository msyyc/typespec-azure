import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import fs from "node:fs";
import { createRequire } from "node:module";
import path from "node:path";
import { pathToFileURL } from "node:url";

const [inputFile, fullReceiptFile, outputFile, artifactRuntimeFile] = process.argv.slice(2);
const input = JSON.parse(fs.readFileSync(inputFile, "utf8"));
const full = JSON.parse(fs.readFileSync(fullReceiptFile, "utf8"));
const attestedRuntime = JSON.parse(fs.readFileSync(artifactRuntimeFile, "utf8"));
const { specsRepo, project, tspRules } = input;
const target = "@azure-tools/typespec-azure-resource-manager/no-empty-post-response";
assert.deepEqual(tspRules, [target]);
assert.equal(input.nativeMode, "target-only");
assert.equal(input.scope, "source");
const projectDir = path.resolve(specsRepo, project.sourcePath);
const requireFromSpecs = createRequire(path.join(specsRepo, "package.json"));
const libraries = new Map();
const modules = new Map();
const packages = [];
let compiler;
const sha = (bytes) => createHash("sha256").update(bytes).digest("hex");
const result = {
  project: project.sourcePath,
  selectedApiVersion: project.apiVersion,
  inputSha256: sha(fs.readFileSync(inputFile)),
  fullReceiptSha256: sha(fs.readFileSync(fullReceiptFile)),
  status: "running",
  packages,
};

async function load(name) {
  if (modules.has(name)) return modules.get(name);
  const resolved = compiler
    ? await compiler.resolveModule(
        {
          realpath: fs.promises.realpath,
          stat: fs.promises.stat,
          readFile: (file) => fs.promises.readFile(file, "utf8"),
        },
        name,
        { baseDir: specsRepo, conditions: ["import"] },
      )
    : undefined;
  const entrypoint = fs.realpathSync(resolved ? resolved.mainFile : requireFromSpecs.resolve(name));
  const identity = { name, entrypoint, sha256: sha(fs.readFileSync(entrypoint)) };
  let directory = path.dirname(entrypoint);
  while (true) {
    const file = path.join(directory, "package.json");
    if (fs.existsSync(file)) {
      const manifest = JSON.parse(fs.readFileSync(file, "utf8"));
      if (manifest.name === name) {
        identity.version = manifest.version;
        break;
      }
    }
    const parent = path.dirname(directory);
    assert.notEqual(parent, directory, `Missing package identity for ${name}`);
    directory = parent;
  }
  const recorded =
    full.packages.find((item) => item.name === name) ??
    attestedRuntime.packages.find((item) => item.name === name);
  if (recorded) {
    assert.equal(identity.sha256, recorded.sha256, `Runtime drift: ${name}`);
    assert.equal(identity.version, recorded.version, `Version drift: ${name}`);
  }
  packages.push(identity);
  const module = await import(pathToFileURL(entrypoint).href);
  modules.set(name, module);
  if (module.$lib) libraries.set(name, module.$lib);
  return module;
}

try {
  compiler = await load("@typespec/compiler");
  const arm = await load("@azure-tools/typespec-azure-resource-manager");
  await load("@azure-tools/typespec-autorest");
  const core = await load("@azure-tools/typespec-azure-core");
  const http = await load("@typespec/http");
  const versioning = await load("@typespec/versioning");
  const openapi = await load("@typespec/openapi");
  const compilerEntry = packages[0].entrypoint;
  for (const pkg of packages.slice(1)) {
    assert.equal(
      fs.realpathSync(createRequire(pkg.entrypoint).resolve("@typespec/compiler")),
      compilerEntry,
    );
  }
  const expectedFunctions = [
    [compiler, "getSourceLocation"],
    [compiler, "getLocationContext"],
    [compiler, "getNamespaceFullName"],
    [http, "getAllHttpServices"],
    [http, "getHttpOperation"],
    [versioning, "getAvailabilityMap"],
    [versioning, "getVersions"],
    [arm, "isResourceOperation"],
    [core, "getLroMetadata"],
  ];
  for (const [module, name] of expectedFunctions)
    assert.equal(typeof module[name], "function", name);
  const [options, configDiagnostics] = await compiler.resolveCompilerOptions(compiler.NodeHost, {
    cwd: projectDir,
    entrypoint: path.join(projectDir, "main.tsp"),
    overrides: { emit: [] },
  });
  assert.equal(configDiagnostics.filter((item) => item.severity === "error").length, 0);
  const canonical = (name) => {
    if (name.startsWith("@")) return name;
    const matches = [...libraries].filter(([packageName, library]) => {
      const short =
        library.alias ??
        /^@typespec\/(.+)$/.exec(packageName)?.[1] ??
        /^@[^/]+\/typespec-(.+)$/.exec(packageName)?.[1] ??
        /^typespec-(.+)$/.exec(packageName)?.[1];
      return short && name.startsWith(`${short}/`);
    });
    assert(matches.length <= 1, `Ambiguous short rule ${name}`);
    return matches.length === 1 ? `${matches[0][0]}/${name.slice(name.indexOf("/") + 1)}` : name;
  };
  const targetOptions = { [target]: true };
  async function collectOptions(ruleSet, baseDir, stack = []) {
    for (const reference of ruleSet.extends ?? []) {
      const identity = reference.startsWith("file:")
        ? path.resolve(baseDir, reference.slice(5))
        : canonical(reference);
      assert(!stack.includes(identity), "Cyclic linter ruleset");
      let inherited,
        directory = baseDir;
      if (reference.startsWith("file:")) {
        inherited =
          createRequire(compilerEntry)("yaml").parse(fs.readFileSync(identity, "utf8")) ?? {};
        directory = path.dirname(identity);
      } else {
        const separator = identity.lastIndexOf("/");
        const packageName = identity.slice(0, separator);
        if (packageName === "@typespec/compiler") continue;
        const library = await load(packageName);
        inherited = compiler.resolveLinterDefinition(packageName, library.$linter).ruleSets[
          identity.slice(separator + 1)
        ];
        assert(inherited, `Unresolved inherited rule set ${identity}`);
      }
      await collectOptions(inherited, directory, [...stack, identity]);
    }
    for (const [name, value] of Object.entries(ruleSet.enable ?? {})) {
      if (canonical(name) === target && value !== false) targetOptions[target] = value;
    }
  }
  await collectOptions(options.linterRuleSet ?? {}, projectDir);
  result.targetOptions = targetOptions;
  result.compileProfile = {
    emit: [],
    noEmit: true,
    warningAsError: false,
    nativeMode: "target-only",
  };
  const program = await compiler.compile(compiler.NodeHost, path.join(projectDir, "main.tsp"), {
    ...options,
    emit: [],
    noEmit: true,
    warningAsError: false,
    linterRuleSet: { enable: targetOptions },
  });
  const errors = program.diagnostics.filter((item) => item.severity === "error");
  assert.equal(errors.length, 0, errors.map((item) => `${item.code}: ${item.message}`).join("\n"));
  function location(type, locateId = true) {
    const source = compiler.getSourceLocation(type, { locateId });
    const position = source.file.getLineAndCharacterOfPosition(source.pos);
    return {
      sourceFile: path.relative(projectDir, source.file.path).replaceAll("\\", "/"),
      line: position.line + 1,
      column: position.character + 1,
      pos: source.pos,
      end: source.end,
    };
  }
  function format(diag) {
    const { sourceFile, line, column } = location(diag.target);
    return { rule: diag.code, message: diag.message, sourceFile, line, column };
  }
  const diagKey = (diag) =>
    JSON.stringify([
      diag.rule,
      diag.message,
      diag.sourceFile ?? null,
      diag.line ?? null,
      diag.column ?? null,
    ]);
  function multiset(rows) {
    const counts = new Map();
    for (const row of rows) counts.set(diagKey(row), (counts.get(diagKey(row)) ?? 0) + 1);
    return [...counts].sort(([a], [b]) => a.localeCompare(b));
  }
  const actual = program.diagnostics.filter((item) => item.code === target);
  result.configuredDiagnostics = actual.map(format);
  assert.deepEqual(
    multiset(result.configuredDiagnostics),
    multiset(full.rawDiagnostics),
    "Probe/full configured multiset differs",
  );
  // Use the same installed linter entrypoint as the pinned worker's pre-suppression capture.
  const { createLinter } = await import(
    pathToFileURL(path.join(path.dirname(compilerEntry), "core", "linter.js")).href
  );
  const linter = createLinter(program, async (name) => {
    const library = await load(name);
    return library.$linter
      ? { linter: compiler.resolveLinterDefinition(name, library.$linter) }
      : undefined;
  });
  const linterSetup = await linter.extendRuleSet({ enable: targetOptions });
  assert.equal(linterSetup.filter((item) => item.severity === "error").length, 0);
  const lint = await linter.lint();
  const preSuppressed = lint.diagnostics.filter((item) => item.code === target).map(format);
  assert.deepEqual(
    multiset(preSuppressed),
    multiset(full.rawDiagnostics.concat(full.suppressedDiagnostics)),
    "Probe/full pre-suppression multiset differs",
  );
  result.diagnosticReconciliation = {
    fullConfigured: full.rawDiagnostics.length,
    probeConfigured: actual.length,
    fullSuppressed: full.suppressedDiagnostics.length,
    probePreSuppression: preSuppressed.length,
    configuredExactMultiset: true,
    preSuppressionExactMultiset: true,
  };
  const nsName = (namespace) => (namespace ? compiler.getNamespaceFullName(namespace) : null);
  const versionRecord = (version) => ({
    name: version.name,
    value: version.value,
    index: version.index,
  });
  function versionFacts(type) {
    const [, versionMap] = versioning.getVersions(program, type);
    const versions = versionMap?.getVersions() ?? [];
    const availability = versioning.getAvailabilityMap(program, type);
    return {
      added: (versioning.getAddedOnVersions(program, type) ?? []).map(versionRecord),
      removed: (versioning.getRemovedOnVersions(program, type) ?? []).map(versionRecord),
      availability: availability
        ? [...availability].map(([name, state]) => ({
            name,
            state,
            value: versions.find((version) => version.name === name)?.value,
          }))
        : null,
      versionList: versions.map(versionRecord),
      absentMapMeaning:
        "No applicable explicit map is not evidence of absence; containing interface/namespace facts are retained separately.",
    };
  }
  function responseData(operation) {
    return operation.responses.map((response) => ({
      statusCodes: response.statusCodes,
      variants: response.responses.map((variant) => ({
        hasBody: variant.body !== undefined,
        bodyKind: variant.body?.type.kind ?? null,
        bodyType: variant.body ? compiler.getTypeName(variant.body.type) : null,
        bodyIsVoid: variant.body ? compiler.isVoidType(variant.body.type) : false,
      })),
    }));
  }
  function basic(operation) {
    return {
      name: operation.name,
      interface: operation.interface?.name ?? null,
      namespace: nsName(operation.namespace),
      ...location(operation),
    };
  }
  const originals = [];
  result.operations = actual.map((diagnostic, index) => {
    const operation = diagnostic.target;
    assert.equal(operation.kind, "Operation");
    const [resolved, httpDiagnostics] = http.getHttpOperation(program, operation);
    const lro = core.getLroMetadata(program, operation);
    const source = compiler.getSourceLocation(operation);
    const sourceSnapshot = {
      operation,
      namespace: operation.namespace,
      iface: operation.interface,
      name: operation.name,
      verb: resolved.verb,
      path: resolved.path,
      responses: JSON.stringify(responseData(resolved)),
      lro: lro !== undefined,
    };
    originals.push(sourceSnapshot);
    const violation =
      resolved.verb === "post" &&
      lro === undefined &&
      resolved.responses.some(
        (response) =>
          response.statusCodes === 200 &&
          response.responses.some(
            (variant) => !variant.body || compiler.isVoidType(variant.body.type),
          ),
      );
    if (!violation)
      throw new Error("SOURCE_PREDICATE_INCONSISTENT: captured warning lacks its source predicate");
    return {
      ordinal: index,
      diagnostic: format(diagnostic),
      operation: basic(operation),
      sourceRange: {
        ...location(operation, false),
        excerpt: source.file.text.slice(source.pos, source.end),
        fileSha256: sha(source.file.text),
      },
      verb: resolved.verb,
      path: resolved.path,
      uriTemplate: resolved.uriTemplate ?? null,
      responses: responseData(resolved),
      nativeLroRecognizedBeforeExposureWalk: lro !== undefined,
      sourcePredicateSatisfied: true,
      locationContext: compiler.getLocationContext(program, operation).type,
      explicitOperationId: openapi.getOperationId(program, operation) ?? null,
      namespaceArmProvider: operation.namespace
        ? arm.getArmProviderNamespace(program, operation.namespace)
        : null,
      operationVersioning: versionFacts(operation),
      interfaceVersioning: operation.interface ? versionFacts(operation.interface) : null,
      selectedMatches: [],
      httpDiagnostics: httpDiagnostics.map((item) => ({
        code: item.code,
        severity: item.severity,
        message: item.message,
      })),
    };
  });
  const [services, serviceDiagnostics] = http.getAllHttpServices(program);
  result.sourceHttpServiceDiagnostics = serviceDiagnostics.map((item) => ({
    code: item.code,
    severity: item.severity,
    message: item.message,
  }));
  result.services = services.map((service) => ({
    namespace: nsName(service.namespace),
    operationCount: service.operations.length,
  }));
  result.sourcePostOperations = [];
  for (const service of services) {
    for (const operation of service.operations) {
      if (
        operation.verb !== "post" ||
        compiler.getLocationContext(program, operation.operation).type !== "project"
      )
        continue;
      result.sourcePostOperations.push({
        operation: basic(operation.operation),
        verb: operation.verb,
        path: operation.path,
        responses: responseData(operation),
        service: nsName(service.namespace),
      });
    }
  }
  const experimental = await import(
    pathToFileURL(requireFromSpecs.resolve("@typespec/compiler/experimental")).href
  );
  result.projectionContract =
    "Same version snapshot clone API used by pinned native-coverage-worker.mjs alignment, without emitting Swagger or rerunning the lint on projected types. Original target object/HTTP metadata invariants checked after cloning.";
  result.selectedServices = [];
  for (const service of compiler.listServices(program)) {
    const mutators = versioning.getVersioningMutators(program, service.type);
    let namespace = service.type;
    let projection = "unversioned";
    if (mutators?.kind === "versioned") {
      const snapshot = mutators.snapshots.find((item) => item.version.value === project.apiVersion);
      if (!snapshot) {
        result.selectedServices.push({
          namespace: nsName(service.type),
          status: "no-selected-version",
          availableVersions: mutators.snapshots.map((item) => versionRecord(item.version)),
        });
        continue;
      }
      namespace = experimental.unsafe_mutateSubgraphWithNamespace(
        program,
        [snapshot.mutator],
        namespace,
      ).type;
      projection =
        namespace === service.type
          ? "selected-version-unchanged-identity"
          : "selected-version-clone";
    } else if (mutators?.kind === "transient") {
      namespace = experimental.unsafe_mutateSubgraphWithNamespace(
        program,
        [mutators.mutator],
        namespace,
      ).type;
      projection = "transient-dependency-clone";
    }
    const [selected, diagnostics] = http.getHttpService(program, namespace);
    const posts = selected.operations.filter((item) => item.verb === "post");
    result.selectedServices.push({
      namespace: nsName(namespace),
      projection,
      diagnostics: diagnostics.map((item) => ({
        code: item.code,
        severity: item.severity,
        message: item.message,
      })),
      posts: posts.map((item) => ({
        operation: basic(item.operation),
        verb: item.verb,
        path: item.path,
        responses: responseData(item),
        explicitOperationId: openapi.getOperationId(program, item.operation) ?? null,
      })),
    });
    for (const [ordinal, original] of originals.entries()) {
      for (const operation of posts) {
        if (operation.operation.node !== original.operation.node) continue;
        if (operation.operation.interface?.node !== original.operation.interface?.node) continue;
        result.operations[ordinal].selectedMatches.push({
          operation: basic(operation.operation),
          verb: operation.verb,
          path: operation.path,
          responses: responseData(operation),
          explicitOperationId: openapi.getOperationId(program, operation.operation) ?? null,
          proof:
            "Same actual compiler AST operation node and containing interface AST node across the supported selected-version clone; no name-only correspondence.",
        });
      }
    }
  }
  for (const [ordinal, original] of originals.entries()) {
    const operation = original.operation;
    assert.equal(operation.namespace, original.namespace);
    assert.equal(operation.interface, original.iface);
    assert.equal(operation.name, original.name);
    const [resolved] = http.getHttpOperation(program, operation);
    assert.equal(resolved.verb, original.verb);
    assert.equal(resolved.path, original.path);
    assert.equal(JSON.stringify(responseData(resolved)), original.responses);
    assert.equal(core.getLroMetadata(program, operation) !== undefined, original.lro);
    result.operations[ordinal].registeredResourceAssociation = arm.isResourceOperation(
      program,
      operation,
    );
    result.operations[ordinal].providerOperationMarker = arm.isProviderOperation(
      program,
      operation,
    );
  }
  result.originalSourceEntityAndHttpMetadataUnchanged = true;
  result.resourceAssociationLimit =
    "Current actual registered-model association only; not an exact replay of deprecated getArmResources traversal or a pure PR-gain estimate.";
  result.status = "success";
} catch (error) {
  result.status = "failed";
  result.error = error.stack ?? String(error);
  process.exitCode = 1;
} finally {
  fs.writeFileSync(outputFile, JSON.stringify(result, null, 2) + "\n");
  console.log(
    JSON.stringify({
      project: result.project,
      status: result.status,
      configured: result.configuredDiagnostics?.length,
      error: result.error,
    }),
  );
}
