import argparse
import collections
import hashlib
import json
import pathlib
import re
import urllib.parse

parser = argparse.ArgumentParser(description="Audit an explicitly supplied saved Secret evidence packet.")
parser.add_argument("--artifact-root", required=True, type=pathlib.Path)
parser.add_argument("--evidence-root", required=True, type=pathlib.Path)
parser.add_argument("--capture-root", required=True, type=pathlib.Path)
args = parser.parse_args()
for name, directory in vars(args).items():
    if not directory.is_dir():
        parser.error(f"--{name.replace('_', '-')} must name an existing directory")
OUT, BASE, OLD = args.artifact_root.resolve(), args.evidence_root.resolve(), args.capture_root.resolve()
read = lambda p: json.loads(p.read_text(encoding="utf-8"))
key = lambda r: json.dumps([r["project"], r["pointer"]])
numeric = read(BASE / "numeric-coverage.json")
repair = read(BASE / "secret-concrete-branch-repair.json")
complete = read(BASE / "complete-cases.json")
signed = read(BASE / "numeric-signed-causes.json")
records = numeric["originalRecords"]
unique = {key(r): r for r in records}
assert len(records) == 1496 and len(unique) == 496
valid = [r for r in unique.values() if r["independentOriginalValidity"] == "valid"]
matches = [r for r in valid if r["matches"]]
gaps = [r for r in valid if not r["matches"]]
assert (len(valid), len(matches), len(gaps)) == (417, 403, 14)
assert not repair["pending"]
facts = collections.defaultdict(list)
indices = {}
events = {}
project_rows = read(OUT / "analysis" / "root-wire-identity.json")["projectRows"]
for row in project_rows:
    if any(c["project"] == row["project"] for c in numeric["sourceEvents"]) or any(f["project"] == row["project"] for f in repair["candidateFacts"]):
        index = read(OLD / "full-indices" / f"{row['index']}.json")
        indices[row["project"]] = index
        events.update({(row["project"], e["id"]): e for e in index["events"]})
edge_count = 0
for fact in repair["candidateFacts"]:
    facts[key(fact)].append(fact)
    index = indices[fact["project"]]
    assert index["metadata"]["project"] == fact["project"]
    assert index["metadata"]["apiVersion"] == fact["apiVersion"]
    source = next(o for o in index["operations"] if o["typeId"] == fact["sourceOperationId"])
    selected = next(o for o in index["selected"] if o["typeId"] == fact["selectedOperationId"])
    assert selected["sourceType"] == source["typeId"]
    for prefix in ["source", "selected"]:
        prop, model = fact[prefix + "Property"], fact[prefix + "Model"]
        assert prop["modelId"] == model["id"]
        assert any(v["name"] == "Read" for v in prop["lifecycle"])
    assert fact["sourceProperty"]["source"]["astNodeId"] == fact["selectedProperty"]["source"]["astNodeId"]
    assert fact["sourceProperty"]["source"]["fileId"] == fact["selectedProperty"]["source"]["fileId"]
    assert fact["sourceModel"]["source"]["astNodeId"] == fact["selectedModel"]["source"]["astNodeId"]
    assert fact["sourceModel"]["source"]["fileId"] == fact["selectedModel"]["source"]["fileId"]
    assert fact["sourceModel"]["typeName"] == fact["selectedModel"]["typeName"]
    assert fact["sourceModel"]["template"] == fact["selectedModel"]["template"]
    source_branches, selected_branches = fact["sourceBranches"], fact["selectedBranches"]
    source_signature = [(b["kind"], b["source"]["astNodeId"], b["source"]["fileId"]) for b in source_branches]
    selected_signature = [(b["kind"], b["source"]["astNodeId"], b["source"]["fileId"]) for b in selected_branches]
    if source_signature != selected_signature:
        # A shared declaring property can be reached through extra derived wrappers.
        assert fact["sourceProperty"]["sourcePropertyId"] == fact["selectedProperty"]["sourcePropertyId"]
        assert fact["sourceModel"]["name"] == fact["selectedModel"]["name"]
    for event_id in fact["events"]:
        event = events[(fact["project"], event_id)]
        assert event["rule"] == "@azure-tools/typespec-azure-resource-manager/secret-prop"
        assert event["targetType"] in fact["sourcePropertyIds"]
        edge_count += 1
for record in valid:
    assert facts[key(record)]
    assert set(record["matches"]) == {e for f in facts[key(record)] for e in f["events"]}
for record in records:
    assert record["matches"] == unique[key(record)]["matches"]
source_keys = set()
for case in numeric["sourceEvents"]:
    event = events[(case["project"], case["eventId"])]
    assert event["targetType"] == case["targetTypeId"]
    assert event["rule"] == case["rule"]
    source_keys.add((case["project"], case["eventId"]))
    expected = [i for i, record in enumerate(records) if record["project"] == case["project"] and
                record["independentOriginalValidity"] == "valid" and case["eventId"] in record["matches"]]
    assert expected == case["originalEdges"]
assert len(source_keys) == 445
assert len(complete["cases"]) == 431 and len(complete["excludedCases"]) == 14
assert sum(bool(c["originalEdges"]) for c in complete["cases"]) == 338
assert len(signed["projects"]) == 490
for row in signed["projects"]:
    assert row["difference"] == row["swaggerRaw"] - row["typeSpecScopedRaw"]
    assert row["absoluteDifference"] == abs(row["difference"])
    assert sum(c["signed"] for c in row["signedCauses"]) == row["difference"]
    assert sum(c["swagger"] for c in row["signedCauses"]) == row["swaggerRaw"]
    assert sum(c["typeSpec"] for c in row["signedCauses"]) == row["typeSpecScopedRaw"]
    if not row["swaggerRaw"]:
        assert row["relativeAbsolutePercent"] == "Not applicable"
assert signed["totals"]["signedSwaggerMinusTypeSpec"] == complete["signedRaw"]["rawDifference"] == 1065
assert complete["historicalUnfilteredSignedRaw"]["rawDifference"] == 1051
assert signed["totals"]["sumAbsoluteProjectDifferences"] == 1201
for example in read(BASE / "current-recovery-examples.json")["examples"]:
    assert example["original"]["apiVersion"]
    if example["original"]["pointer"][1] in {"TelephonyChannel", "TelephonyChannelProperties"}:
        assert example["sourceExcerpt"]["line"] == 2419
        assert "@secret" not in example["sourceExcerpt"]["text"]
        assert example["concreteIdentity"]["sourceProperty"]["id"] == 2769
        assert not example["sourceSemanticEvidence"]["propertySecret"]
link_count = 0
for source in BASE.rglob("*.md"):
    text = source.read_text(encoding="utf-8")
    for target in re.findall(r"\[[^\]]*\]\(([^)\s]+)\)", text):
        if "://" in target or target.startswith("mailto:"):
            continue
        filename, _, fragment = urllib.parse.unquote(target).partition("#")
        destination = source.parent / filename if filename else source
        assert destination.is_file(), (source, target)
        if fragment and destination.suffix == ".md":
            headings = re.findall(r"^#+ (.+)$", destination.read_text(encoding="utf-8"), re.M)
            anchors = [re.sub(r"[^\w\- ]", "", h.lower()).replace(" ", "-") for h in headings]
            assert fragment in anchors, (source, target)
        link_count += 1
receipt = {"schemaVersion": 1, "status": "passed", "originalRaw": 1496, "originalGroups": 496,
           "originalValid": 417, "matchedOriginalGroups": 403, "requiredGaps": 14,
           "allConcreteFacts": len(repair["candidateFacts"]), "verifiedCapturedEventEdges": edge_count,
           "rejectedSiblingEdges": numeric["rejectedCrossSubtypeEdges"], "nativeCaptured": 445,
           "nativeRead": 431, "pairedSource": 338, "sourceOnly": 93, "projects": 490,
           "relativeLinks": link_count, "signedRaw": signed["totals"],
           "originalDenominatorPending": 0, "sourceOnlyPendingSelectorRelationships": 6,
           "limit": "No global raw-emission bijection or unapproved source-only/visibility policy acceptance."}
(OUT / "secret-final-identity-arithmetic-link-audit.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
print(json.dumps(receipt))
