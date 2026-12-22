import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import fs from "node:fs";
import { createRequire } from "node:module";
import path from "node:path";
import { pathToFileURL } from "node:url";

const [requestFile, observedFile, outputFile] = process.argv.slice(2);
assert.ok(requestFile && observedFile && outputFile);
assert.ok(!fs.existsSync(outputFile), "Preserve every previous receipt");
const request = JSON.parse(fs.readFileSync(requestFile, "utf8"));
const observed = JSON.parse(fs.readFileSync(observedFile, "utf8"));
const ruleId = "@azure-tools/typespec-azure-resource-manager/no-query-in-post";
assert.equal(request.scope, "source");
assert.deepEqual(request.tspRules, [ruleId]);
assert.equal(observed.status, "success");
assert.equal(observed.suppressionReconciliation.unmatchedConfiguredCount, 0);

const specs = path.resolve(request.specsRepo);
const projectDir = path.resolve(specs, request.project.sourcePath);
const requireFromSpecs = createRequire(path.join(specs, "package.json"));
const packages = [];
async function load(name) {
  const entrypoint = fs.realpathSync(requireFromSpecs.resolve(name));
  packages.push({
    name,
    entrypoint,
    sha256: createHash("sha256").update(fs.readFileSync(entrypoint)).digest("hex"),
  });
  return import(pathToFileURL(entrypoint).href);
}
const compiler = await load("@typespec/compiler");
const http = await load("@typespec/http");
const arm = await load("@azure-tools/typespec-azure-resource-manager");
const armDirectory = path.dirname(packages.at(-1).entrypoint);
const helperFile = path.join(armDirectory, "rules", "utils.js");
const ruleFile = path.join(armDirectory, "rules", "no-query-in-post.js");
const { isTemplatedInterfaceOperation } = await import(pathToFileURL(helperFile).href);
const runtimeFiles = [helperFile, ruleFile].map((file) => ({
  file,
  sha256: createHash("sha256").update(fs.readFileSync(file)).digest("hex"),
}));
for (const item of packages.slice(1)) {
  assert.equal(
    fs.realpathSync(createRequire(item.entrypoint).resolve("@typespec/compiler")),
    packages[0].entrypoint,
  );
}
const rule = arm.$linter.rules.find((candidate) => candidate.name === "no-query-in-post");
assert.ok(rule);
const main = path.join(projectDir, "main.tsp");
const [options, configDiagnostics] = await compiler.resolveCompilerOptions(compiler.NodeHost, {
  cwd: projectDir,
  entrypoint: main,
  overrides: { emit: [] },
});
assert.equal(configDiagnostics.filter((d) => d.severity === "error").length, 0);
const defaults = await compiler.compile(compiler.NodeHost, main, {
  ...options, emit: [], noEmit: true, warningAsError: false,
});
const canonical = (name) => defaults.diagnosticCodeResolver?.resolveCode(name) ?? name;
const enable = { ...options.linterRuleSet?.enable };
const disable = { ...options.linterRuleSet?.disable };
for (const map of [enable, disable]) {
  for (const name of Object.keys(map)) {
    if (canonical(name) === ruleId) delete map[name];
  }
}
const program = await compiler.compile(compiler.NodeHost, main, {
  ...options, emit: [], noEmit: true, warningAsError: false,
  linterRuleSet: { ...options.linterRuleSet, disable, enable: { ...enable, [ruleId]: true } },
});
assert.equal(program.diagnostics.filter((d) => d.severity === "error").length, 0);

function location(target) {
  const source = compiler.getSourceLocation(target, { locateId: true });
  if (!source || source.isSynthetic) return {};
  const position = source.file.getLineAndCharacterOfPosition(source.pos);
  return {
    sourceFile: path.relative(projectDir, source.file.path).replaceAll("\\", "/"),
    line: position.line + 1,
    column: position.character + 1,
  };
}
function diagnosticKey(diagnostic) {
  return JSON.stringify([
    diagnostic.rule ?? diagnostic.code, diagnostic.message,
    diagnostic.sourceFile, diagnostic.line, diagnostic.column,
  ]);
}
function multiset(items) {
  const counts = new Map();
  for (const item of items) {
    const key = diagnosticKey(item);
    counts.set(key, (counts.get(key) ?? 0) + 1);
  }
  return [...counts].sort(([a], [b]) => a.localeCompare(b));
}
const configured = program.diagnostics.filter((d) => d.code === ruleId).map((d) => ({
  rule: d.code, message: d.message, ...location(d.target),
}));
assert.deepEqual(multiset(configured), multiset(observed.rawDiagnostics));
function qualified(operation) {
  return [
    operation.namespace && compiler.getNamespaceFullName(operation.namespace),
    operation.interface?.name, operation.name,
  ].filter(Boolean).join(".");
}
function excerpt(target) {
  const source = compiler.getSourceLocation(target, { locateId: true });
  if (!source || source.isSynthetic) return undefined;
  const line = source.file.getLineAndCharacterOfPosition(source.pos).line;
  const start = Math.max(0, line - 2);
  return {
    ...location(target), firstLine: start + 1,
    text: source.file.text.split(/\r?\n/).slice(start, line + 3).join("\n"),
  };
}
function classification(operation) {
  const templateDeclarationOrInstance = compiler.isTemplateDeclarationOrInstance(operation);
  const templatedInterfaceOperation = Boolean(isTemplatedInterfaceOperation(operation));
  return {
    templateDeclarationOrInstance,
    templateInstance: compiler.isTemplateInstance(operation),
    templatedInterfaceOperation,
    templateSourceExclusion: templateDeclarationOrInstance || templatedInterfaceOperation,
    interfaceTemplateDeclaration: Boolean(
      operation.interface && compiler.isTemplateDeclaration(operation.interface),
    ),
  };
}
let current;
const findings = [];
const listener = rule.create({
  program,
  options: {},
  reportDiagnostic(report) {
    if (compiler.getLocationContext(program, report.target).type !== "project") return;
    const factory = rule.messages[report.messageId ?? "default"];
    const message = typeof factory === "string" ? factory : factory(report.format);
    const [operation] = http.getHttpOperation(program, current);
    assert.equal(operation.verb, "post");
    const sourceChain = [];
    const seen = new Set();
    for (let source = current; source && !seen.has(source); source = source.sourceOperation) {
      seen.add(source);
      sourceChain.push({
        operation: qualified(source),
        source: location(source),
        ...classification(source),
      });
    }
    findings.push({
      rule: ruleId, message, ...location(report.target),
      operation: qualified(current),
      operationSource: location(current),
      operationSourceExcerpt: excerpt(current),
      operationNamespace: current.namespace && compiler.getNamespaceFullName(current.namespace),
      interfaceNamespace: current.interface?.namespace && compiler.getNamespaceFullName(current.interface.namespace),
      ...classification(current),
      sourceChain,
      httpPath: operation.path,
      pathParameters: operation.parameters.properties.filter((p) => p.kind === "path").map((p) => ({
        httpName: p.options.name, authoredPropertyName: p.property.name, ...location(p.property),
      })),
      verb: operation.verb,
      queryName: report.format.name,
      authoredPropertyName: report.target.name,
      sourceExcerpt: excerpt(report.target),
    });
  },
});
assert.equal(typeof listener.operation, "function");
compiler.navigateProgram(program, {
  operation(operation) {
    current = operation;
    listener.operation(operation);
  },
});
assert.deepEqual(
  multiset(findings), multiset([...observed.rawDiagnostics, ...observed.suppressedDiagnostics]),
);
const result = {
  schemaVersion: 1,
  status: "success",
  project: request.project.sourcePath,
  apiVersion: request.project.apiVersion,
  purpose: "Correspondence metadata only; no Swagger regeneration or replacement coverage",
  method: "Same configured flags and installed rule listener, same compiler project-target filter, exact post/pre-suppression multisets reconciled to completed native receipt.",
  requestSha256: createHash("sha256").update(fs.readFileSync(requestFile)).digest("hex"),
  observedSha256: createHash("sha256").update(fs.readFileSync(observedFile)).digest("hex"),
  helperSha256: createHash("sha256").update(fs.readFileSync(import.meta.filename)).digest("hex"),
  packages,
  runtimeFiles,
  services: compiler.listServices(program).map((service) => ({
    namespace: compiler.getNamespaceFullName(service.type), source: location(service.type),
  })),
  configuredCount: configured.length,
  preSuppressionCount: findings.length,
  capturedSuppressedCount: observed.suppressedDiagnostics.length,
  findings,
};
fs.mkdirSync(path.dirname(outputFile), { recursive: true });
fs.writeFileSync(outputFile, JSON.stringify(result, null, 2) + "\n", "utf8");
console.log(JSON.stringify({ status: result.status, project: result.project, findings: findings.length }));
