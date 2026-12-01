import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";

const input = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
const file = path.join(input.toolingRepo, "packages", "typespec-lintdiff", "test", "harness",
  "native-coverage-worker.mjs");
let source = fs.readFileSync(file, "utf8");
const before = "  const program = await compile(NodeHost, mainPath, {";
assert.equal(source.split(before).length, 2);
source = source.replace(before, `
  const registeredDefinition = arm.$linter.rules.find((rule) => rule.name === "arm-resource-patch");
  if (!registeredDefinition || !targetOnly || scope !== "source") throw new Error("Unexpected registered probe input");
  const originalCreate = registeredDefinition.create;
  const registeredCaptures = [];
  let factoryCalls = 0;
  registeredDefinition.create = function(context) {
    factoryCalls++;
    return originalCreate({
      ...context,
      reportDiagnostic(diagnostic) {
        const messageId = diagnostic.messageId ?? "default";
        const template = registeredDefinition.messages[messageId];
        registeredCaptures.push({
          messageId, message: typeof template === "string" ? template : template(diagnostic.format),
          target: diagnostic.target,
        });
        return context.reportDiagnostic(diagnostic);
      },
    });
  };
${before}`);
const after = '  if (scope === "source") {\n    return {';
assert.equal(source.split(after).length, 2);
source = source.replace(after, `  if (scope === "source") {
    registeredDefinition.create = originalCreate;
    if (factoryCalls !== 1) throw new Error("Expected one actual registered linter factory invocation");
    const remaining = rawDiagnostics.map((diagnostic) => ({ diagnostic, matched: false }));
    const captures = registeredCaptures.map(({ target, ...diagnostic }) => {
      const current = { ...diagnostic, ...location(target) };
      const match = remaining.find((entry) => !entry.matched &&
        entry.diagnostic.message === current.message &&
        entry.diagnostic.sourceFile === current.sourceFile &&
        entry.diagnostic.line === current.line && entry.diagnostic.column === current.column);
      if (match) match.matched = true;
      return { ...current, compilerSuppressed: match === undefined };
    });
    if (remaining.some((entry) => !entry.matched)) throw new Error("Registered callback capture missed configured diagnostics");
    const armPackage = packages.find((item) => item.name === "@azure-tools/typespec-azure-resource-manager");
    const ruleFile = path.join(path.dirname(armPackage.entrypoint), "rules", "arm-resource-patch.js");
    fs.writeFileSync(input.registeredCaptureOutput, JSON.stringify({
      project: project.sourcePath, candidate: input.candidateCommit,
      compilerFactoryCalls: factoryCalls,
      registration: "Public exported $linter rule definition; wrap reportDiagnostic before actual compiler/linter execution. No direct create/navigate replay or production-file change.",
      ruleModuleSha256: createHash("sha256").update(fs.readFileSync(ruleFile)).digest("hex"),
      rawDiagnostics, captures,
      boundary: "Actual registered target-only source compile; original callback receives every unchanged diagnostic. Captured minus configured multiset identifies compiler-suppressed occurrences. Only these two inspected projects, not an exhaustive corpus suppression total.",
    }, null, 2) + "\\n");
    return {`);
await import(`data:text/javascript;base64,${Buffer.from(source).toString("base64")}`);
