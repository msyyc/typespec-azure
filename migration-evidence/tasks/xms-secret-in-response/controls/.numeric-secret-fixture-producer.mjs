import { createHash } from "node:crypto";
import { mkdir, readFile, writeFile } from "node:fs/promises";
import path from "node:path";
import { pathToFileURL } from "node:url";

const files = "C:\\Users\\yuchaoyan\\.copilot\\session-state\\5d4f6e1c-88a6-4845-8225-b8ad4fc4ef14\\files";
const out = path.join(files, "numeric-coverage-resolution", "authors", "payload");
const base = path.join(out, "drafts", "xms-secret-in-response", "migration-evidence", "tasks", "xms-secret-in-response");
const old = path.join(files, "unassessed-resolution", "authors", "b");
const hash = (bytes) => createHash("sha256").update(bytes).digest("hex");
const read = async (file) => JSON.parse(await readFile(file, "utf8"));
const proofFile = path.join(base, "secret-concrete-branch-repair.json");
const proofBytes = await readFile(proofFile);
const proof = JSON.parse(proofBytes);
const inventory = await read(path.join(old, "full-inventory.json"));
const { openIndexedSmoke } = await import(pathToFileURL(path.join(old, "saved-smoke-matchers.mjs")));
const receiverNames = ["AmazonMWSLinkedServiceTypeProperties", "TelephonyChannelProperties",
  "DataBoxHeavyJobDetails", "DataBoxJobDetails", "applianceGetTelemetryConfigResult"];
const candidateFacts = [];
const captureIndexHashes = {};
let amazonSibling, telephonySibling, sourceIndex;
for (const name of receiverNames) {
  const fact = structuredClone(proof.candidateFacts.find((f) => f.originalReceiver === name));
  const project = inventory.projects.find((p) => p.project === fact.project);
  const indexFile = path.join(old, "full-indices", project.index + ".json");
  const indexBytes = await readFile(indexFile), index = JSON.parse(indexBytes);
  captureIndexHashes[project.index] = hash(indexBytes);
  const store = await openIndexedSmoke(index);
  try {
    fact.actualSourceModelProperties = await Promise.all(fact.sourceModel.inheritedPropertyIds.map((id) => store.row("types", id)));
    candidateFacts.push(fact);
    if (name === "AmazonMWSLinkedServiceTypeProperties") {
      const property = await store.row("types", 3397), model = await store.row("types", property.modelId);
      amazonSibling = { property, model, properties: await Promise.all(model.inheritedPropertyIds.map((id) => store.row("types", id))) };
      const source = index.operations.find((o) => o.typeId === fact.sourceOperationId);
      const selected = index.selected.find((o) => o.typeId === fact.selectedOperationId);
      const wrong = index.selected.find((o) => o.sourceType !== source.typeId);
      sourceIndex = { metadata: { project: index.metadata.project, apiVersion: index.metadata.apiVersion },
        operations: [{ typeId: source.typeId, name: source.name, sourceFile: source.sourceFile, httpPath: source.http.path, httpVerb: source.http.verb }],
        selected: [selected, wrong].map((o) => ({ typeId: o.typeId, sourceType: o.sourceType, mapping: o.mapping })) };
    }
    if (name === "TelephonyChannelProperties") {
      const property = await store.row("types", 2759), model = await store.row("types", property.modelId);
      telephonySibling = { property, model, properties: await Promise.all(model.inheritedPropertyIds.map((id) => store.row("types", id))),
        type: await store.row("types", property.typeId) };
    }
  } finally {
    await store.close();
  }
}
const fixture = { schemaVersion: 1, provenance: {
  source: "216ccf8e69c96faa956791399edc4fe648bd70d9", core: "c2b1bf62972de761df5aefe4337d611dc5e25c34",
  specs: "6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc", compiler: "1.18.1",
  baseline: "7eebd1aed4f40d8305c29be3ecbf6b4ee4585db2f4b3b1b4fe5c800fac7583d8",
  publishedProofRelativeToFixture: "../../secret-concrete-branch-repair.json", publishedProofSha256: hash(proofBytes),
  captureIndexSha256: captureIndexHashes, extraction: "Exact saved indexed Type rows and independently accepted original/source/selected facts; no new semantic capture",
  historicalLiveMetadataTestsReceipt: "../historical-live-metadata-tests.json:7 branch controls against saved full capture before fixture packaging"
}, candidateFacts, amazonSibling, telephonySibling, sourceIndex };
const bytes = Buffer.from(JSON.stringify(fixture, null, 2) + "\n");
await mkdir(path.join(base, "controls", "fixtures"), { recursive: true });
await writeFile(path.join(base, "controls", "fixtures", "secret-branch-fixture.json"), bytes);
const historicalReceipt = await read(path.join(out, "secret-final-validation-receipt.json"));
await writeFile(path.join(base, "controls", "historical-live-metadata-tests.json"), JSON.stringify({
  scope: "Historical tests against full saved indexed metadata; not extracted-packet portability",
  independentlyAcceptedCorrections: ["SECRET-R1", "SECRET-R2", "SECRET-R3"],
  historicalReceipt
}, null, 2) + "\n");
console.log(JSON.stringify({ sha256: hash(bytes), bytes: bytes.length, facts: candidateFacts.length,
  capturedProjectIndices: Object.keys(captureIndexHashes), sourceProofSha256: fixture.provenance.publishedProofSha256 }));
