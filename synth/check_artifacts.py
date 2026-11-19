"""Check GT metadata and media file presence without rendering or calling a model."""
import argparse
import json
import math
from pathlib import Path
import stat
import sys

MODES = ("sheet", "video", "final_frame", "step_stills")


def read_steps(directory, mode):
    with (directory / "gt.json").open(encoding="utf-8") as stream:
        gt = json.load(stream)
    steps = gt.get("steps") if isinstance(gt, dict) else None
    if not isinstance(steps, list) or not steps:
        raise ValueError("gt.json must contain a nonempty 'steps' list")
    ids = []
    for step in steps:
        if not isinstance(step, dict) or type(step.get("step")) is not int or step["step"] < 0:
            raise ValueError("Every step needs a nonnegative integer 'step' ID")
        ids.append(step["step"])
        for key in ("colour", "part"):
            if not isinstance(step.get(key), str) or not step[key].strip():
                raise ValueError(f"Step {step['step']} needs a nonempty '{key}' string")
        if mode == "sheet":
            for key in ("visible_at_place", "visible_at_end"):
                value = step.get(key)
                if value is not None and (type(value) not in (int, float) or not 0 <= value <= 1
                                          or not math.isfinite(value)):
                    raise ValueError(f"Step {step['step']}: {key} must be in [0, 1] or null")
    if len(set(ids)) != len(ids):
        raise ValueError("Duplicate step IDs in gt.json")
    if mode != "sheet" and ids != list(range(len(ids))):
        raise ValueError("Evaluation media checks require step IDs 0..N-1 in list order")
    return ids


def inspect_file(path):
    try:
        info = path.stat()
        if not stat.S_ISREG(info.st_mode):
            return "not_file", None
        if not info.st_size:
            return "empty", 0
        with path.open("rb") as stream:
            stream.read(1)
        return "ok", info.st_size
    except FileNotFoundError:
        return "missing", None
    except OSError:
        return "unreadable", None


def check_artifacts(directory, mode="sheet"):
    if mode not in MODES:
        raise ValueError(f"Unknown mode: {mode}")
    directory = Path(directory)
    ids = read_steps(directory, mode)
    if mode == "video":
        paths = ["assembly.mp4"]
    elif mode == "final_frame":
        paths = [f"steps/step_{len(ids) - 1:02d}.jpg"]
    else:
        paths = [f"steps/step_{step:02d}.jpg" for step in ids]
    files = []
    for name in paths:
        status, size = inspect_file(directory / name)
        files.append(dict(file=name, status=status, bytes=size))
    return dict(mode=mode, steps=len(ids), files_ok=all(f["status"] == "ok" for f in files),
                files=files, scope="Basic metadata and nonempty readable files only; no media decoding, "
                "scene validation, or evaluator-specific question checks.")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="render directory containing gt.json")
    parser.add_argument("--for", dest="mode", choices=MODES, default="sheet")
    parser.add_argument("--json", action="store_true", help="print a machine-readable report")
    args = parser.parse_args(argv)
    try:
        report = check_artifacts(args.directory, args.mode)
    except (OSError, ValueError) as exc:
        if args.json:
            print(json.dumps({"error": str(exc)}))
        else:
            print(f"error: {exc}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        good = sum(f["status"] == "ok" for f in report["files"])
        print(f"{report['mode']}: {report['steps']} steps; {good}/{len(report['files'])} files OK")
        for item in report["files"]:
            if item["status"] != "ok":
                print(f"  {item['status']}: {item['file']}")
        print(report["scope"])
    return 0 if report["files_ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
