import argparse
import hashlib
import json
import pathlib
import zipfile


def tree_hash(entries):
    root = {}
    for entry in entries:
        parts = pathlib.PurePosixPath(entry["path"]).parts
        assert parts and ".." not in parts and not entry["path"].startswith("/")
        directory = root
        for part in parts[:-1]:
            directory = directory.setdefault(part, {})
        assert parts[-1] not in directory
        directory[parts[-1]] = entry

    def digest(directory):
        rows = []
        for name, value in directory.items():
            if {"oid", "mode", "path"} <= value.keys():
                mode, oid = value["mode"], value["oid"]
            else:
                mode, oid = "40000", digest(value)
            rows.append((name.encode("utf-8"), mode, oid))
        rows.sort(key=lambda row: row[0] + (b"/" if row[1] == "40000" else b""))
        raw = b"".join(
            mode.encode("ascii") + b" " + name + b"\0" + bytes.fromhex(oid)
            for name, mode, oid in rows
        )
        return hashlib.sha1(b"tree " + str(len(raw)).encode() + b"\0" + raw).hexdigest()

    return digest(root)


def verify(inventory, directory):
    results = {}
    for role in ["candidate", "core"]:
        record = inventory[role]
        archive = directory / record["archive"]
        assert archive.stat().st_size == record["bytes"]
        assert hashlib.sha256(archive.read_bytes()).hexdigest() == record["sha256"]
        assert tree_hash(record["entries"]) == record["tree"]
        expected = {entry["path"]: entry for entry in record["entries"] if entry["kind"] == "blob"}
        seen = set()
        with zipfile.ZipFile(archive) as source:
            for info in source.infolist():
                if info.is_dir():
                    continue
                assert info.filename in expected and info.filename not in seen
                seen.add(info.filename)
                data = source.read(info)
                oid = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
                assert oid == expected[info.filename]["oid"], info.filename
        assert seen == set(expected)
        results[role] = {"filesVerified": len(seen), "tree": record["tree"], "sha256": record["sha256"]}
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("inventory", type=pathlib.Path)
    parser.add_argument("archives", type=pathlib.Path)
    args = parser.parse_args()
    print(json.dumps(verify(json.loads(args.inventory.read_text(encoding="utf-8")), args.archives), indent=2))
