import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import fs from "node:fs";
import { createRequire } from "node:module";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const sha = (bytes) => createHash("sha256").update(bytes).digest("hex");
export async function capture(program, compiler, packages, input, diagnostics, location) {
  const arm = packages.find((pkg) => pkg.name === "@azure-tools/typespec-azure-resource-manager");
  assert(arm);
  const file = path.join(path.dirname(arm.entrypoint), "rules", "arm-resource-patch.js");
  const original = fs.readFileSync(file, "utf8");
  let source = original;
  function replace(before, after) {
    assert.equal(source.split(before).length, 2, `Unique production probe: ${before}`);
    source = source.replace(before, after);
  }
  source = "export const evidence = { candidates: [], decisions: [], active: undefined };\n" + source;
  replace("function checkOperation(operation) {",
    "function checkOperation(operation) {\n evidence.active = operation;");
  replace('const resource = getResourceOperation(context.program, operation)?.resourceType;',
    'const resource = getResourceOperation(context.program, operation)?.resourceType;\n' +
    'evidence.candidates.push({ operation, resource });');
  replace("function checkModel(patchModel, resourceModel, fallback) {",
    "function checkModel(patchModel, resourceModel, fallback, jsonPath = []) {");
  replace("const counterpart = properties.get(name);",
    `const counterpart = properties.get(name);
     const decision = { operation, resource, patchModel, resourceModel, name, property, counterpart,
       target, jsonPath: [...jsonPath, name], resourceVisible: counterpart && isInput(counterpart),
       family: null };
     evidence.decisions.push(decision);`);
  replace("if (counterpart === undefined || !isInput(counterpart)) {",
    'if (counterpart === undefined || !isInput(counterpart)) {\n decision.family = "missingProperty";');
  replace("checkModel(patchObject, resourceObject, target);",
    "checkModel(patchObject, resourceObject, target, [...jsonPath, name]);");
  replace("!compatibleType(property.type, counterpart.type) && !reported.has(property)",
    '(decision.family = compatibleType(property.type, counterpart.type) ? null : "incompatibleProperty") && !reported.has(property)');
  source = source.replace(/(from\s+)(["'])([^"']+)\2/g, (_, prefix, quote, specifier) =>
    prefix + quote + (specifier.startsWith(".")
      ? new URL(specifier, pathToFileURL(file)).href
      : pathToFileURL(createRequire(file).resolve(specifier)).href) + quote);
  const { patchOperationsRule, evidence } = await import(
    `data:text/javascript;base64,${Buffer.from(source).toString("base64")}`);
  const findings = [];
  const rule = "@azure-tools/typespec-azure-resource-manager/arm-resource-patch";
  const listener = patchOperationsRule.create({
    program,
    reportDiagnostic(diagnostic) {
      const messageId = diagnostic.messageId ?? "default";
      const template = patchOperationsRule.messages[messageId];
      const message = typeof template === "string" ? template : template(diagnostic.format);
      const before = program.diagnostics.length;
      program.reportDiagnostic({ code: rule, severity: "warning", message, target: diagnostic.target });
      findings.push({
        operation: evidence.active, messageId, message, target: location(diagnostic.target),
        compilerSuppressed: program.diagnostics.length === before,
      });
    },
  });
  compiler.navigateProgram(program, listener);
  const expected = findings.filter((finding) => !finding.compilerSuppressed).map((finding) => ({
    rule, message: finding.message, ...finding.target,
  }));
  const multiset = (items) => items.map((item) => JSON.stringify(
    Object.fromEntries(Object.entries(item).sort(([a], [b]) => a.localeCompare(b))),
  )).sort();
  assert.deepEqual(multiset(expected), multiset(diagnostics),
    "Instrumented production rule must reproduce the registered configured diagnostic multiset");
  const here = path.dirname(fileURLToPath(import.meta.url));
  const ts = createRequire(path.join(input.toolingRepo, "package.json"))("typescript");
  function historicalModule(name, overrides = {}) {
    const bytes = fs.readFileSync(path.join(here, `5481-fix-dec01-historical-${name}.ts`));
    const compiled = ts.transpileModule(bytes.toString("utf8"), {
      compilerOptions: { target: ts.ScriptTarget.ESNext, module: ts.ModuleKind.ESNext },
    }).outputText.replace(/(from\s+)(["'])([^"']+)\2/g, (_, prefix, quote, specifier) =>
      prefix + quote + (overrides[specifier] ?? (specifier.startsWith(".")
        ? new URL(specifier, pathToFileURL(file)).href
        : pathToFileURL(createRequire(file).resolve(specifier)).href)) + quote);
    return {
      sha256: sha(bytes),
      url: `data:text/javascript;base64,${Buffer.from(compiled).toString("base64")}`,
    };
  }
  const historicalBody = historicalModule("arm-resource-patch-body");
  const historicalRule = historicalModule("arm-resource-patch", {
    "./arm-resource-patch-body.js": historicalBody.url,
  });
  const { patchOperationsRule: shadow } = await import(historicalRule.url);
  const shadowFindings = [];
  compiler.navigateProgram(program, shadow.create({
    program,
    reportDiagnostic(diagnostic) {
      const messageId = diagnostic.messageId ?? "default";
      const template = shadow.messages[messageId];
      const message = typeof template === "string" ? template : template(diagnostic.format);
      const before = program.diagnostics.length;
      program.reportDiagnostic({ code: rule, severity: "warning", message, target: diagnostic.target });
      shadowFindings.push({
        messageId, message, target: location(diagnostic.target),
        compilerSuppressed: program.diagnostics.length === before,
      });
    },
  }));
  const shadowDiagnostics = shadowFindings.filter((finding) => !finding.compilerSuppressed)
    .map((finding) => ({ rule, message: finding.message, ...finding.target }));
  const shadowMatchesHistorical = input.historicalNativeDiagnostics === undefined ? undefined
    : JSON.stringify(multiset(shadowDiagnostics)) === JSON.stringify(multiset(input.historicalNativeDiagnostics));
  const require = createRequire(path.join(input.specsRepo, "package.json"));
  const http = await import(pathToFileURL(require.resolve("@typespec/http")));
  const operations = new Map();
  const describe = (type) => type && ({
    name: compiler.getTypeName(type), kind: type.kind, ...location(type),
  });
  function operationInfo(operation) {
    if (!operations.has(operation)) {
      const [resolved] = http.getHttpOperation(program, operation);
      const resource = evidence.candidates.find((candidate) => candidate.operation === operation)?.resource;
      operations.set(operation, {
        operation: describe(operation), route: resolved.path,
        resource: describe(resource), body: describe(resolved.parameters.body?.type),
      });
    }
    return operations.get(operation);
  }
  for (const candidate of evidence.candidates) operationInfo(candidate.operation);
  fs.writeFileSync(input.attributionOutput, JSON.stringify({
    project: input.project.sourcePath,
    boundary: "Installed final production rule with observation-only probes; exact configured diagnostic multiset reproduced. Compiler suppression probes are separate from captured diagnostics. Resource and path identities are retained; this is source, not projected-version evidence.",
    extraction: "Expose no new predicate or solver: log the owning rule's actual association, property counterpart and branch decisions. Imports resolve to the injected installed package closure. Instrumented traversal verified against registered execution.",
    ruleModuleSha256: sha(original), instrumentedModuleSha256: sha(source),
    historicalShadow: {
      sourceCommit: "57f2e6d49891c0fe06937949ebe078a284b55909",
      ruleSha256: historicalRule.sha256, bodySha256: historicalBody.sha256,
      boundary: "Exact admission-head name-only rule, transpiled without type changes and run against this same current compiler/library program. Not a second frozen-corpus run. Shadow/suppression observations never augment candidate raw counts.",
      rawDiagnostics: shadowDiagnostics,
      matchesHistoricalDiagnosticMultiset: shadowMatchesHistorical,
      ...(input.historicalNativeDiagnostics === undefined ? {} : {
        historicalNativeDiagnostics: input.historicalNativeDiagnostics,
      }),
    },
    rawDiagnostics: diagnostics,
    operations: [...operations.values()],
    predicateDiagnostics: findings.map(({ operation, ...finding }) => ({
      ...operationInfo(operation), ...finding,
    })),
    decisions: evidence.decisions.map((decision) => ({
      ...operationInfo(decision.operation), jsonPath: decision.jsonPath, name: decision.name,
      patchModel: describe(decision.patchModel), resourceModel: describe(decision.resourceModel),
      property: describe(decision.property), propertyType: compiler.getTypeName(decision.property.type),
      counterpart: describe(decision.counterpart),
      counterpartType: decision.counterpart && compiler.getTypeName(decision.counterpart.type),
      target: location(decision.target), resourceVisible: decision.resourceVisible ?? false,
      family: decision.family,
    })),
  }, null, 2) + "\n");
}
