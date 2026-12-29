import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import fs from "node:fs";
import { createRequire } from "node:module";
import path from "node:path";
import { pathToFileURL } from "node:url";

const root = path.dirname(new URL(import.meta.url).pathname.replace(/^\/(?=[A-Za-z]:)/, ""));
for (const index of [457, 469]) {
  const receiptPath = path.join(root, "isolated-metadata", "setup", `${index}.json`);
  const receipt = JSON.parse(fs.readFileSync(receiptPath, "utf8"));
  const require = createRequire(path.join(receipt.isolatedSpecsRepo, "package.json"));
  const entrypoint = require.resolve("@typespec/compiler");
  const compilerRecord = receipt.packages.find((p) => p.name === "@typespec/compiler");
  assert.equal(fs.realpathSync(entrypoint), fs.realpathSync(compilerRecord.entrypoint));
  const compiler = await import(pathToFileURL(entrypoint).href);
  let count = 0;
  for (const file of receipt.materializedFrozenFiles) {
    if (!file.originalCapturedSourceTextSha256) continue;
    const source = await compiler.NodeHost.readFile(path.join(receipt.isolatedSpecsRepo, file.path));
    assert.equal(createHash("sha256").update(source.text).digest("hex"), file.originalCapturedSourceTextSha256, file.path);
    count++;
  }
  assert.equal(count, receipt.originalCompiledSpecFiles);
  for (const pkg of receipt.packages) {
    const resolved = await compiler.resolveModule({
      realpath: fs.promises.realpath, stat: fs.promises.stat,
      readFile: (file) => fs.promises.readFile(file, "utf8"),
    }, pkg.name, { baseDir: receipt.isolatedSpecsRepo, conditions: ["import"] });
    const actual = resolved.type === "module" ? resolved.mainFile : resolved.path;
    assert.equal(fs.realpathSync(actual), fs.realpathSync(pkg.entrypoint), pkg.name);
    for (const file of pkg.closureFiles) {
      assert.equal(createHash("sha256").update(fs.readFileSync(path.join(pkg.packageRoot, file.path))).digest("hex"), file.sha256);
    }
  }
  const projectDir = path.join(receipt.isolatedSpecsRepo, receipt.project);
  const [, diagnostics] = await compiler.resolveCompilerOptions(compiler.NodeHost, {
    cwd: projectDir, entrypoint: path.join(projectDir, "main.tsp"), overrides: { emit: [] },
  });
  assert.equal(diagnostics.length, 0, JSON.stringify(diagnostics));
  receipt.pinnedNodeHostTextHashesVerified = true;
  receipt.allRealPackageEntrypointsAndClosureHashesVerified = true;
  receipt.configDiagnostics = 0;
  receipt.noCompilationInPrerequisite = true;
  fs.writeFileSync(receiptPath, JSON.stringify(receipt, null, 2) + "\n");
  console.log(JSON.stringify({ index, sourceFiles: count, packages: receipt.packages.length, status: "pinned-NodeHost-and-package-closure-passed" }));
}
