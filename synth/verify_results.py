"""Verify saved result files against a report_results.py manifest, without writing files."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import stat
import sys

STATES = ("ok", "missing", "not_file", "unreadable", "size_mismatch", "hash_mismatch")


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON key in manifest: {key!r}")
        result[key] = value
    return result


def read_manifest(path):
    with Path(path).open(encoding="utf-8") as stream:
        manifest = json.load(stream, object_pairs_hook=unique_object)
    if not isinstance(manifest, dict) or type(manifest.get("schema_version")) is not int \
            or manifest["schema_version"] != 1:
        raise ValueError("Expected a manifest with schema_version 1")
    files = manifest.get("files")
    if not isinstance(files, list) or not files:
        raise ValueError("Manifest must contain a nonempty 'files' list")
    entries = {}
    for item in files:
        if not isinstance(item, dict):
            raise ValueError("Every manifest file entry must be an object")
        name = item.get("file")
        if not isinstance(name, str) or not name.endswith(".json") \
                or any(char in name for char in ("/", "\\", ":", "\0")):
            raise ValueError(f"Expected a direct .json filename, without path components: {name!r}")
        if name in entries:
            raise ValueError(f"Repeated filename in manifest: {name}")
        size, digest = item.get("bytes"), item.get("sha256")
        if type(size) is not int or size < 0:
            raise ValueError(f"{name}: 'bytes' must be a nonnegative integer")
        if not isinstance(digest, str) or re.fullmatch(r"[0-9a-fA-F]{64}", digest) is None:
            raise ValueError(f"{name}: 'sha256' must contain exactly 64 hexadecimal characters")
        entries[name] = dict(bytes=size, sha256=digest.lower())
    return entries


def inspect_file(path, expected):
    actual_size, actual_hash = None, None
    try:
        if not stat.S_ISREG(path.stat().st_mode):
            return "not_file", actual_size, actual_hash
        digest, actual_size = hashlib.sha256(), 0
        with path.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(chunk)
                actual_size += len(chunk)
        actual_hash = digest.hexdigest()
    except FileNotFoundError:
        return "missing", None, None
    except OSError:
        return "unreadable", None, None
    # Count and hash the same bytes, rather than trusting an earlier stat size.
    if actual_size != expected["bytes"]:
        return "size_mismatch", actual_size, actual_hash
    if actual_hash != expected["sha256"]:
        return "hash_mismatch", actual_size, actual_hash
    return "ok", actual_size, actual_hash


def verify_results(directory, manifest_path):
    directory = Path(directory)
    entries = read_manifest(manifest_path)
    if not directory.is_dir():
        raise ValueError(f"Result directory does not exist or is not a directory: {directory}")
    # iterdir surfaces directory access failures; glob can hide them on some Python versions.
    actual_names = {path.name for path in directory.iterdir() if path.name.endswith(".json")}
    unexpected = sorted(actual_names - entries.keys())
    counts, files = dict.fromkeys(STATES, 0), []
    for name, expected in sorted(entries.items()):
        status, size, digest = inspect_file(directory / name, expected)
        counts[status] += 1
        files.append(dict(file=name, status=status, expected_bytes=expected["bytes"],
                          actual_bytes=size, expected_sha256=expected["sha256"], actual_sha256=digest))
    return dict(matches=counts["ok"] == len(entries) and not unexpected,
                counts=counts, files=files, unexpected_files=unexpected,
                scope="Checks source JSON bytes against the supplied manifest; does not validate "
                "answers, scores, exported tables, original media, or the manifest's authenticity.")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="directory containing the saved result JSON files")
    parser.add_argument("--manifest", type=Path, required=True, help="manifest.json from an earlier report export")
    parser.add_argument("--json", action="store_true", help="print full file details as JSON")
    args = parser.parse_args(argv)
    try:
        report = verify_results(args.directory, args.manifest)
    except (OSError, ValueError) as exc:
        if args.json:
            print(json.dumps({"error": str(exc)}))
        else:
            print(f"error: {exc}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"Manifest: {report['counts']['ok']}/{len(report['files'])} files match; "
              f"{len(report['unexpected_files'])} unexpected JSON entries")
        for item in report["files"]:
            if item["status"] != "ok":
                print(f"  {item['status']}: {item['file']}")
        for name in report["unexpected_files"]:
            print(f"  unexpected: {name}")
        print(report["scope"])
    return 0 if report["matches"] else 1


if __name__ == "__main__":
    sys.exit(main())
