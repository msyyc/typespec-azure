import assert from "node:assert/strict";

export function sharedEnvelopeFailure(originalNames, sourceNames) {
  const required = ["value", "nextLink"];
  const missing = required.filter((name) => !originalNames.includes(name) && !sourceNames.includes(name));
  const extras = originalNames.filter((name) => !required.includes(name) && sourceNames.includes(name));
  return { missing, extras, sameCheckFailure: missing.length > 0 || extras.length > 0 };
}

export function consumes(edge, token) {
  return edge.kind === "property" && token?.kind === "property" && edge.jsonName === token.name ||
    edge.kind === "array-item" && token?.kind === "array-item" ||
    edge.kind === "indexer-value" && token?.kind === "indexer-value";
}

export function missingPageableWitness(operation, evidence) {
  return operation && !Object.hasOwn(operation, "x-ms-pageable") &&
    evidence.list === true && evidence.collection === true &&
    evidence.paging?.probeStatus === "metadata-returned" &&
    evidence.paging.metadata?.pageItems != null &&
    evidence.paging.metadata.nextLink === null &&
    evidence.models.some((model) => model.properties.some((p) => p.jsonName === "value") &&
      !model.properties.some((p) => p.jsonName === "nextLink"));
}

export function sourceDocumentScope(record, document) {
  return record.project === document.project && record.apiVersion === document.apiVersion;
}

export function pricingReferenceOwner(foreign, owner) {
  assert.equal(foreign.useRef, "./pricings.json#/definitions/PricingProperties");
  assert.equal(foreign.ruleScope, "response-200-envelope-and-literal-pageability");
  assert.equal(foreign.apiVersion, owner.apiVersion);
  assert.equal(foreign.route, owner.route);
  assert.equal(foreign.method, owner.method);
  assert.equal(foreign.method, "get");
  assert.deepEqual(foreign.operation.responses["200"], owner.operation.responses["200"]);
  assert.equal(Object.hasOwn(foreign.operation, "x-ms-pageable"), false);
  assert.equal(Object.hasOwn(owner.operation, "x-ms-pageable"), false);
  assert.deepEqual(foreign.definitions.PricingList, owner.definitions.PricingList);
  assert.deepEqual(foreign.definitions.PricingProperties, owner.definitions.PricingProperties);
  assert.equal(owner.sourceDeclaration, "Pricing.tsp:Pricings.list");
  assert.equal(owner.selectedSourceOperationId, owner.sourceOperationId);
  assert.equal(owner.metadataApiVersion, owner.apiVersion);
  assert.equal(owner.sourcePath, foreign.route);
  assert.equal(owner.sourceVerb, foreign.method);
  assert.equal(owner.sourceWarningObserved, true);
  return owner.project;
}
