"""Verify/download the explicit public asset allowlist and safely extract its ZIPs."""

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import stat
import urllib.request
import zipfile


def digest(file):
    value = hashlib.sha256()
    with file.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            value.update(chunk)
    return value.hexdigest()


def safe_name(name):
    path = PurePosixPath(name)
    if not re.fullmatch(r"[A-Za-z0-9._/-]+", name) or path.is_absolute() or ".." in path.parts or str(path) != name:
        raise ValueError(f"Unsafe relative name: {name!r}")
    return path


def extract(archive, inventory, destination):
    if destination.exists() or destination.is_symlink():
        raise ValueError("Extraction destination must be new")
    rows = inventory if isinstance(inventory, list) else inventory["entries"]
    expected = {}
    folded = set()
    for row in rows:
        name = row.get("path", row.get("file"))
        safe_name(name)
        if name.casefold() in folded:
            raise ValueError("Duplicate/case-colliding inventory member")
        folded.add(name.casefold())
        expected[name] = {"size": row.get("size", row.get("bytes")), "sha256": row["sha256"]}
    if sum(row["size"] for row in expected.values()) > 268435456:
        raise ValueError("Unpacked inventory exceeds256MiB")
    destination.mkdir(parents=True)
    seen = set()
    with zipfile.ZipFile(archive) as source:
        for member in source.infolist():
            name = member.filename
            safe_name(name)
            kind = stat.S_IFMT(member.external_attr >> 16)
            if member.is_dir() or kind not in (0, stat.S_IFREG) or name in seen or name not in expected:
                raise ValueError("Unexpected/duplicate/link/special ZIP member")
            seen.add(name)
            if member.file_size != expected[name]["size"]:
                raise ValueError("Member size mismatch")
            output = destination.joinpath(*PurePosixPath(name).parts)
            output.parent.mkdir(parents=True, exist_ok=True)
            if not output.resolve().is_relative_to(destination.resolve()):
                raise ValueError("Extraction escaped owned root")
            value = hashlib.sha256()
            count = 0
            with source.open(member) as original, output.open("xb") as target:
                for chunk in iter(lambda: original.read(1024 * 1024), b""):
                    count += len(chunk)
                    if count > expected[name]["size"]:
                        raise ValueError("Member exceeds declared bound")
                    value.update(chunk)
                    target.write(chunk)
            if count != expected[name]["size"] or value.hexdigest() != expected[name]["sha256"]:
                raise ValueError("Member integrity mismatch")
    if seen != set(expected):
        raise ValueError("Incomplete ZIP member inventory")
    return len(seen)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--cache", required=True, type=Path)
    parser.add_argument("--destination", required=True, type=Path)
    parser.add_argument("--receipt", required=True, type=Path)
    parser.add_argument("--download", action="store_true", help="Explicit future public-network action; no auth/environment dump.")
    args = parser.parse_args()
    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    if args.destination.exists():
        raise ValueError("Recovery destination must not exist")
    args.cache.mkdir(parents=True, exist_ok=True)
    assets = {row["name"]: row for row in manifest["assets"]}
    verified = []
    for name, row in assets.items():
        if safe_name(name).name != name:
            raise ValueError("Asset name must be a basename")
        file = args.cache / name
        if not file.exists():
            if not args.download:
                raise FileNotFoundError(f"Missing local asset {name}; use --download only when separately authorized")
            expected_url = f"https://github.com/{manifest['repository']}/releases/download/{manifest['tag']}/{name}"
            if row["url"] != expected_url:
                raise ValueError("Unexpected public asset origin")
            partial = args.cache / (name + ".partial")
            if partial.exists():
                raise ValueError("Preserve prior partial download; do not retry an uncertain operation automatically")
            request = urllib.request.Request(expected_url, headers={"User-Agent": "typespec-evidence-recovery"})
            with urllib.request.urlopen(request) as response, partial.open("xb") as output:
                if not response.url.startswith("https://"):
                    raise ValueError("Non-HTTPS asset redirect")
                count = 0
                for chunk in iter(lambda: response.read(1024 * 1024), b""):
                    count += len(chunk)
                    if count > row["bytes"]:
                        raise ValueError("Asset exceeded declared size")
                    output.write(chunk)
            if partial.stat().st_size != row["bytes"] or digest(partial) != row["sha256"]:
                raise ValueError("Downloaded asset integrity mismatch; preserve partial, no automatic retry")
            partial.rename(file)
        if file.stat().st_size != row["bytes"] or digest(file) != row["sha256"]:
            raise ValueError(f"Asset mismatch: {name}")
        verified.append({"name": name, "bytes": row["bytes"], "sha256": row["sha256"]})
    args.destination.mkdir(parents=True)
    extracted = []
    for row in manifest["archives"]:
        inventory = json.loads((args.cache / row["inventory"]).read_text(encoding="utf-8"))
        count = extract(args.cache / row["name"], inventory, args.destination / row["destination"])
        extracted.append({"archive": row["name"], "entries": count, "destination": row["destination"]})
    receipt = {"status": "asset-integrity-and-extraction-verified", "networkRequested": args.download, "assets": verified, "archives": extracted, "notClaimed": "No native compilation, full regeneration or final acceptance is implied by byte extraction."}
    args.receipt.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"status": receipt["status"], "assets": len(verified), "archives": extracted}, indent=2))


if __name__ == "__main__":
    main()
