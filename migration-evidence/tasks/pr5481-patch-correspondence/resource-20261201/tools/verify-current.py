"""Verify and reanalyze the published final observations without compiling specs."""
import hashlib
import json
import pathlib
import subprocess
import sys
import tempfile

task = pathlib.Path(__file__).resolve().parents[2]
dated = task / "resource-20261201"
load = lambda file: json.loads(file.read_text(encoding="utf-8"))
data = load(dated / "analysis.json")
summary = data["summary"]
assert summary["candidate"] == "56f741591963f549cd37ec557372d47fb1ad73a8"
assert summary["selected"] == summary["assessable"] == 487
assert (summary["swagger"], summary["configured"], summary["scoped"],
        summary["excluded"], summary["capturedSuppressedInScope"], summary["reported"]) == (1314, 210, 185, 25, 1, 186)
assert sum(row["reported"] for row in data["projects"]) == 186
assert sum(row["difference"] for row in data["projects"]) == 1128
assert sum(row["included"] for row in data["warnings"]) == 185
assert sum(row["included"] for row in data["capturedSuppressed"]) == 1
for row in load(dated / "provenance/receipt-transformations.json"):
    content = (dated / row["file"]).read_bytes()
    assert len(content) == row["bytes"], row["file"]
    assert hashlib.sha256(content).hexdigest() == row["publishedSha256"], row["file"]
receipts = {load(file)["project"]: load(file) for file in
            (dated / "coverage-full").glob("native-*.json")}
assert len(receipts) == 487 and all(row["status"] == "success" for row in receipts.values())
captures = sorted((dated / "registered-capture").glob("capture-*.json"))
assert len(captures) == summary["registeredSuppressionInspectedProjects"] == 2
module_hash = load(dated / "task.json")["registeredCapture"]["packedRuleModuleSha256"]
for file in captures:
    capture = load(file)
    native = load(file.with_name(file.name.replace("capture-", "native-")))
    full = receipts[capture["project"]]
    assert capture["compilerFactoryCalls"] == 1
    assert capture["candidate"] == summary["candidate"]
    assert capture["ruleModuleSha256"] == module_hash
    assert capture["rawDiagnostics"] == native["rawDiagnostics"] == full["rawDiagnostics"]
    assert native["packages"] == full["packages"]
publication = load(dated / "provenance/package-publication.json")
assert publication["uploadedAndDownloadedBytesEqual"] and publication["allArchiveMembersVerified"]
with tempfile.TemporaryDirectory(prefix="pr5481-saved-replay-") as directory:
    temporary = pathlib.Path(directory)
    analysis = temporary / "analysis.json"
    subprocess.run([
        "node", str(dated / "tools/5481-fix-dec01-analyze.mjs"), str(dated),
        str(task / "refresh-20261117-names"), str(dated / "source-attribution"),
        str(task), str(analysis),
    ], check=True, stdout=subprocess.DEVNULL)
    assert analysis.read_bytes() == (dated / "analysis.json").read_bytes(), "Saved analysis byte mismatch"
    differences = temporary / "differences.md"
    subprocess.run([
        sys.executable, "-B", str(dated / "tools/5481-fix-dec01-groups.py"),
        str(task), str(differences),
    ], check=True, stdout=subprocess.DEVNULL)
    assert differences.read_bytes() == (dated / "differences.md").read_bytes(), "Grouped differences byte mismatch"
print("Verified 487 successful receipts, 210/185 configured counts, one actual captured suppressed finding,")
print("186 observed findings, transformation hashes, and byte-identical saved analysis/group replay.")
