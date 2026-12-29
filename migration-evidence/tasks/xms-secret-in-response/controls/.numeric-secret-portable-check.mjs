import assert from "node:assert/strict";
import { createHash, randomUUID } from "node:crypto";
import { copyFile, mkdir, readFile, rename, writeFile } from "node:fs/promises";
import path from "node:path";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";

const controls = process.argv[2] ? path.resolve(process.argv[2]) : path.dirname(fileURLToPath(import.meta.url));
const isolated = path.resolve(".numeric-secret-portable-validation", randomUUID(),
  "migration-evidence", "tasks", "xms-secret-in-response", "controls");
await mkdir(path.join(isolated, "fixtures"), { recursive: true });
const names = [".numeric-secret-branch-controls.mjs", ".numeric-secret-branch-controls.test.mjs",
  ".numeric-secret-fixture-reader.mjs", "fixtures\\secret-branch-fixture.json"];
const hashes = {};
for (const name of names) {
  const from = path.join(controls, name), to = path.join(isolated, name);
  await copyFile(from, to);
  hashes[name] = createHash("sha256").update(await readFile(to)).digest("hex");
}
const source = await readFile(path.join(isolated, ".numeric-secret-branch-controls.test.mjs"), "utf8");
assert.doesNotMatch(source, /session-state|root-wire-identity|saved-smoke-matchers|full-indices/);
const env = { ...process.env, NUMERIC_CAPTURE_ROOT: path.join(isolated, "absent-capture"),
  NUMERIC_SECRET_ROOT: path.join(isolated, "absent-numeric-analysis") };
const run = () => spawnSync(process.execPath, ["--test", ".numeric-secret-branch-controls.test.mjs"],
  { cwd: isolated, env, encoding: "utf8" });
const healthy = run();
assert.equal(healthy.status, 0, healthy.stdout + healthy.stderr);
assert.match(healthy.stdout, /(?:pass 7|tests 7)/);
const fixture = path.join(isolated, "fixtures", "secret-branch-fixture.json");
await rename(fixture, fixture + ".saved");
const missing = run();
assert.notEqual(missing.status, 0);
assert.match(missing.stdout + missing.stderr, /ENOENT/);
await rename(fixture + ".saved", fixture);
const bytes = await readFile(fixture);
await writeFile(fixture, Buffer.concat([bytes, Buffer.from(" ")]));
const tampered = run();
assert.notEqual(tampered.status, 0);
assert.match(tampered.stdout + tampered.stderr, /Secret branch fixture SHA256 mismatch/);
await writeFile(fixture, bytes);
const restored = run();
assert.equal(restored.status, 0, restored.stdout + restored.stderr);
const receipt = { schemaVersion: 1, status: "passed", isolatedPublishedShape: isolated,
  onlyCopiedFiles: names, fileSha256: hashes, machineCaptureAndNumericAnalysisRoots: "absent; no runtime dependency",
  fixtureIntegrity: "Pinned SHA256 checked before parsing; missing/tampered fixtures hard-fail, never skip",
  healthy: { exitCode: healthy.status, passed: 7 }, missing: { exitCode: missing.status, reason: "ENOENT" },
  tampered: { exitCode: tampered.status, reason: "SHA256 mismatch" },
  restored: { exitCode: restored.status, passed: 7 },
  newSemanticCapture: false, corpus: false, productionChanges: false };
await writeFile(path.join(controls, "portable-replay-receipt.json"), JSON.stringify(receipt, null, 2) + "\n");
console.log(JSON.stringify(receipt));
