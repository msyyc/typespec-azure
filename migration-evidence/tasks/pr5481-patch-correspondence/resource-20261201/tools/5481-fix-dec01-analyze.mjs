import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";

const [currentRoot, historicalRoot, observationsRoot, taskRoot, output] = process.argv
  .slice(2).map((value) => path.resolve(value));
const read = (file) => JSON.parse(fs.readFileSync(file, "utf8"));
const full = path.join(currentRoot, "coverage-full");
function receipts(root) {
  const result = new Map(fs.readdirSync(root).filter((file) => /^native-\d+\.json$/.test(file))
    .map((file) => {
      const value = read(path.join(root, file));
      assert.equal(value.status, "success", file);
      return [value.project, value];
    }));
  assert.equal(result.size, 487);
  return result;
}
const historicalReceipts = fs.existsSync(path.join(historicalRoot, "coverage-full"))
  ? path.join(historicalRoot, "coverage-full") : path.join(historicalRoot, "runs", "full-corpus");
const old = receipts(historicalReceipts);
const current = receipts(full);
assert.deepEqual([...old.keys()].sort(), [...current.keys()].sort());
const manifest = read(path.join(full, "manifest.json"));
assert.equal(manifest.status, "complete");
const sources = new Map(fs.readdirSync(observationsRoot)
  .filter((name) => /^source-\d+\.json$/.test(name))
  .map((file) => { const value = read(path.join(observationsRoot, file)); return [value.project, { file, value }]; }));
const historicalSources = new Map(fs.readdirSync(path.join(historicalRoot, "source-attribution"))
  .filter((name) => /^source-\d+\.json$/.test(name))
  .map((file) => { const value = read(path.join(historicalRoot, "source-attribution", file)); return [value.project, value]; }));
const previousRecords = read(path.join(taskRoot,
  "refresh-20261117-names", "source-attribution", "observations.json")).records;
const historicalLedger = read(path.join(taskRoot, "names-20261117", "reconciliation.json"));
const omitted = new Set(historicalLedger.allOmittedValueRecords
  .map((record) => JSON.stringify([record.project, record.diagnosticIndex])));
function family(message) {
  if (message.startsWith("The type of PATCH property")) return "incompatible-type";
  if (message.startsWith("The property '")) return "resource-membership";
  if (message.includes("at least one")) return "empty-body";
  if (message.includes("must have a request body")) return "missing-body";
  if (message === "Resource PATCH must contain the 'tags' property.") return "missing-tags";
  assert.equal(message, "The request body of a PATCH must be a model with a subset of resource properties");
  return "object-body-policy";
}
const reportedName = (diagnostic) => diagnostic.message.match(/^The (?:type of PATCH )?property '([^']+)'/)?.[1] ?? null;
const target = (item) => JSON.stringify([item.sourceFile, item.line, item.column]);
const identity = (item) => JSON.stringify([item.rule, target(item), family(item.message), reportedName(item)]);
const same = (left, right) => left.message === right.message && target(left) === target(right);
const isScoped = (diagnostic) => !["missing-tags", "object-body-policy"].includes(family(diagnostic.message));
const common = [], removed = [], added = [], warnings = [];
for (const [project, before] of old) {
  const remaining = current.get(project).rawDiagnostics.map((diagnostic) => ({ diagnostic, matched: false }));
  for (const diagnostic of before.rawDiagnostics) {
    const match = remaining.find((entry) => !entry.matched && identity(entry.diagnostic) === identity(diagnostic));
    if (match) { match.matched = true; common.push({ project, before: diagnostic, after: match.diagnostic }); }
    else removed.push({ project, diagnostic });
  }
  for (const entry of remaining) {
    if (!entry.matched) added.push({ project, diagnostic: entry.diagnostic });
  }
  for (const [index, diagnostic] of current.get(project).rawDiagnostics.entries()) {
    const source = sources.get(project);
    assert(source, `No source observations for positive project ${project}`);
    const events = source.value.predicateDiagnostics
      .map((event, index) => ({ event, index }))
      .filter(({ event }) => !event.compilerSuppressed && same({ ...event.target, message: event.message }, diagnostic));
    const decisions = source.value.decisions
      .map((decision, index) => ({ decision, index }))
      .filter(({ decision }) => target(decision.target) === target(diagnostic) &&
        decision.name === reportedName(diagnostic) &&
        decision.family === ({ "resource-membership": "missingProperty", "incompatible-type": "incompatibleProperty" })[family(diagnostic.message)]);
    const memberReasons = [...new Set(decisions.filter(({ decision }) => decision.family === "missingProperty")
      .map(({ decision }) => decision.counterpart ? "not-an-updatable-resource-input" : "absent-at-resource-json-path"))];
    warnings.push({
      project, index, diagnostic, family: family(diagnostic.message), included: isScoped(diagnostic),
      exclusion: isScoped(diagnostic) ? null : "Existing tags/object-body requirement, not the selected Swagger property's correspondence check.",
      observationSource: source.file, observationSourceMatchesCurrentRawWarning: events.length > 0,
      predicateIndices: events.map(({ index }) => index), decisionIndices: decisions.map(({ index }) => index),
      contexts: decisions.map(({ decision }) => ({
        route: decision.route, jsonPath: decision.jsonPath, resource: decision.resource, body: decision.body,
        property: decision.property, counterpart: decision.counterpart,
        patchType: decision.propertyType, resourceType: decision.counterpartType,
        resourceVisible: decision.resourceVisible, observedFamily: decision.family,
      })),
      ...(memberReasons.length ? { memberReasons } : {}),
    });
  }
}
assert(warnings.every((warning) => warning.observationSourceMatchesCurrentRawWarning),
  "Unchanged relevant resource branches must reproduce every final raw warning; investigate new unmatched outputs");
const removedDispositions = removed.map(({ project, diagnostic }) => {
  const historical = historicalSources.get(project);
  const source = sources.get(project);
  let contexts = historical?.pairs.flatMap((pair) => pair.leaves
    .filter((leaf) => leaf.message === diagnostic.message && target(leaf.target) === target(diagnostic))
    .map((leaf) => ({ route: pair.route, patch: pair.patch, leaf })));
  if (!contexts?.length) {
    const inspected = {
      "specification/automation/resource-manager/Microsoft.Automation/Automation":
        { line: 5200, oldParent: ["systemData"], currentParent: ["systemData"],
          property: "Microsoft.Automation.RuntimeEnvironmentUpdateParameters.systemData" },
      "specification/databoxedge/resource-manager/Microsoft.DataBoxEdge/DataBoxEdge":
        { line: 1717, oldParent: ["properties", "edgeProfile", "subscription"], currentParent: ["properties", "edgeProfile"],
          property: "Microsoft.DataBoxEdge.DataBoxEdgeDevicePropertiesPatch.edgeProfile" },
      "specification/migrate/resource-manager/Microsoft.OffAzure/OffAzure":
        { line: 7737, oldParent: ["properties"], currentParent: ["properties"],
          property: "Microsoft.OffAzure.VmwareSiteUpdate.properties" },
      "specification/servicefabric/resource-manager/Microsoft.ServiceFabric/ServiceFabric":
        { line: 87, oldParent: ["systemData"], currentParent: ["systemData"],
          property: "Microsoft.ServiceFabric.PatchProxyResource.systemData" },
    }[project];
    assert(inspected, `A historical observer gap needs explicit source inspection: ${project}`);
    assert.equal(diagnostic.sourceFile, "models.tsp");
    assert.equal(diagnostic.line, inspected.line);
    const priorEvidence = historicalLedger.outsideJoinWarnings.find((row) =>
      row.project === project && same(row.diagnostic, diagnostic));
    assert(priorEvidence);
    contexts = source.value.decisions
      .filter((decision) => decision.family === "missingProperty" &&
        decision.property.name === inspected.property &&
        JSON.stringify(decision.jsonPath) === JSON.stringify(inspected.currentParent))
      .map((decision) => ({
        route: decision.route, patch: { type: decision.operation.name, ...decision.operation },
        sourceInspection: {
          boundary: "Not among the retained-record contexts in 51 historical project captures. Authored ancestor/leaf chain checked directly at frozen specs 2cd3; prior outsideJoinWarnings sourceRefs and same-runtime old-rule shadow corroborate the old warning. This is not a historical observer trace.",
          previousReason: priorEvidence.reason, verifiedSourceRefs: priorEvidence.sourceRefs,
        },
        leaf: {
          property: [...inspected.oldParent, reportedName(diagnostic)].join("."),
          jsonPath: [...inspected.oldParent, reportedName(diagnostic)],
        },
      }));
  }
  assert(contexts.length, `Missing old exact predicate context: ${project} ${diagnostic.message}`);
  const outcomes = contexts.map((context) => {
    const decisions = source.value.decisions
      .filter((decision) => decision.route === context.route && decision.operation.name === context.patch.type &&
        decision.jsonPath.every((part, index) => context.leaf.jsonPath[index] === part))
      .sort((a, b) => b.jsonPath.length - a.jsonPath.length);
    const decision = decisions[0];
    assert(decision, `No current path decision for ${project} ${context.leaf.property}`);
    const ancestor = decision.jsonPath.length < context.leaf.jsonPath.length &&
      decision.family === "missingProperty";
    const accepted = decision.jsonPath.length === context.leaf.jsonPath.length &&
      decision.family === null && decision.resourceVisible;
    assert(ancestor || accepted, `Investigate removed predicate: ${JSON.stringify({ diagnostic, context, decision })}`);
    return {
      route: context.route, oldPatch: context.patch, oldProperty: context.leaf.property,
      oldPath: context.leaf.jsonPath, currentPath: decision.jsonPath,
      currentProperty: decision.property, currentCounterpart: decision.counterpart,
      currentFamily: decision.family,
      disposition: ancestor ? "ancestor-level-membership-report" : "resource-input-accepted-without-put-equivalence",
      ...(context.sourceInspection ? { sourceInspection: context.sourceInspection } : {}),
    };
  });
  return { project, diagnostic, outcomes };
});
const recordComparisons = previousRecords.map((record) => {
  const source = sources.get(record.project);
  assert(source);
  const relevant = [];
  for (const context of record.contexts) {
    if (context.bodyCheck) {
      for (const [index, event] of source.value.predicateDiagnostics.entries()) {
        if (event.route !== context.route || event.operation.name !== context.patch.type ||
            !["missing-body", "empty-body"].includes(family(event.message))) continue;
        relevant.push({
          contextKind: "body", observationCandidate: "d3fd568039f27e2c662c16850f543aaf11aa6678",
          route: context.route, oldPatch: context.patch, observedPredicateIndex: index,
          observedMessage: event.message, compilerSuppressionProbe: event.compilerSuppressed,
          rawWarningIndices: warnings.filter((warning) => warning.project === record.project && warning.included &&
            warning.predicateIndices.includes(index)).map((warning) => warning.index),
        });
      }
    }
    for (const leaf of context.leaves) {
      const decisions = source.value.decisions.map((decision, index) => ({ decision, index }))
        .filter(({ decision }) => decision.route === context.route && decision.operation.name === context.patch.type &&
          decision.jsonPath.every((part, index) => leaf.jsonPath[index] === part));
      const deepest = Math.max(0, ...decisions.map(({ decision }) => decision.jsonPath.length));
      for (const { decision, index } of decisions.filter(({ decision }) => decision.jsonPath.length === deepest)) {
        relevant.push({
          route: context.route, oldPatch: context.patch, oldPath: leaf.jsonPath,
          oldProperty: leaf.property, oldPropertySource: leaf.propertySource, oldPutCandidates: leaf.candidates,
          observationCandidate: "d3fd568039f27e2c662c16850f543aaf11aa6678",
          observedDecisionIndex: index, currentPath: decision.jsonPath,
          currentProperty: decision.property, currentCounterpart: decision.counterpart,
          currentPatchType: decision.propertyType, currentResourceType: decision.counterpartType,
          observedFamily: decision.family, resourceVisible: decision.resourceVisible,
          predicateBoundary: decision.family === "incompatibleProperty"
            ? "Provisional type decision only. Final warning links are observed; absence of a link does not reuse this rejected candidate's type verdict."
            : "Resource association, JSON-path membership and visibility branches are byte-unchanged in the qualified source.",
          rawWarningIndices: warnings.filter((warning) => warning.project === record.project && warning.included &&
            warning.decisionIndices.includes(index)).map((warning) => warning.index),
        });
      }
    }
  }
  return {
    project: record.project, diagnosticIndex: record.diagnosticIndex, name: record.name,
    operationId: record.operationId, route: record.route, originalObservation: record.observation,
    valueCheckPreviouslyOmitted: omitted.has(JSON.stringify([record.project, record.diagnosticIndex])),
    sourceObservation: source.file, contexts: relevant,
  };
});
const assessment = read(path.join(taskRoot, "assessment-20261105", "results.json"));
const registeredDirectory = path.join(currentRoot, "registered-capture");
const registeredCaptures = fs.existsSync(registeredDirectory)
  ? fs.readdirSync(registeredDirectory).filter((file) => /^capture-\d+\.json$/.test(file))
    .map((file) => ({ file, value: read(path.join(registeredDirectory, file)) }))
  : [];
const capturedSuppressed = [];
for (const { file, value } of registeredCaptures) {
  assert.equal(value.candidate, manifest.candidate.commit);
  assert.equal(value.compilerFactoryCalls, 1);
  assert.deepEqual(value.rawDiagnostics, current.get(value.project).rawDiagnostics);
  const native = read(path.join(registeredDirectory, file.replace("capture-", "native-")));
  assert.equal(native.status, "success");
  assert.deepEqual(native.packages, current.get(value.project).packages);
  for (const [index, item] of value.captures.entries()) {
    if (!item.compilerSuppressed) continue;
    const diagnostic = {
      rule: "@azure-tools/typespec-azure-resource-manager/arm-resource-patch",
      message: item.message, sourceFile: item.sourceFile, line: item.line, column: item.column,
    };
    capturedSuppressed.push({
      project: value.project, diagnostic, included: isScoped(diagnostic),
      family: family(item.message), source: file, callbackIndex: index,
      evidence: "Actual registered compiler/linter context callback before original reportDiagnostic; not a direct rule replay.",
    });
  }
}
for (const record of recordComparisons) {
  for (const context of record.contexts.filter((item) => item.contextKind === "body")) {
    const event = sources.get(record.project).value.predicateDiagnostics[context.observedPredicateIndex];
    context.registeredCapturedSuppressedIndices = capturedSuppressed
      .map((item, index) => ({ item, index }))
      .filter(({ item }) => item.project === record.project &&
        same(item.diagnostic, { ...event.target, message: event.message }))
      .map(({ index }) => index);
  }
}
const groups = {};
const increment = (key) => { groups[key] = (groups[key] ?? 0) + 1; };
for (const warning of warnings) {
  increment(`configured:${warning.family}`);
  if (warning.included) {
    increment(`scoped:${warning.family}`);
    for (const reason of warning.memberReasons ?? []) increment(`membership:${reason}`);
  }
}
const projects = assessment.projects.map((project) => {
  const native = warnings.filter((warning) => warning.project === project.project);
  const scoped = native.filter((warning) => warning.included).length;
  const suppressed = capturedSuppressed.filter((warning) => warning.project === project.project && warning.included).length;
  const reported = scoped + suppressed;
  const difference = project.swaggerRaw - reported;
  return {
    project: project.project, swagger: project.swaggerRaw, configured: native.length, scoped,
    excluded: native.length - scoped, capturedSuppressed: suppressed, reported,
    configuredDifference: project.swaggerRaw - scoped,
    difference, absoluteDifference: Math.abs(difference),
    relativeDifference: Math.max(project.swaggerRaw, reported) ? Math.abs(difference) / Math.max(project.swaggerRaw, reported) : null,
  };
});
const summary = {
  candidate: manifest.candidate.commit,
  observationBoundary: "Source observations belong to the provisional d3fd568 candidate. If final source differs, they are reused ONLY for exact unchanged resource branches and surviving exact raw warning identities; repaired type predicates require canonical regressions, injected controls, final full execution and explicit source-diff evidence.",
  countBoundary: "Diagnostic occurrences, not equivalent defects. Configured/scoped preserve full-run warnings; reported adds corresponding actual registered suppressed callbacks from the two inspected projects only. This is not an exhaustive suppression-inclusive corpus total. The separate 80-project source-reexecution probes do not create registered captured diagnostics.",
  identityBoundary: "Prior/current comparison uses exact project, rule, source file/line/column, message family AND reported property name. This distinguishes systemData ancestors from old children sharing a spread/fallback target; still not semantic equivalence.",
  selected: 487, assessable: 487, swagger: projects.reduce((sum, row) => sum + row.swagger, 0),
  previousConfigured: [...old.values()].reduce((sum, receipt) => sum + receipt.rawDiagnostics.length, 0),
  configured: warnings.length, scoped: warnings.filter((warning) => warning.included).length,
  excluded: warnings.filter((warning) => !warning.included).length,
  capturedSuppressedInScope: capturedSuppressed.filter((warning) => warning.included).length,
  registeredSuppressionInspectedProjects: registeredCaptures.length,
  reported: warnings.filter((warning) => warning.included).length +
    capturedSuppressed.filter((warning) => warning.included).length,
  sameNamedTargetFamily: common.length, removed: removed.length, added: added.length,
  groups,
  removedDispositionCounts: Object.fromEntries([...new Set(removedDispositions.flatMap((row) => row.outcomes.map((item) => item.disposition)))]
    .map((kind) => [kind, removedDispositions.filter((row) => row.outcomes.every((item) => item.disposition === kind)).length])),
  countDirections: {
    swaggerHigher: projects.filter((row) => row.difference > 0).length,
    typeSpecHigher: projects.filter((row) => row.difference < 0).length,
    equal: projects.filter((row) => row.difference === 0).length,
    swaggerExcess: projects.reduce((sum, row) => sum + Math.max(row.difference, 0), 0),
    typeSpecExcess: projects.reduce((sum, row) => sum + Math.max(-row.difference, 0), 0),
  },
};
const swaggerObservations = read(path.join(taskRoot,
  "refresh-20261117-names", "staging-comparison", "swagger-observations.json")).results;
const sourceKey = (row) => JSON.stringify([row.diagnostic.rule, row.project, target(row.diagnostic)]);
summary.conservativeLocationCounts = {
  swaggerOccurrence: new Set(swaggerObservations.map((row) =>
    JSON.stringify(["PatchPropertiesCorrespondToPutProperties", row.project, row.swaggerFile, row.path]))).size,
  swaggerFileIndependent: new Set(swaggerObservations.map((row) =>
    JSON.stringify(["PatchPropertiesCorrespondToPutProperties", row.project, row.path]))).size,
  typeSpecConfigured: new Set(warnings.map(sourceKey)).size,
  typeSpecScopedObserved: new Set([...warnings, ...capturedSuppressed].filter((row) => row.included).map(sourceKey)).size,
  boundary: "Location summaries only, not defect identities or normalized scorecard counts. Distinct diagnostic occurrences at one location remain in the ledgers.",
};
assert.equal(summary.swagger, 1314);
assert.equal(summary.previousConfigured - summary.removed + summary.added, summary.configured);
assert.equal(summary.countDirections.swaggerExcess - summary.countDirections.typeSpecExcess, summary.swagger - summary.reported);
fs.writeFileSync(output, JSON.stringify({
  summary, warnings, capturedSuppressed, common, added, removedDispositions,
  retainedRecordContexts: recordComparisons, projects,
}, null, 2) + "\n");
console.log(JSON.stringify(summary, null, 2));
