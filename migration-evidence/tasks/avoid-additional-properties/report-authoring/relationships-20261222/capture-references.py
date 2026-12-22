"""Reproduce the four reference closures from the recovered, sealed dataset."""

import argparse
import collections
import hashlib
import json
import pathlib
import posixpath
import urllib.parse


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", type=pathlib.Path, required=True)
    parser.add_argument("--baseline", type=pathlib.Path, required=True)
    parser.add_argument("--output", type=pathlib.Path, required=True)
    args = parser.parse_args()
    assert not args.output.exists()
    digest = lambda data: hashlib.sha256(data).hexdigest()
    baseline_bytes = args.baseline.read_bytes()
    assert digest(baseline_bytes) == "b020ed9a5107a729553875838d0d7e0f8dcf116178199eb2c10eda548802d78a"
    hashes = {x["file"].replace("\\", "/"): x["sha256"] for x in json.loads(baseline_bytes)["files"]}
    metadata_bytes = (args.dataset / "_meta.json").read_bytes()
    assert digest(metadata_bytes) == "a148f7958f9f4917eada68bc6116e01b35cc31bf8b3c983cbae66af97321a44b"
    metadata = json.loads(metadata_bytes)
    cache = {}

    def document(filename):
        if filename not in cache:
            data = (args.dataset / filename).read_bytes()
            assert digest(data) == hashes[filename], filename
            cache[filename] = json.loads(data)
        return cache[filename]

    def references(value, pointer=()):
        if isinstance(value, dict):
            if isinstance(value.get("$ref"), str):
                yield list(pointer), value["$ref"]
            for key, child in value.items():
                yield from references(child, pointer + (key,))
        elif isinstance(value, list):
            for index, child in enumerate(value):
                yield from references(child, pointer + (index,))

    proofs = []
    for project in metadata["projects"]:
        if project["sourcePath"].split("/")[-1] not in {"Compute", "ComputeDisk", "ComputeGallery", "BatchPricingsAPI"}:
            continue
        queue = collections.deque()
        seen, failures, witnesses = set(), [], []
        for filename in project["swaggerFiles"]:
            for pointer, ref in references(document(filename)):
                queue.append((filename, ref, {"file": filename, "path": pointer, "ref": ref}))
        while queue:
            source, ref, origin = queue.popleft()
            parts = urllib.parse.urlsplit(ref)
            if parts.scheme or parts.netloc:
                failures.append(ref)
                continue
            filename = (
                posixpath.normpath(posixpath.join(posixpath.dirname(source), urllib.parse.unquote(parts.path)))
                if parts.path else source
            )
            fragment = urllib.parse.unquote(parts.fragment)
            key = filename, fragment
            if key in seen:
                continue
            seen.add(key)
            if filename.startswith("../") or not (args.dataset / filename).is_file():
                failures.append(filename + "#" + fragment)
                continue
            value = document(filename)
            try:
                for token in fragment.lstrip("/").split("/") if fragment else []:
                    value = value[int(token)] if isinstance(value, list) else value[token.replace("~1", "/").replace("~0", "~")]
            except (KeyError, IndexError, ValueError, TypeError):
                failures.append(filename + "#" + fragment)
                continue
            if (
                "common-types/v1/common.json" in filename
                and fragment in {"/definitions/CloudError", "/definitions/UserAssignedIdentities"}
            ) or fragment == "/definitions/Extension":
                witnesses.append({"targetFile": filename, "fragment": fragment, "incoming": origin})
            for pointer, nested in references(value):
                queue.append((filename, nested, {"file": filename, "within": fragment, "path": pointer, "ref": nested}))
        proofs.append({
            "project": project["sourcePath"],
            "rootFiles": [{"file": name, "sha256": hashes[name]} for name in project["swaggerFiles"]],
            "method": "Resolve every reference anywhere in each selected root, then recursively only referenced dependency fragments. No external file is included wholesale.",
            "visitedReferenceTargets": len(seen),
            "unresolvedReferences": sorted(set(failures)),
            "sharedUserAssignedIdentitiesReferenced": any(
                fragment == "/definitions/UserAssignedIdentities" and name.endswith("/common-types/v1/common.json")
                for name, fragment in seen
            ),
            "witnesses": witnesses,
        })
    args.output.write_text(json.dumps(proofs, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
