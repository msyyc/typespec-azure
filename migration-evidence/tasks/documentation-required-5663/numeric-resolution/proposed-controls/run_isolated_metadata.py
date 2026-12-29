import collections
import concurrent.futures
import hashlib
import subprocess
import time
from pathlib import Path

from prepare_isolated_sources import OUT, compiled_text, digest, write
from resolve_documentation import CAPTURE, ROOT, read
from run_named_metadata import diag_key


def run_one(index, deadline):
    setup = read(OUT / "setup" / f"{index}.json")
    assert setup["pinnedNodeHostTextHashesVerified"]
    assert setup["allRealPackageEntrypointsAndClosureHashesVerified"]
    receipt_path = OUT / "receipts" / f"{index}.json"
    assert not receipt_path.exists(), "One new authorized attempt per project"
    original_input = CAPTURE / "inputs" / f"{index}.json"
    old = read(CAPTURE / "results" / f"{index}.json")
    inp = read(original_input)
    isolated = Path(setup["isolatedSpecsRepo"])
    receipt = {"index": index, "project": setup["project"], "attempt": 2,
               "status": "running", "prerequisitesPassed": True,
               "originalInputSha256": setup["originalInputSha256"],
               "originalResultSha256": setup["originalResultSha256"],
               "originalMetadataSha256": setup["originalMetadataSha256"],
               "collectorSha256": digest((ROOT / "preflight-namespaces.mjs").read_bytes()),
               "runnerSha256": digest((ROOT / "with-metadata.mjs").read_bytes()),
               "setupReceiptSha256": digest((OUT / "setup" / f"{index}.json").read_bytes()),
               "packages": setup["packages"], "sourceInputs": setup["materializedFrozenFiles"],
               "hashBasis": setup["hashBasis"], "startedEpoch": time.time()}
    write(receipt_path, receipt)
    try:
        for file in setup["materializedFrozenFiles"]:
            raw = isolated.joinpath(*file["path"].split("/")).read_bytes()
            assert digest(raw) == file["frozenGitRawSha256"]
            if file.get("originalCapturedSourceTextSha256"):
                assert digest(compiled_text(raw)) == file["originalCapturedSourceTextSha256"]
        expected = OUT / "inputs" / f"expected-{index}.json"
        write(expected, {"diagnostics": old["diagnostics"], "suppressedDiagnostics": old["suppressedDiagnostics"]})
        inp["specsRepo"] = str(isolated)
        inp["project"]["expectedCanonicalResult"] = str(expected)
        inp["semanticCaptureModule"] = str(ROOT / "preflight-namespaces.mjs")
        inp["semanticOutput"] = str(OUT / "metadata" / f"{index}.json")
        input_path = OUT / "inputs" / f"{index}.json"
        result_path = OUT / "results" / f"{index}.json"
        write(input_path, inp)
        receipt["inputSha256"] = digest(input_path.read_bytes())
        process = subprocess.run(["node", str(ROOT / "with-metadata.mjs"), str(input_path), str(result_path)],
                                 cwd=ROOT, capture_output=True, timeout=max(1, deadline-time.monotonic()))
        (OUT / "logs" / f"{index}.log").write_bytes(process.stdout + process.stderr)
        assert process.returncode == 0, f"Node exit {process.returncode}"
        new = read(result_path)
        assert new["status"] == "success", str(new.get("error", new))
        metadata = read(OUT / "metadata" / f"{index}.json")
        for field in ("diagnostics", "suppressedDiagnostics"):
            assert collections.Counter(map(diag_key, old[field])) == collections.Counter(map(diag_key, new[field])), field
        assert metadata["canonicalMultisetsVerifiedBeforeMetadata"]
        assert metadata["originalArraysUnchanged"] and metadata["originalSourceTypesUnchanged"] and metadata["noEmission"]
        for file in setup["materializedFrozenFiles"]:
            assert digest(isolated.joinpath(*file["path"].split("/")).read_bytes()) == file["frozenGitRawSha256"]
        for package in setup["packages"]:
            for file in package["closureFiles"]:
                assert digest(Path(package["packageRoot"]).joinpath(*file["path"].split("/")).read_bytes()) == file["sha256"]
        receipt.update({"status": "success", "canonicalConfiguredExact": True, "canonicalSuppressedExact": True,
                        "canonicalComparedBeforeMetadata": True, "sourceAndPackagesUnchanged": True,
                        "noEmission": True, "resultSha256": digest(result_path.read_bytes()),
                        "metadataSha256": digest((OUT / "metadata" / f"{index}.json").read_bytes()),
                        "configuredCount": len(new["diagnostics"]), "suppressedCount": len(new["suppressedDiagnostics"]),
                        "selectedTypes": sum(len(s["types"]) for s in metadata["selectedServices"]),
                        "sourceTypes": len(metadata["sourceTypes"])})
    except Exception as error:
        receipt.update({"status": "failed", "error": str(error)})
    receipt["finishedEpoch"] = time.time()
    receipt["elapsedSeconds"] = receipt["finishedEpoch"] - receipt["startedEpoch"]
    write(receipt_path, receipt)
    print({k: receipt.get(k) for k in ("index", "status", "configuredCount", "suppressedCount", "error")}, flush=True)
    return receipt


def main():
    for name in ("inputs", "results", "metadata", "logs", "receipts"):
        (OUT / name).mkdir(exist_ok=True)
    start = time.monotonic()
    execution = {"candidate": "216ccf8e69c96faa956791399edc4fe648bd70d9",
                 "core": "c2b1bf62972de761df5aefe4337d611dc5e25c34", "compiler": "1.18.1",
                 "sourceSpecs": "6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc",
                 "budgetSeconds": 600, "maxConcurrency": 2, "oneNewAttemptPerProject": True,
                 "oldFailuresPreserved": True, "noOtherProjectsRerun": True, "results": []}
    write(OUT / "execution.json", execution)
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        futures = [pool.submit(run_one, index, start + 600) for index in (457, 469)]
        for future in concurrent.futures.as_completed(futures):
            execution["results"].append(future.result())
            write(OUT / "execution.json", execution)
    execution["elapsedSeconds"] = time.monotonic() - start
    execution["status"] = "success" if all(r["status"] == "success" for r in execution["results"]) else "partial-or-failed"
    write(OUT / "execution.json", execution)
    print({"status": execution["status"], "elapsedSeconds": execution["elapsedSeconds"]})


if __name__ == "__main__":
    main()
