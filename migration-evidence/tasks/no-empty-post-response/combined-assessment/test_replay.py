import gzip
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

SCRIPT = pathlib.Path(__file__).with_name("replay.py")


class CompletedReplayTests(unittest.TestCase):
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
