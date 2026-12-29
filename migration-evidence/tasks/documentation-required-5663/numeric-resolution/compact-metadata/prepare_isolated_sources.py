import hashlib
import json
import subprocess
import time
from pathlib import Path

from resolve_documentation import CAPTURE, ROOT, read

SPECS = "6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc"
OUT = ROOT / "isolated-metadata"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def compiled_text(data):
    return data.decode("utf-8-sig").encode("utf-8")


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")


def git(repo, *args):
    return subprocess.run(["git", "--no-pager", "-C", str(repo), *args], check=True, capture_output=True).stdout


def package_root(entrypoint, name):
    for parent in Path(entrypoint).parents:
        manifest = parent / "package.json"
        if manifest.exists() and read(manifest).get("name") == name:
            return parent
    raise ValueError(f"Missing exact package root for {name}")


def main():
    started = time.monotonic()
    OUT.mkdir(exist_ok=True)
    receipts = []
    for index in (457, 469):
        inp = read(CAPTURE / "inputs" / f"{index}.json")
        old = read(CAPTURE / "results" / f"{index}.json")
        graph = read(CAPTURE / "metadata" / f"{index}.json")
        prepared = Path(inp["specsRepo"])
        isolated = OUT / "sources" / str(index)
        isolated.mkdir(parents=True, exist_ok=True)
        project = inp["project"]["sourcePath"]
        tracked = git(prepared, "ls-tree", "-r", "--name-only", SPECS, "--", project).decode("utf-8").splitlines()
        paths = {p for p in tracked if p.endswith(".tsp") or Path(p).name in ("tspconfig.yaml", "package.json")}
        paths |= {item["path"] for item in graph["inputFiles"]}
        source_receipts = []
        for name in sorted(paths):
            blob = git(prepared, "show", f"{SPECS}:{name}")
            target = isolated.joinpath(*name.split("/"))
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(blob)
            source_receipts.append({"path": name, "frozenGitRawSha256": digest(blob),
                                    "compiledTextSha256": digest(compiled_text(blob)),
                                    "bom": blob.startswith(b"\xef\xbb\xbf"), "bytes": len(blob)})
        by_path = {item["path"]: item for item in source_receipts}
        for expected in graph["inputFiles"]:
            actual = by_path[expected["path"]]
            assert actual["compiledTextSha256"] == expected["sha256"], expected["path"]
            actual["originalCapturedSourceTextSha256"] = expected["sha256"]
        # Retain the prepared runtime manifest without installing or mutating
        # anything in its checkout. Per-package junctions preserve real peers.
        (isolated / "package.json").write_bytes((prepared / "package.json").read_bytes())
        packages = []
        for package in old["packages"]:
            entrypoint = Path(package["entrypoint"])
            assert digest(entrypoint.read_bytes()) == package["sha256"], package["name"]
            target = package_root(entrypoint, package["name"])
            link = isolated / "node_modules"
            for segment in package["name"].split("/"):
                link /= segment
            link.parent.mkdir(parents=True, exist_ok=True)
            if not link.exists():
                command = f"New-Item -ItemType Junction -Path '{str(link).replace(chr(39), chr(39)*2)}' -Target '{str(target).replace(chr(39), chr(39)*2)}' | Out-Null"
                subprocess.run(["pwsh", "-NoProfile", "-Command", command], check=True, capture_output=True)
            assert link.resolve() == target.resolve()
            files = []
            for path in sorted(target.rglob("*")):
                if path.is_file() and path.suffix in (".js", ".mjs", ".tsp", ".json") and "node_modules" not in path.relative_to(target).parts:
                    files.append({"path": str(path.relative_to(target)).replace("\\", "/"),
                                  "sha256": digest(path.read_bytes())})
            packages.append({**package, "packageRoot": str(target), "isolatedLink": str(link),
                             "manifestSha256": digest((target / "package.json").read_bytes()),
                             "closureFiles": files})
        compiler = next(p for p in packages if p["name"] == "@typespec/compiler")
        assert compiler["version"] == "1.18.1"
        rule = Path(next(p["packageRoot"] for p in packages if p["name"] == "@azure-tools/typespec-azure-core")) / "dist" / "src" / "rules" / "require-docs.js"
        verification = read(ROOT / "preflight-runtime-verification.json")
        assert digest(rule.read_bytes()) == verification["documentationRuleSha256"]
        receipt = {"index": index, "project": project, "status": "source-and-package-prerequisites-passed",
                   "sourceSpecs": SPECS, "isolatedSpecsRepo": str(isolated), "originalSpecsRepo": str(prepared),
                   "hashBasis": "Historical capture-metadata.mjs:309 hashes compiler SourceFile.text. UTF8 BOM is stripped by pinned NodeHost; line endings are not normalized.",
                   "originalInputSha256": digest((CAPTURE / "inputs" / f"{index}.json").read_bytes()),
                   "originalResultSha256": digest((CAPTURE / "results" / f"{index}.json").read_bytes()),
                   "originalMetadataSha256": digest((CAPTURE / "metadata" / f"{index}.json").read_bytes()),
                   "originalCompiledSpecFiles": len(graph["inputFiles"]), "materializedFrozenFiles": source_receipts,
                   "packages": packages, "documentationRuleSha256": digest(rule.read_bytes()),
                   "rawGitBytesPreserved": True, "noSharedMutations": True, "noInstalls": True}
        write(OUT / "setup" / f"{index}.json", receipt)
        receipts.append({"index": index, "status": receipt["status"], "sourceFiles": len(graph["inputFiles"]),
                         "frozenFiles": len(source_receipts), "packages": len(packages)})
        assert time.monotonic() - started < 1200
    write(OUT / "setup.json", {"setupBudgetSeconds": 1200, "elapsedSeconds": time.monotonic() - started,
                              "projects": receipts, "status": "passed"})
    print(json.dumps(receipts, indent=2))


if __name__ == "__main__":
    main()
