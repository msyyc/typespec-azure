import assert from "node:assert/strict";
import test from "node:test";
import { sameConcreteDeclaration, receiverCompatible, sameReadContext, unmarkedReadSecret } from "./.numeric-secret-branch-controls.mjs";
import { loadSecretFixture } from "./.numeric-secret-fixture-reader.mjs";

const data = await loadSecretFixture();
const amazon = data.candidateFacts.find((f) => f.originalReceiver === "AmazonMWSLinkedServiceTypeProperties");
const telephony = data.candidateFacts.find((f) => f.originalReceiver === "TelephonyChannelProperties");
const { sourceIndex } = data;
const { property: siblingProperty, model: siblingModel, properties: siblingProperties } = data.amazonSibling;
const { property: directLine, model: directLineModel, properties: directLineProperties, type: directLineType } = data.telephonySibling;
const receiver = (fact) => ({ name: fact.originalReceiver, property: fact.pointer.at(-1),
  schema: fact.originalSchema, value: fact.originalValue });
const properties = (fact) => fact.actualSourceModelProperties;

test("AmazonMWS same response/path rejects actual AzureStorage sibling event7", () => {
  assert.equal(siblingProperty.jsonName, amazon.sourceProperty.jsonName);
  assert.equal(receiverCompatible(receiver(amazon), siblingModel, siblingProperty, siblingProperties), false);
  assert.equal(sameConcreteDeclaration(siblingProperty, siblingModel, amazon.selectedProperty, amazon.selectedModel), false);
  assert.equal(amazon.events.includes("@azure-tools/typespec-azure-resource-manager/secret-prop:7"), false);
});

test("AmazonMWS has concrete property3458/event68 and advertised selected/source branch", () => {
  assert.equal(receiverCompatible(receiver(amazon), amazon.sourceModel, amazon.sourceProperty, properties(amazon)), true);
  assert.equal(sameConcreteDeclaration(amazon.sourceProperty, amazon.sourceModel, amazon.selectedProperty, amazon.selectedModel), true);
  assert.equal(amazon.sourceProperty.id, 3458);
  assert.deepEqual(amazon.events, ["@azure-tools/typespec-azure-resource-manager/secret-prop:68"]);
  assert.ok(amazon.sourceBranches.some((e) => e.kind === "advertised-discriminator-subtype"));
  assert.ok(amazon.selectedBranches.some((e) => e.kind === "advertised-discriminator-subtype"));
});

test("Telephony rejects already-secret DirectLineSpeech at the identical leaf path", () => {
  assert.equal(directLine.jsonName, telephony.sourceProperty.jsonName);
  assert.equal(receiverCompatible(receiver(telephony), directLineModel, directLine, directLineProperties), false);
  assert.equal(sameConcreteDeclaration(directLine, directLineModel, telephony.selectedProperty, telephony.selectedModel), false);
  assert.equal(unmarkedReadSecret(directLine, directLineType, directLineModel), false);
});

test("Telephony selects actual unmarked nullable property2769 rather than2759", () => {
  assert.equal(receiverCompatible(receiver(telephony), telephony.sourceModel, telephony.sourceProperty, properties(telephony)), true);
  assert.equal(telephony.sourceProperty.id, 2769);
  assert.equal(telephony.sourceProperty.secret, false);
  assert.equal(telephony.sourceValueType.kind, "Union");
  assert.equal(telephony.sourceProperty.source.location.line, 2419);
  assert.deepEqual(telephony.events, []);
});

test("Actual same-check context rejects wrong project/version/request/selected root", () => {
  const original = { project: amazon.project, apiVersion: amazon.apiVersion, role: "response" };
  const source = sourceIndex.operations.find((o) => o.typeId === amazon.sourceOperationId);
  const selected = sourceIndex.selected.find((o) => o.typeId === amazon.selectedOperationId);
  assert.equal(sameReadContext(original, source, selected, sourceIndex.metadata), true);
  for (const changed of [{ project: telephony.project }, { apiVersion: telephony.apiVersion }, { role: "request" }]) {
    assert.equal(sameReadContext({ ...original, ...changed }, source, selected, sourceIndex.metadata), false);
  }
  assert.equal(sameReadContext(original, source, sourceIndex.selected.find((o) => o.sourceType !== source.typeId), sourceIndex.metadata), false);
});

test("Projected namespace objects differ without changing actual declaration identity", () => {
  assert.notEqual(amazon.sourceModel.namespaceId, amazon.selectedModel.namespaceId);
  assert.equal(sameConcreteDeclaration(amazon.sourceProperty, amazon.sourceModel, amazon.selectedProperty, amazon.selectedModel), true);
});

test("Explicit @doc retains DataBox concrete receivers and global clientName binding", () => {
  for (const name of ["DataBoxHeavyJobDetails", "DataBoxJobDetails", "applianceGetTelemetryConfigResult"]) {
    const fact = data.candidateFacts.find((f) => f.originalReceiver === name);
    assert.ok(fact);
    assert.equal(receiverCompatible(receiver(fact), fact.sourceModel, fact.sourceProperty, properties(fact)), true);
  }
  const heavy = data.candidateFacts.find((f) => f.originalReceiver === "DataBoxHeavyJobDetails");
  const light = data.candidateFacts.find((f) => f.originalReceiver === "DataBoxJobDetails");
  assert.equal(receiverCompatible(receiver(heavy), light.sourceModel, light.sourceProperty, properties(light)), false);
  const appliance = data.candidateFacts.find((f) => f.originalReceiver === "applianceGetTelemetryConfigResult");
  assert.equal(receiverCompatible({ ...receiver(appliance), name: "ApplianceTelemetryConfigResult" },
    appliance.sourceModel, appliance.sourceProperty, properties(appliance)), false);
});
