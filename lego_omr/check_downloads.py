"""Read-only, offline check of the MPD files referenced by data/sets.json."""
import argparse
import json
from pathlib import Path, PurePosixPath, PureWindowsPath
import stat
import sys

DATA = Path(__file__).resolve().parent / "data"
STATES = ("ok", "missing", "empty", "size_mismatch", "not_file", "unreadable")


def read_index(data_dir):
    with (data_dir / "sets.json").open(encoding="utf-8") as f:
        sets = json.load(f)
    if not isinstance(sets, list) or not sets:
        raise ValueError("sets.json must contain a nonempty list of sets")
    files, unindexed, entries = {}, [], 0
    for item in sets:
        if not isinstance(item, dict) or not isinstance(item.get("number"), str):
            raise ValueError("Each set needs a string 'number'")
        models = item.get("models", [])
        if not isinstance(models, list):
            raise ValueError(f"Set {item['number']}: 'models' must be a list")
        if not models:
            unindexed.append(item["number"])
        for model in models:
            if not isinstance(model, dict) or not isinstance(model.get("file"), str):
                raise ValueError(f"Set {item['number']}: each model needs a string 'file'")
            raw = model["file"]
            path = PurePosixPath(raw.replace("\\", "/"))
            if not path.parts or path.is_absolute() or PureWindowsPath(raw).drive or ".." in path.parts:
                raise ValueError(f"Model path must be relative to the data directory: {raw!r}")
            expected = model.get("bytes")
            if expected is not None and (type(expected) is not int or expected < 0):
                raise ValueError(f"Invalid byte count for {raw!r}")
            key = path.as_posix()
            if key in files and files[key] is not None and expected is not None and files[key] != expected:
                raise ValueError(f"Conflicting byte counts for duplicate path: {key}")
            # A repeated reference is one local file; retain a known size if available.
            if key not in files or files[key] is None:
                files[key] = expected
            entries += 1
    return sets, files, entries, unindexed


def inspect_file(path, expected):
    try:
        info = path.stat()
    except FileNotFoundError:
        return "missing", None
    except OSError:
        return "unreadable", None
    if not stat.S_ISREG(info.st_mode):
        return "not_file", None
    size = info.st_size
    if size == 0:
        return "empty", size
    if expected is not None and size != expected:
        return "size_mismatch", size
    return "ok", size


def check_downloads(data_dir=DATA):
    data_dir = Path(data_dir)
    sets, files, entries, unindexed = read_index(data_dir)
    counts = dict.fromkeys(STATES, 0)
    issues = []
    for filename, expected in files.items():
        state, actual = inspect_file(data_dir / filename, expected)
        counts[state] += 1
        if state != "ok":
            issues.append(dict(file=filename, status=state, expected_bytes=expected, actual_bytes=actual))
    return dict(
        ready=not issues and not unindexed,
        sets=len(sets), model_entries=entries, unique_files=len(files),
        duplicate_entries=entries - len(files), sizes_not_recorded=sum(v is None for v in files.values()),
        sets_without_models=unindexed, counts=counts, issues=issues,
    )


def nonnegative(value):
    value = int(value)
    if value < 0:
        raise argparse.ArgumentTypeError("must be nonnegative")
    return value


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=DATA, help="directory containing sets.json and mpd/")
    parser.add_argument("--json", action="store_true", help="print a complete JSON report instead of text")
    parser.add_argument("--max-details", type=nonnegative, default=10, help="maximum issue lines in text output")
    args = parser.parse_args(argv)
    try:
        report = check_downloads(args.data_dir)
    except (OSError, ValueError) as exc:
        if args.json:
            print(json.dumps({"error": str(exc)}))
        else:
            print(f"error: {exc}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"Index: {report['sets']} sets, {report['model_entries']} references, "
              f"{report['unique_files']} unique files ({report['duplicate_entries']} repeated references)")
        print("Files: " + ", ".join(f"{key}={value}" for key, value in report["counts"].items()))
        print(f"Without recorded size: {report['sizes_not_recorded']}; "
              f"sets without model metadata: {len(report['sets_without_models'])}")
        for issue in report["issues"][:args.max_details]:
            print(f"  {issue['status']}: {issue['file']} "
                  f"(expected bytes={issue['expected_bytes']}, actual={issue['actual_bytes']})")
        remaining = len(report["issues"]) - args.max_details
        if remaining > 0:
            print(f"  ... {remaining} more issues; use --json for all details")
        if not report["ready"]:
            print("Restore incomplete files with fetch_omr.py; review sets without model entries.")
        print("Checks cover presence and size only, not file contents or geometry.")
    return 0 if report["ready"] else 1


if __name__ == "__main__":
    sys.exit(main())
