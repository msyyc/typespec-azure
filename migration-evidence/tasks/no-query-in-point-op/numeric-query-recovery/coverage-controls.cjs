const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const { createRequire } = require("node:module");
const test = require("node:test");

const toolingRequire = createRequire(path.join(process.cwd(), "package.json"));
const ts = toolingRequire("typescript");
const root = __dirname;
function transpile(filename, dependencies) {
  const text = fs.readFileSync(path.join(root, filename), "utf8");
  const compiled = ts.transpileModule(text, {
    compilerOptions: { module: ts.ModuleKind.CommonJS, esModuleInterop: true },
  }).outputText;
  const module = { exports: {} };
  vm.runInNewContext(compiled, {
    module,
    exports: module.exports,
    require(name) {
      assert.ok(Object.hasOwn(dependencies, name), name);
      return dependencies[name];
    },
  }, { filename });
  return module.exports;
}

const utils = transpile("point-path-utils.ts", { lodash: {} });
const swagger = transpile("valid-query-parameters-for-point-operations.ts", {
  "./utils": utils,
}).validQueryParametersForPointOperations;
const diagnostics = [];
const rule = transpile("assessed-no-query-in-point-op.js", {
  "@typespec/compiler": {
    createRule: (rule) => rule,
    fileRef: { fromPackageRoot: (value) => value },
    isTemplateDeclarationOrInstance: (operation) => !!operation.unexposedTemplate,
    paramMessage: () => "",
  },
  "@typespec/http": { getHttpOperation: (_program, operation) => [operation.http] },
  "./utils.js": {
    isTemplatedInterfaceOperation: (operation) => !!operation.templateDeclarationInterface,
  },
}).noQueryInPointOpRule;
const listener = rule.create({ program: {}, reportDiagnostic: (d) => diagnostics.push(d) });
const route = "/subscriptions/{subscriptionId}/providers/Microsoft.Controls/widgets/{widgetName}";
function native(httpPath, verb, parameters, flags = {}) {
  diagnostics.length = 0;
  const properties = parameters.map((parameter) => ({
    kind: parameter.in, options: { name: parameter.name }, property: parameter,
  }));
  listener.operation({ ...flags, http: { path: httpPath, verb, parameters: { properties } } });
  return [...diagnostics];
}
function original(httpPath, verb, parameters) {
  return swagger({ [httpPath]: { [verb]: { parameters } } }, {}, { path: ["paths"] });
}

test("same selected query check on all four point verbs", () => {
  for (const verb of ["get", "put", "patch", "delete"]) {
    const parameters = [{ in: "query", name: "$expand" }];
    assert.equal(original(route, verb, parameters).length, 1, verb);
    assert.equal(native(route, verb, parameters).length, 1, verb);
  }
});

test("api-version compliant control and explicit case-policy mismatch", () => {
  assert.equal(original(route, "get", [{ in: "query", name: "api-version" }]).length, 0);
  assert.equal(native(route, "get", [{ in: "query", name: "api-version" }]).length, 0);
  assert.equal(original(route, "get", [{ in: "query", name: "API-Version" }]).length, 1);
  assert.equal(native(route, "get", [{ in: "query", name: "API-Version" }]).length, 0);
});

test("collection, providerless and POST controls do not satisfy point check", () => {
  const parameters = [{ in: "query", name: "mode" }];
  for (const target of ["/providers/Microsoft.Controls/widgets", "/widgets/{name}"]) {
    assert.equal(original(target, "get", parameters).length, 0);
    assert.equal(native(target, "get", parameters).length, 0);
  }
  assert.equal(original(route, "post", parameters).length, 0);
  assert.equal(native(route, "post", parameters).length, 0);
});

test("default-name and nested-provider point paths use final provider", () => {
  const parameters = [{ in: "query", name: "mode" }];
  for (const target of [
    "/providers/Microsoft.Controls/widgets/default",
    "/providers/Microsoft.Management/managementGroups/{group}/providers/Microsoft.Controls/widgets/{name}",
  ]) {
    assert.equal(original(target, "delete", parameters).length, 1);
    assert.equal(native(target, "delete", parameters).length, 1);
  }
});

test("same named header does not match query check and distinct queries remain distinct", () => {
  const parameters = [
    { in: "header", name: "mode" },
    { in: "query", name: "mode" },
    { in: "query", name: "otherMode" },
  ];
  assert.equal(original(route, "patch", parameters).length, 2);
  assert.equal(native(route, "patch", parameters).length, 2);
});

test("shared-property endpoint occurrences are never deduplicated by source site", () => {
  const parameters = [{ in: "query", name: "mode" }];
  const findings = [
    ...native(route, "delete", parameters),
    ...native("/second" + route, "delete", parameters),
  ];
  assert.equal(findings.length, 2);
  assert.equal(findings[0].target, findings[1].target);
});

test("exact assessed template-filter branches exclude unexposed sources", () => {
  const parameters = [{ in: "query", name: "mode" }];
  assert.equal(native(route, "get", parameters, { unexposedTemplate: true }).length, 0);
  assert.equal(native(route, "get", parameters, { templateDeclarationInterface: true }).length, 0);
  assert.equal(native(route, "get", parameters).length, 1);
});

test("null and empty original path surfaces are compliant controls", () => {
  assert.equal(swagger(null, {}, {}).length, 0);
  assert.equal(swagger({}, {}, {}).length, 0);
});
