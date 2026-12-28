import gzip
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

SCRIPT = pathlib.Path(__file__).with_name("replay.py")


def marker_fixture(root, decision_check="async-marker", source_lro=False):
    run, baseline = root / "run", root / "baseline"
    (run / "results").mkdir(parents=True)
    (run / "metadata").mkdir()
    (baseline / "dataset").mkdir(parents=True)
    population = [{"index": i, "project": f"specification/project-{i}"} for i in range(490)]
    (run / "prepared.json").write_text(json.dumps({"population": population}), encoding="utf-8")
    (run / "execution.json").write_text(
        json.dumps({"status": "complete", "successful": 490}), encoding="utf-8"
    )
    (baseline / "dataset" / "_meta.json").write_text(
        json.dumps({"projects": [{"sourcePath": r["project"]} for r in population]}),
        encoding="utf-8",
    )
    for item in population:
        project = item["project"]
        (run / "results" / f"{item['index']}.json").write_text(json.dumps({
            "status": "success", "rawDiagnostics": [], "suppressedDiagnostics": [],
            "suppressionReconciliation": {"unmatchedConfiguredCount": 0},
        }), encoding="utf-8")
        (run / "metadata" / f"{item['index']}.json").write_text(json.dumps({
            "status": "success", "apiVersion": "v1",
            "reconciliation": {"exactMultiset": True}, "events": [],
            "operations": [{"id": "op-0", "lroRecognized": source_lro}] if item["index"] == 0 else [],
            "selected": [{"id": "selected-0", "path": "/action", "sourceOperations": ["op-0"]}]
            if item["index"] == 0 else [],
            "selectedServices": [],
        }), encoding="utf-8")
    identity = {
        "project": population[0]["project"], "sourceDocument": "swagger.json",
        "apiVersion": "v1", "path": ["paths", "/action", "post"],
    }
    (root / "inputs.gz").write_bytes(gzip.compress(json.dumps({
        "wires": [{**identity, "operation": {"responses": {"202": {}, "default": {}}}}],
    }).encode()))
    (root / "ledger.gz").write_bytes(gzip.compress(json.dumps({
        "swagger": [{
            **identity, "id": "swagger-marker", "check": "async-marker",
            "validity": "original-predicate-confirmed", "rawOrdinals": [0],
        }],
    }).encode()))
    (root / "decisions.json").write_text(json.dumps({
        "nativeOverrides": [],
        "swaggerOverrides": [{
            "ids": ["swagger-marker"], "check": decision_check,
            "category": "Swagger False positives",
            "cause": "Reviewer-selected non-LRO marker classification",
            "sourceLroRecognized": False,
            "evidence": {"authority": "Explicit reviewer decision", "scope": "This report only"},
        }],
    }), encoding="utf-8")
    return [
        sys.executable, "-X", "utf8", "-B", str(SCRIPT), "--run", str(run),
        "--baseline", str(baseline), "--old-inputs", str(root / "inputs.gz"),
        "--old-ledger", str(root / "ledger.gz"), "--decisions", str(root / "decisions.json"),
        "--output", str(root / "out.json"),
    ]


class CompletedReplayTests(unittest.TestCase):
    def test_marker_decision_changes_validity_not_observations(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = pathlib.Path(temporary)
            result = subprocess.run(marker_fixture(root), capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(result.returncode, 0, result.stderr)
            data = json.loads((root / "out.json").read_bytes())
            self.assertEqual(data["summary"]["swaggerFalsePositiveGroups"], 1)
            self.assertEqual(data["summary"]["swaggerConfirmedValidGroups"], 0)
            self.assertEqual(data["summary"]["swaggerRaw"], 1)
            self.assertEqual(data["summary"]["swaggerOnly"], 1)
            self.assertEqual(data["summary"]["swaggerCategories"], {"Swagger False positives": 1})
            self.assertEqual(data["swagger"][0]["rawOrdinals"], [0])
            self.assertEqual(data["swagger"][0]["originalValidity"], "original-predicate-confirmed")
            self.assertEqual(data["edges"], [])

    def test_marker_decision_cannot_reclassify_another_check(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = pathlib.Path(temporary)
            result = subprocess.run(
                marker_fixture(root, "sync-status-set"),
                capture_output=True, text=True, encoding="utf-8",
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse((root / "out.json").exists())

    def test_marker_decision_requires_the_recorded_non_lro_witness(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = pathlib.Path(temporary)
            result = subprocess.run(
                marker_fixture(root, source_lro=True),
                capture_output=True, text=True, encoding="utf-8",
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse((root / "out.json").exists())

    def test_complete_run_rejects_missing_payloads(self):
        for missing in ("results", "metadata"):
            with self.subTest(missing=missing), tempfile.TemporaryDirectory() as temporary:
                root = pathlib.Path(temporary)
                run, baseline = root / "run", root / "baseline"
                (run / "results").mkdir(parents=True)
                (run / "metadata").mkdir()
                (baseline / "dataset").mkdir(parents=True)
                population = [
                    {"index": i, "project": f"specification/project-{i}"} for i in range(490)
                ]
                (run / "prepared.json").write_text(
                    json.dumps({"population": population}), encoding="utf-8"
                )
                (run / "execution.json").write_text(
                    json.dumps({"status": "complete", "successful": 490}), encoding="utf-8"
                )
                (baseline / "dataset" / "_meta.json").write_text(
                    json.dumps({"projects": [
                        {"sourcePath": entry["project"]} for entry in population
                    ]}), encoding="utf-8"
                )
                if missing == "metadata":
                    for entry in population:
                        (run / "results" / f"{entry['index']}.json").write_text(
                            json.dumps({"status": "success"}), encoding="utf-8"
                        )
                for name, value in (
                    ("inputs.gz", {"wires": []}), ("ledger.gz", {"swagger": []})
                ):
                    (root / name).write_bytes(gzip.compress(json.dumps(value).encode()))
                output = root / "out.json"
                result = subprocess.run(
                    [
                        sys.executable, "-X", "utf8", "-B", str(SCRIPT),
                        "--run", str(run), "--baseline", str(baseline),
                        "--old-inputs", str(root / "inputs.gz"),
                        "--old-ledger", str(root / "ledger.gz"), "--output", str(output),
                    ],
                    capture_output=True, text=True, encoding="utf-8",
                )
                self.assertNotEqual(result.returncode, 0)
                self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main()
