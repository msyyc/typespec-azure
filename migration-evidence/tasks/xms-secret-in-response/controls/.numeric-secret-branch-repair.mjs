import assert from "node:assert/strict";
import { readFile, writeFile } from "node:fs/promises";
import path from "node:path";
import { pathToFileURL } from "node:url";
import { sameConcreteDeclaration, receiverCompatible, sameReadContext } from "./.numeric-secret-branch-controls.mjs";
import { consumes } from "./.numeric-payload-final-controls.mjs";

const files = "C:\\Users\\yuchaoyan\\.copilot\\session-state\\5d4f6e1c-88a6-4845-8225-b8ad4fc4ef14\\files";
const out = path.join(files, "numeric-coverage-resolution", "authors", "payload");
const base = path.join(out, "drafts", "xms-secret-in-response", "migration-evidence", "tasks", "xms-secret-in-response");
const old = path.join(files, "unassessed-resolution", "authors", "b");
const baseline = "C:\\dev\\worktrees\\evidence-template-traversal-6438\\.lintdiff-local\\shared-inputs\\swagger-arm-20261117-6eeeaa99\\dataset";
const read = async (p) => JSON.parse(await readFile(p, "utf8"));
const { openIndexedSmoke } = await import(pathToFileURL(path.join(old, "saved-smoke-matchers.mjs")));
const numeric = await read(path.join(base, "numeric-coverage.json"));
const inventory = (await read(path.join(old, "full-inventory.json")));
const projects = (await read(path.join(out, "analysis", "root-wire-identity.json"))).projectRows;
const originalIdentityInput = new Map(projects.flatMap((p) => p.assessed ?? [])
  .filter((r) => r.rule === "XMSSecretInResponse")
  .map((r) => [JSON.stringify([r.project, r.pointer]), r]));
for (const record of numeric.originalRecords) {
  const original = originalIdentityInput.get(JSON.stringify([record.project, record.pointer]));
  assert.ok(original);
  record.matches = [...original.matches];
  record.witnesses = original.witnesses;
}
const docs = new Map();
async function doc(file) {
  if (!docs.has(file)) docs.set(file, await read(path.join(baseline, file)));
  return docs.get(file);
}
async function resolve(file, schema, name = null, seen = new Set()) {
  while (schema?.$ref) {
    const [relative, fragment] = schema.$ref.split("#");
    file = relative ? path.posix.normalize(path.posix.join(path.posix.dirname(file), relative)) : file;
    const key = file + "#" + fragment;
    if (seen.has(key)) break;
    seen.add(key);
    const tokens = (fragment ?? "").replace(/^\//, "").split("/").filter(Boolean).map((p) => p.replace(/~1/g, "/").replace(/~0/g, "~"));
    name = tokens[0] === "definitions" ? tokens[1] : name;
    schema = await doc(file);
    for (const t of tokens) schema = schema?.[t];
  }
  return { file, schema, name };
}
async function properties(file, schema, name, seen = new Set()) {
  const actual = await resolve(file, schema, name);
  if (!actual.schema || seen.has(actual.schema)) return new Map();
  seen.add(actual.schema);
  const result = new Map(Object.entries(actual.schema.properties ?? {}).map(([property, value]) =>
    [property, { ...actual, property, value }]));
  for (const parent of actual.schema.allOf ?? []) {
    for (const [key, value] of await properties(actual.file, parent, actual.name, seen)) if (!result.has(key)) result.set(key, value);
  }
  return result;
}
async function receiver(record) {
  let file = record.actualSwaggerFile ?? record.swaggerFile;
  let schema = await doc(file), name = null, found = null;
  for (let i = 0; i < record.pointer.length; i++) {
    const actual = await resolve(file, schema, name);
    file = actual.file; schema = actual.schema; name = actual.name;
    const token = record.pointer[i];
    if (token === "definitions") { schema = schema?.definitions; name = record.pointer[i + 1]; }
    else if (token === "properties") {
      const map = await properties(file, schema, name);
      found = map.get(record.pointer[++i]);
      if (!found) return null;
      file = found.file; name = found.name; schema = found.value;
    } else schema = schema?.[token];
    if (!schema) return null;
  }
  return found;
}

const accepted = [], rejected = [], pending = [], candidateFacts = [];
const cacheRecords = new Map();
for (const project of projects) {
  const records = numeric.originalRecords.filter((r) => r.project === project.project && r.independentOriginalValidity === "valid");
  if (!records.length) continue;
  const index = await read(path.join(old, "full-indices", project.index + ".json"));
  const store = await openIndexedSmoke(index);
  const nodes = new Map();
  const type = async (id) => {
    if (!nodes.has(id)) nodes.set(id, await store.row("types", id));
    return nodes.get(id);
  };
  const wireCache = new Map();
  async function leaves(operation, status, tokens) {
    const normalized = tokens.map((t) => typeof t === "string" ? { kind: "property", name: t } : t);
    const key = JSON.stringify([operation.typeId, status, normalized]);
    if (wireCache.has(key)) return wireCache.get(key);
    const result = [];
    for (const body of store.bodyRoots(operation).filter((r) => r.role === "response")) {
      const codes = (await store.row("responses", body.responseId)).statusCodes;
      if (codes !== status && !(typeof codes === "object" && codes.start <= status && codes.end >= status)) continue;
      const root = await store.row("roots", body.reference.payloadId);
      const queue = [{ nodeId: root.nodeId, offset: 0, branches: [] }], seen = new Set();
      for (let cursor = 0; cursor < queue.length; cursor++) {
        const current = queue[cursor], state = current.nodeId + ":" + current.offset;
        if (current.nodeId == null || seen.has(state)) continue;
        seen.add(state);
        const node = await store.row("payloadNodes", current.nodeId);
        for (const edgeId of node.edgeIds) {
          const edge = await store.row("payloadEdges", edgeId);
          if (!edge.traversable || edge.to == null) continue;
          const epsilon = ["union-variant", "advertised-discriminator-subtype"].includes(edge.kind);
          const consume = consumes(edge, normalized[current.offset]);
          if (!epsilon && !consume) continue;
          const offset = current.offset + (consume ? 1 : 0);
          const branchType = epsilon ? await type(edge.toTypeId) : null;
          const branches = epsilon ? [...current.branches, { edgeId, kind: edge.kind, typeId: edge.toTypeId,
            typeName: branchType.typeName, source: branchType.source, discriminator: branchType.discriminator }] : current.branches;
          if (offset === normalized.length && consume && edge.kind === "property") result.push({ edge, branches, rootId: body.reference.payloadId });
          queue.push({ nodeId: edge.to, offset, branches });
        }
      }
    }
    wireCache.set(key, result);
    return result;
  }
  async function ancestry(id) {
    const result = [], seen = new Set();
    while (id != null && !seen.has(id)) { seen.add(id); result.push(id); id = (await type(id)).sourcePropertyId; }
    return result;
  }
  try {
    for (const record of records) {
      const recordKey = JSON.stringify([record.project, record.pointer]);
      if (cacheRecords.has(recordKey)) {
        const prior = cacheRecords.get(recordKey);
        record.matches = prior.matches; record.witnesses = prior.witnesses;
        record.concreteReceiver = prior.concreteReceiver; record.status = prior.status;
        continue;
      }
      const original = await receiver(record);
      if (!original) {
        pending.push({ project: record.project, pointer: record.pointer, missingFields: ["actual resolved original declaring schema/ref for this exact pointer"] });
        record.matches = []; record.status = "pending-original-declaring-schema-resolution";
        cacheRecords.set(recordKey, record);
        continue;
      }
      record.concreteReceiver = { file: original.file, name: original.name, property: original.property, schema: original.schema, value: original.value };
      const previous = record.matches;
      const newWitnesses = [], newMatches = new Set();
      const bindingCandidates = new Map();
      const seenWitnesses = new Set();
      for (const witness of record.witnesses) {
        const sourceOp = index.operations.find((o) => o.typeId === witness.sourceOperationId);
        const selectedOp = index.selected.find((o) => o.typeId === witness.selectedOperationId);
        if (!sameReadContext({ ...record, role: witness.role }, sourceOp, selectedOp, index.metadata)) continue;
        const tokens = witness.wirePath;
        if (!tokens || witness.role === "request") continue;
        const sig = JSON.stringify([sourceOp.typeId, selectedOp.typeId, witness.status, tokens]);
        if (seenWitnesses.has(sig)) continue;
        seenWitnesses.add(sig);
        const sourceLeaves = await leaves(sourceOp, witness.status, tokens);
        const selectedLeaves = await leaves(selectedOp, witness.status, tokens);
        for (const leaf of sourceLeaves) {
          const property = await type(leaf.edge.propertyId), model = await type(property.modelId);
          const modelProperties = await Promise.all(model.inheritedPropertyIds.map(type));
          const oldEvents = index.events.filter((e) => previous.includes(e.id) && e.targetType === property.id);
          if (model.name === original.name || oldEvents.length) bindingCandidates.set(property.id, {
            property, model, modelProperties: modelProperties.map((p) => ({ id: p.id, name: p.name, jsonName: p.jsonName })),
            events: oldEvents.map((e) => e.id), sourceRootId: leaf.rootId, sourceBranches: leaf.branches });
          if (!receiverCompatible(record.concreteReceiver, model, property, modelProperties)) continue;
          const ids = await ancestry(property.id);
          const selected = [];
          for (const selectedLeaf of selectedLeaves) {
            const selectedProperty = await type(selectedLeaf.edge.propertyId), selectedModel = await type(selectedProperty.modelId);
            if (sameConcreteDeclaration(property, model, selectedProperty, selectedModel)) selected.push({ ...selectedLeaf, property: selectedProperty, model: selectedModel });
          }
          if (!selected.length) continue;
          const events = index.events.filter((e) => e.rule.endsWith("/secret-prop") && ids.includes(e.targetType));
          const fact = { project: record.project, pointer: record.pointer, apiVersion: record.apiVersion,
            originalReceiver: original.name, sourceProperty: property, sourceModel: model,
            sourceValueType: await type(property.typeId), originalSchema: original.schema, originalValue: original.value,
            sourceOperationId: sourceOp.typeId, selectedOperationId: selectedOp.typeId, status: witness.status,
            sourceRootId: leaf.rootId, sourceBranches: leaf.branches,
            selectedProperty: selected[0].property, selectedModel: selected[0].model,
            selectedRootId: selected[0].rootId, selectedBranches: selected[0].branches,
            sourcePropertyIds: ids, events: events.map((e) => e.id) };
          candidateFacts.push(fact);
          for (const e of events) newMatches.add(e.id);
          newWitnesses.push({ ...witness, sourceOwnerProject: record.project,
            sourcePropertyIds: ids, selectedPropertyId: selected[0].property.id,
            originalConcreteReceiver: original.name, sourceReceivingModelId: model.id,
            selectedReceivingModelId: selected[0].model.id, propertyAstNodeId: property.source.astNodeId,
            modelAstNodeId: model.source.astNodeId, sourceRootId: leaf.rootId,
            selectedRootId: selected[0].rootId, sourceBranches: leaf.branches, selectedBranches: selected[0].branches,
            matchingEvents: events.map((e) => e.id), concreteBranchIdentityVerified: true });
        }
      }
      const removed = previous.filter((e) => !newMatches.has(e));
      rejected.push({ project: record.project, pointer: record.pointer, removedEvents: removed });
      record.matches = [...newMatches]; record.witnesses = newWitnesses;
      record.status = newMatches.size ? "matched-concrete-declaring-source-property-and-selected-Read-root" :
        newWitnesses.length ? "concrete-source-predicate-or-annotation-gap" : "pending-concrete-original-source-receiver-binding";
      if (newMatches.size) accepted.push({ project: record.project, pointer: record.pointer, matches: record.matches });
      else if (!newWitnesses.length) pending.push({ project: record.project, pointer: record.pointer,
        originalReceiver: original.name, previousMatches: previous,
        originalSchema: original.schema, originalValue: original.value, bindingCandidates: [...bindingCandidates.values()],
        missingFields: ["concrete source receiving-model/property and matching selected Read-payload root for the resolved original schema"] });
      cacheRecords.set(recordKey, record);
    }
  } finally { await store.close(); }
}
const matched = new Set(numeric.originalRecords.filter((r) => r.matches.length).map((r) => JSON.stringify([r.project, r.pointer]))).size;
const summary = { schemaVersion: 1, originalDenominator: 417, matchedOriginalGroups: matched,
  originalClaimedUniqueEdges: [...originalIdentityInput.values()].reduce((n, r) => n + r.matches.length, 0),
  originalIdentityInput: "analysis/root-wire-identity.json:projectRows[].assessed (Secret-only frozen records)",
  accepted, rejected, pending, candidateFacts };
await writeFile(path.join(out, "analysis", "secret-concrete-branch-repair.json"), JSON.stringify(summary, null, 2) + "\n");
await writeFile(path.join(out, "analysis", "secret-concrete-numeric.json"), JSON.stringify(numeric, null, 2) + "\n");
console.log(JSON.stringify({ matched, denominator: 417, pending: pending.length,
  removedEvents: rejected.reduce((n, r) => n + r.removedEvents.length, 0), candidateFacts: candidateFacts.length }));
