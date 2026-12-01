import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";

const [local, specs, tooling] = process.argv.slice(2).map((value) => path.resolve(value));
const root = path.join(local, "controls");
assert(!fs.existsSync(root), "Use a fresh control directory");
fs.mkdirSync(root);
fs.symlinkSync(path.join(specs, "node_modules"), path.join(root, "node_modules"), "junction");
const rule = "@azure-tools/typespec-azure-resource-manager/arm-resource-patch";
const worker = path.join(tooling, "packages", "typespec-lintdiff", "test", "harness",
  "native-coverage-worker.mjs");
const missing = "The property 'extra' in the PATCH body must be an updatable property of resource 'Widget'.";
const incompatible = "The type of PATCH property 'value' must be compatible with the resource property.";
const resource = (patch, property = "value?: string;", operation = "") => `
model Widget is TrackedResource<{ ${property} }> { ...ResourceNameParameter<Widget>; }
@armResourceOperations interface Widgets {
  update is ArmCustomPatchSync<Widget, PatchModel = {
    tags?: Record<string>; properties?: { ${patch} };
  }>;
  ${operation}
}`;
const cases = [
  { name: "resource-unknown-property", source: resource("extra?: string;"), messages: [missing] },
  { name: "compatible-resource-subset", source: resource("value?: string;"), messages: [] },
  { name: "incompatible-property-type", source: resource("value?: int32;"), messages: [incompatible] },
  { name: "explicit-reset", source: resource("value?: string | null;"), messages: [] },
  { name: "property-constraints-outside-scope",
    source: resource("value?: string;", "@maxLength(10) value?: string;"), messages: [] },
  { name: "update-only-not-create-input",
    source: resource("value?: string;", "@visibility(Lifecycle.Update) value?: string;",
      "@parameterVisibility(Lifecycle.Create) create is ArmResourceCreateOrReplaceSync<Widget>;"),
    messages: [] },
  { name: "suppressed-authored-property",
    source: resource(`#suppress "${rule}" "Intentional exception."\nextra?: string;`), messages: [] },
  { name: "empty-associated-body",
    source: `model Widget is ProxyResource<{}> { ...ResourceNameParameter<Widget>; }
      @armResourceOperations interface Widgets {
        update is ArmCustomPatchSync<Widget, PatchModel = {}>;
      }`,
    messages: ["The PATCH request body must contain at least one updatable property."] },
  { name: "unassociated-http-outside-scope",
    source: '@route("/custom") @put op replace(@body body: { value?: string }): void;' +
      '@route("/custom") @patch op update(@body body: { extra?: string }): void;', messages: [] },
  { name: "configured-disable-explicitly-overridden", source: resource("extra?: string;"),
    messages: [missing], defaults: 0 },
  { name: "arm-all-activation", source: resource("extra?: string;"), messages: [missing],
    defaults: 1, preset: "@azure-tools/typespec-azure-resource-manager/all" },
  { name: "resource-manager-activation", source: resource("extra?: string;"), messages: [missing],
    defaults: 1, preset: "@azure-tools/typespec-azure-rulesets/resource-manager" },
];
const receipts = [];
for (const test of cases) {
  const directory = path.join(root, test.name);
  fs.mkdirSync(directory);
  const source = `import "@typespec/http"; import "@typespec/versioning";
import "@azure-tools/typespec-azure-resource-manager";
using TypeSpec.Http; using TypeSpec.Rest; using Azure.ResourceManager;
@service @armProviderNamespace namespace Contoso.Widgets;
${test.source}
`;
  fs.writeFileSync(path.join(directory, "main.tsp"), source);
  fs.writeFileSync(path.join(directory, "tspconfig.yaml"), test.preset
    ? `linter:\n  extends:\n    - '${test.preset}'\n`
    : `linter:\n  disable:\n    "${rule}": "Explicit comparison opt-in."\n`);
  const input = {
    specsRepo: specs, project: { sourcePath: directory, apiVersion: "2026-01-01" },
    validatorRule: "PatchPropertiesCorrespondToPutProperties", tspRules: [rule],
    scope: "source", nativeMode: test.defaults === undefined ? "target-only" : "configured",
  };
  const inputFile = path.join(directory, "input.json"), outputFile = path.join(directory, "output.json");
  fs.writeFileSync(inputFile, JSON.stringify(input));
  const result = spawnSync(process.execPath, [worker, inputFile, outputFile], {
    encoding: "utf8", timeout: 120000, maxBuffer: 8 * 1024 * 1024,
  });
  fs.writeFileSync(path.join(directory, "worker.log"), `${result.stdout ?? ""}\n${result.stderr ?? ""}`);
  assert.ifError(result.error);
  assert.equal(result.status, 0, `${test.name}: ${result.stderr}`);
  const receipt = JSON.parse(fs.readFileSync(outputFile, "utf8"));
  assert.equal(receipt.status, "success", JSON.stringify(receipt));
  assert.deepEqual(receipt.rawDiagnostics.map((d) => d.message), test.messages, test.name);
  assert(receipt.ambientDiagnostics.every((d) => d.severity !== "error"),
    JSON.stringify(receipt.ambientDiagnostics));
  if (test.defaults !== undefined) assert.equal(receipt.defaultTargetDiagnostics.length, test.defaults);
  receipts.push({ case: test.name, source, input, receipt });
  console.log(`${test.name}: passed (${test.messages.length} findings)`);
}
fs.writeFileSync(path.join(local, "injected-controls.json"), JSON.stringify(receipts, null, 2) + "\n");
