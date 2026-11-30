"""The checks of the redesign task. One function, used twice: by the agent's `validate` command while it works, and
by the official judging afterwards, so the two can never disagree.

    BRICKAGENT_SET=<parts.json> python checks.py WORKSPACE --limit N [--flat out.ldr]

WORKSPACE holds build.py. The model is built from it once; that one object is checked, exported to
WORKSPACE/model.mpd and, with --flat, written as a flat LDraw file for rendering.

The verdict is BrickAgent's own (scripts/verify.py of BrickAgent, MIT, copied unchanged into brickagent_scripts/:
inventory, exact joins, collisions, stability) plus two rules of ours: at most N pieces, one connected object.
The report names each check separately, the way BrickWright's validator does:
    {"ok": bool, "pieces": int, "limit": int, "checks": [{"name", "passed", "detail"}, ...]}
`passed` is null for a check that could not be run (stability is not simulated while parts collide).

build.py is code written by the agent: run this inside a sandbox (run_pilot.py does).
"""

import argparse
import hashlib
import json
import os
import re
import sys
import time
import traceback
from contextlib import redirect_stdout
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "brickagent_scripts"))

CHECKS = ("build", "pieces", "inventory", "joins", "collisions", "stability", "connected")
HEAD = re.compile(r"^(\d+) parts; (\d+) collision pairs; (\d+) connected components")


def _clip(lines, n=14, width=500) -> str:
    lines = [ln[:width] for ln in lines]
    return "\n".join(lines[:n] + ([f"... {len(lines) - n} more"] if len(lines) > n else []))


def _loose_parts(model, limit=6) -> list:
    """The parts outside the largest connected group, group by group."""
    import brickagent as b

    flat = b.parts(model)
    groups = sorted(b.connections(model).components, key=len, reverse=True)[1:]
    out = []
    for g in groups[:limit]:
        names = ", ".join(f"#{i} {flat[i].stem}" for i in list(g)[:limit])
        out.append(f"separate group of {len(g)}: {names}" + (", ..." if len(g) > limit else ""))
    return out + ([f"... {len(groups) - limit} more groups"] if len(groups) > limit else [])


def judge(work: Path, limit: int, flat: Path | None = None) -> dict:
    import brickagent as b
    import verify as ba

    t0 = time.perf_counter()
    work = Path(work).resolve()
    flat = Path(flat).resolve() if flat else None
    os.environ["BRICKAGENT_SET"] = str(Path(os.environ["BRICKAGENT_SET"]).resolve())
    checks = {name: {"name": name, "passed": None, "detail": None} for name in CHECKS}
    out = {"ok": False, "pieces": None, "limit": limit}
    source = work / "build.py"
    if not source.exists():
        checks["build"].update(passed=False, detail="build.py is missing")
        return dict(out, checks=list(checks.values()), seconds=round(time.perf_counter() - t0, 2))
    out["build_sha256"] = hashlib.sha256(source.read_bytes()).hexdigest()

    built = {}
    first = ba.rebuild

    def once(w):  # verify.py rebuilds the model itself; hand it the one we already built
        if "model" not in built:
            built["model"] = first(w)
        return built["model"]

    ba.rebuild = once
    try:
        os.chdir(work)
        with redirect_stdout(sys.stderr):  # stdout is kept for the report
            model = once(work)
            b.write(model, work / "model.mpd")
        checks["build"]["passed"] = True
    except (Exception, SystemExit):
        tb = traceback.format_exc().splitlines()
        start = next((i for i, ln in enumerate(tb) if str(source) in ln), max(0, len(tb) - 12))  # skip our own frames
        checks["build"].update(passed=False, detail=_clip(tb[start:][-14:]))
        return dict(out, checks=list(checks.values()), seconds=round(time.perf_counter() - t0, 2))

    rep = ba.verify(work, "alt-build")
    errors = [e for e in rep["errors"] if not re.match(r"^\d+ parts outside", e)]
    n = rep.get("parts")
    out.update(pieces=n, distinct_parts=rep.get("distinct_parts"))
    if n is not None:
        checks["pieces"].update(passed=1 <= n <= limit, detail=f"{n} pieces, limit {limit}")

    four = ("inventory", "joins", "collisions", "stability")
    if rep.get("full_default_check") == "passed":
        for k in four:
            checks[k]["passed"] = True
    elif rep.get("full_default_check") == "failed":
        body = next((e.split(": ", 1)[1] for e in errors if ": " in e and HEAD.match(e.split(": ", 1)[1])), None)
        if body is not None:
            errors = [e for e in errors if ": " not in e or e.split(": ", 1)[1] != body]
            head, *issues = body.split("\n")
            found = {k: [] for k in four}
            for ln in issues:
                if ln.startswith(("collision:", "pairs by part:")):
                    found["collisions"].append(ln)
                elif ln.startswith("stock:"):
                    found["inventory"].append(ln)
                elif ln.startswith(("unstable component", "ground y=")):
                    found["stability"].append(ln)
                else:
                    found["joins"].append(ln)
            for k in four:
                checks[k].update(passed=not found[k], detail=_clip(found[k]) or None)
            pairs = int(HEAD.match(head).group(2))
            if pairs:
                checks["collisions"]["detail"] = _clip([f"{pairs} collision pairs", *found["collisions"]])
                if "stability not simulated" in head:
                    checks["stability"].update(passed=None, detail="not simulated until the collisions are resolved")

    k = rep.get("connected_components")
    if k is not None:
        detail = None
        if k != 1:
            detail = _clip([f"{k} connected components, sizes {rep['component_sizes'][:12]}", *_loose_parts(model)])
        checks["connected"].update(passed=k == 1, detail=detail)

    rows = list(checks.values())
    if errors:  # anything BrickAgent's validator reported that is none of the above
        rows.append({"name": "other", "passed": False, "detail": _clip(errors)})
    out["ok"] = all(c["passed"] is True for c in rows)
    if flat is not None and n:
        try:
            b.write(model, flat)
        except Exception as exc:  # noqa: BLE001
            out["flat_error"] = f"{type(exc).__name__}: {exc}"
    return dict(out, checks=rows, seconds=round(time.perf_counter() - t0, 2), brickagent=rep)


def public(report: dict) -> dict:
    """The report without BrickAgent's raw record (what the agent is shown)."""
    return {k: v for k, v in report.items() if k != "brickagent"}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("workspace", type=Path)
    ap.add_argument("--limit", type=int, required=True)
    ap.add_argument("--flat", type=Path)
    a = ap.parse_args()
    work = a.workspace.resolve()
    report = judge(work, a.limit, a.flat)
    (work / "validation.json").write_text(json.dumps(report, indent=1) + "\n")
    print(json.dumps(public(report), indent=1))
    return int(not report["ok"])


if __name__ == "__main__":
    raise SystemExit(main())
