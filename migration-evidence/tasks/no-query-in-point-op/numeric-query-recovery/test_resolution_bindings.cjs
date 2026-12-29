const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const { createHash } = require("node:crypto");
const { pathToFileURL } = require("node:url");
const test = require("node:test");

const fixturePath = process.env.QUERY_RUNTIME_BINDING_FIXTURE ||
  path.join(__dirname, "runtime-binding-fixture.json");
const fixtureBytes = fs.readFileSync(fixturePath);
assert.equal(
  createHash("sha256").update(fixtureBytes).digest("hex"),
  "d65a8044c431842767ecaedbf381788115d7c10dba4376669a8efdb777c4c39f",
  "Missing, changed or incorrect retained runtime-binding fixture",
);
const fixture = JSON.parse(fixtureBytes);
assert.equal(fixture.kind, "retained-original-runtime-binding-data");
assert.equal(fixture.packages.length, 15);
assert.equal(new Set(fixture.packages.map((item) => item.name)).size, 15);
assert.equal(fixture.sourceBindings.length, 65);
assert.equal(fixture.recordedLiveValidation.status, "passed-at-original-capture");
assert.equal(fixture.recordedLiveValidation.executedByPortableGuards, false);

const owned = fs.mkdtempSync(path.join(process.cwd(), ".qb-"));
test.after(() => fs.rmSync(owned, { recursive: true, force: true }));
const specsRoot = path.join(owned, "s");
fs.mkdirSync(specsRoot);
fs.writeFileSync(path.join(specsRoot, "package.json"), '{"private":true}\n');
const packages = fixture.packages.map((record) => {
  const originalStoreRoot = path.join(owned, "p", "node_modules", record.name);
  const alias = path.join(specsRoot, "node_modules", record.name);
  fs.mkdirSync(originalStoreRoot, { recursive: true });
  fs.mkdirSync(path.dirname(alias), { recursive: true });
  fs.writeFileSync(path.join(originalStoreRoot, "package.json"), JSON.stringify({
    name: record.name, version: record.version, type: "module",
    exports: { ".": "./index.mjs" },
  }));
  const entrypoint = path.join(originalStoreRoot, "index.mjs");
  fs.writeFileSync(entrypoint, `export const syntheticIdentity = ${JSON.stringify("synthetic:" + record.name)};\n`);
  fs.symlinkSync(originalStoreRoot, alias, "junction");
  return { ...record, originalStoreRoot, alias, entrypoint };
});
const runtime = { specsRoot, packages };
const find = (name) => packages.find((item) => item.name === name);
const ready = import(pathToFileURL(path.join(__dirname, "resolution_bindings.mjs")).href)
  .then(({ installPackageBindings }) => installPackageBindings(runtime));

test("portable guard: innermost package boundary wins", async () => {
  const binding = await ready;
  const nested = path.join(find("@azure-tools/typespec-autorest").originalStoreRoot,
    "node_modules", "@azure-tools", "typespec-azure-examples", "package.json");
  assert.equal(binding.canonical(nested),
    path.join(find("@azure-tools/typespec-azure-examples").originalStoreRoot, "package.json"));
});

test("portable guard: divergent peer copies bind to one canonical package", async () => {
  const binding = await ready;
  for (const name of ["@typespec/versioning", "@typespec/http"]) {
    const divergent = path.join(owned, "divergent", "node_modules", name, "index.mjs");
    fs.mkdirSync(path.dirname(divergent), { recursive: true });
    fs.writeFileSync(divergent, "export const syntheticIdentity = 'divergent';\n");
    assert.notEqual(divergent, find(name).entrypoint);
    assert.equal(binding.canonical(divergent), find(name).entrypoint);
  }
});

test("portable guard: missing-file probes preserve ENOENT", async () => {
  const binding = await ready;
  const host = binding.host({ stat: (file) => fs.promises.stat(file) });
  await assert.rejects(
    host.stat(path.join(find("@typespec/versioning").alias, "not-present.tsp")),
    { code: "ENOENT" },
  );
});

test("portable guard: retained source data and synthetic JS share canonical identities", async () => {
  await ready;
  for (const item of fixture.sourceBindings) {
    assert.equal(item.version, find(item.name).version);
    assert.match(item.sourceSha256, /^[a-f0-9]{64}$/);
  }
  const actual = await import("@typespec/versioning");
  const expected = await import(pathToFileURL(find("@typespec/versioning").entrypoint).href);
  assert.equal(actual.syntheticIdentity, "synthetic:@typespec/versioning");
  assert.equal(actual.syntheticIdentity, expected.syntheticIdentity);
  assert.equal(actual, expected);
});
