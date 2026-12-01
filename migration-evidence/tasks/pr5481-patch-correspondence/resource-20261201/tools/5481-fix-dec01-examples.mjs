import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import fs from "node:fs";
import { createRequire } from "node:module";
import path from "node:path";
import { pathToFileURL } from "node:url";

const repo = String.raw`<candidate>`;
const require = createRequire(path.join(
  repo, "packages", "typespec-azure-resource-manager", "package.json",
));
const website = createRequire(path.join(repo, "website", "package.json"));
const markdown = createRequire(website.resolve("@astrojs/markdown-remark"));
const { unified } = await import(pathToFileURL(markdown.resolve("unified")));
const { default: remarkParse } = await import(pathToFileURL(markdown.resolve("remark-parse")));
const { toString } = await import(pathToFileURL(markdown.resolve("mdast-util-to-string")));
const { getSourceLocation } =
  await import(pathToFileURL(require.resolve("@typespec/compiler")));
const { UnwrappedTester } = await import(pathToFileURL(path.join(
  repo, "packages", "typespec-azure-resource-manager", "test", "tester.ts",
)));
const document = path.join(
  repo, "packages", "typespec-azure-resource-manager", "src", "rules", "arm-resource-patch.md",
);
const bytes = fs.readFileSync(document);
const ast = unified().use(remarkParse).parse(bytes.toString("utf8"));
function example(heading) {
  const headings = ast.children.filter(
    (node) => node.type === "heading" && node.depth === 2 && toString(node) === heading,
  );
  assert.equal(headings.length, 1, `Unique semantic section: ${heading}`);
  const start = ast.children.indexOf(headings[0]) + 1;
  const nodes = [];
  for (const node of ast.children.slice(start)) {
    if (node.type === "heading" && node.depth <= 2) break;
    if (node.type === "code" && node.lang === "tsp") nodes.push(node);
  }
  assert.equal(nodes.length, 1, `One TypeSpec example in ${heading}`);
  return nodes[0].value;
}
const setup = `import "@typespec/http";
import "@azure-tools/typespec-azure-resource-manager";
using TypeSpec.Http;
using Azure.ResourceManager;
@service
@armProviderNamespace
namespace Contoso.Widgets;
`;
const rule = "@azure-tools/typespec-azure-resource-manager/arm-resource-patch";
const resource = example("Example resource");
const results = [];
for (const [heading, expected] of [["❌ Incorrect", 1], ["✅ Correct", 0]]) {
  const snippet = example(heading);
  const source = `${setup}\n${resource}\n${snippet}\n`;
  const tester = await UnwrappedTester.createInstance();
  const [, diagnostics] = await tester.compileAndDiagnose(source, {
    compilerOptions: { linterRuleSet: { enable: { [rule]: true } } },
  });
  assert.deepEqual(diagnostics.filter((item) => item.severity === "error"), []);
  const findings = diagnostics.filter((item) => item.code === rule);
  assert.equal(findings.length, expected, JSON.stringify(diagnostics.map(
    ({ code, message }) => ({ code, message }),
  )));
  const recorded = findings.map((diagnostic) => {
    assert.equal(diagnostic.message,
      "The property 'extra' in the PATCH body must be an updatable property of resource 'Widget'.");
    assert.equal(diagnostic.target.kind, "ModelProperty");
    assert.equal(diagnostic.target.name, "extra");
    const location = getSourceLocation(diagnostic.target);
    assert.equal(location.file.text, source);
    assert.equal(source.slice(location.pos, location.end), "extra?: string");
    return {
      code: diagnostic.code, message: diagnostic.message,
      pos: location.pos, end: location.end,
      authoredTarget: source.slice(location.pos, location.end),
    };
  });
  results.push({
    heading, snippet, source, diagnostics: recorded,
    compilerErrors: 0,
    ambientDiagnostics: diagnostics.filter((item) => item.code !== rule)
      .map(({ code, message, severity }) => ({ code, message, severity })),
  });
  console.log(`${heading}: ${findings.length} intended diagnostics; no compiler errors`);
}
const receipt = {
  document, sha256: createHash("sha256").update(bytes).digest("hex"),
  validatedAt: new Date().toISOString(),
  command: "mise exec -- node <session-files>\\5481-fix-dec01-examples.mjs",
  infrastructure: "Existing website unified/remark parser and package UnwrappedTester",
  audience: "ARM resource authors",
  templates: ["ArmCustomPatchSync<Widget, PatchModel = ...>"],
  setup, sharedResource: resource, registeredRule: rule, results,
  limitation: "One-time actual-document execution, not continuous documentation testing.",
};
fs.writeFileSync(path.join(import.meta.dirname, "5481-fix-dec01-examples.json"),
  JSON.stringify(receipt, null, 2) + "\n");
