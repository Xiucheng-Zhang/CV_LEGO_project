"""The side of the request queue that runs outside the agent's sandbox (the sandbox side is client.py).

It does two things for one workspace:
  renders pictures with BrickAgent's own renderer, which needs the graphics card;
  keeps a history of what the agent checked and looked at, in a folder the agent cannot write to.

Requests are data, never commands: the only program started is BrickAgent's view.mjs (and sheet.mjs to tile its
pictures), on an existing model file, writing a .png inside the workspace. Anything else is refused.

History folder:
    calls.jsonl                      one line per request: time, kind, whether it succeeded
    NNN.build.py, NNN.report.json    the source and the report of each `validate`
    NNN.png                          each picture the agent asked for
"""

import json
import math
import os
import shutil
import subprocess
import tempfile
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
VIEWS = (30, 120, 210, 300)  # az of the four standard views, degrees
EL = 25
TILE = (800, 560)
SINGLE = (1000, 700)


def viewer_dir() -> Path:
    import brickagent

    return Path(brickagent.__file__).parent / "viewer"


def node_view(model: Path, out: Path, az, el, size, ldraw: Path) -> subprocess.CompletedProcess:
    pkg = viewer_dir().parent
    return subprocess.run(["node", str(pkg / "viewer" / "view.mjs"), str(model), str(out), str(az), str(el),
                           str(size[0]), str(size[1]), str(pkg / "_data" / "v1" / "colors.json"), str(ldraw)],
                          capture_output=True, text=True, timeout=150)


def sheet(model: Path, out: Path, ldraw: Path) -> subprocess.CompletedProcess:
    """The four standard views of a model, tiled 2 x 2 into one picture."""
    with tempfile.TemporaryDirectory(prefix="budget-sheet-") as tmp:
        tiles = []
        for k, az in enumerate(VIEWS):
            tiles.append(Path(tmp) / f"{k}.png")
            p = node_view(model, tiles[-1], az, EL, TILE, ldraw)
            if p.returncode:
                return p
        return subprocess.run(["node", str(HERE / "sheet.mjs"), str(viewer_dir()), str(out), *map(str, tiles)],
                              capture_output=True, text=True, timeout=60)


class Outside(threading.Thread):
    def __init__(self, queue: Path, work: Path, history: Path, ldraw: Path):
        super().__init__(daemon=True)
        self.queue, self.work, self.history, self.ldraw = Path(queue), Path(work).resolve(), Path(history), Path(ldraw)
        self.history.mkdir(parents=True, exist_ok=True)
        self.n = len({p.name.split('.')[0] for p in self.history.glob('[0-9][0-9][0-9].*')})
        self.stop = threading.Event()

    def run(self) -> None:
        while not self.stop.is_set():
            for req in sorted(self.queue.glob("*.json"), key=lambda p: p.stat().st_mtime):
                self.answer(req)
            time.sleep(0.05)

    def close(self) -> None:
        self.stop.set()
        self.join(timeout=200)
        for req in self.queue.glob("*.json"):  # e.g. a last `validate` record written just before the agent ended
            self.answer(req)

    def answer(self, req: Path) -> None:
        res, kind, wait = {"returncode": 1, "stderr": "request refused\n"}, "?", True
        try:
            r = json.load(open(req))
            kind, wait = str(r.get("kind")), bool(r.get("wait", True))
            res = self.handle(kind, r)
        except Exception as exc:  # noqa: BLE001
            res = {"returncode": 1, "stderr": f"{type(exc).__name__}: {exc}\n"}
        req.unlink(missing_ok=True)
        with open(self.history / "calls.jsonl", "a") as f:
            f.write(json.dumps({"t": round(time.time(), 2), "kind": kind, "ok": res["returncode"] == 0,
                                "record": res.get("record")}) + "\n")
        if wait:
            tmp = req.with_suffix(".done.tmp")
            json.dump({k: res[k] for k in ("returncode", "stderr")}, open(tmp, "w"))
            os.rename(tmp, req.with_suffix(".done"))

    def _paths(self, r: dict, model, out) -> tuple[Path, Path]:
        cwd = Path(r.get("cwd") or self.work)
        model, out = Path(model), Path(out)
        model = model if model.is_absolute() else cwd / model
        out = (out if out.is_absolute() else cwd / out).resolve()
        if not model.is_file():
            raise ValueError("the model file does not exist")
        if out.suffix != ".png" or self.work not in out.parents:
            raise ValueError("pictures can only be written as .png inside the workspace")
        return model, out

    @staticmethod
    def _angle(v) -> str:
        if v in ("", None):
            return ""
        if not math.isfinite(float(v)):
            raise ValueError("az and el must be finite degrees")
        return str(float(v))

    def handle(self, kind: str, r: dict) -> dict:
        if kind == "snapshot":
            self.n += 1
            (self.history / f"{self.n:03d}.build.py").write_text(str(r.get("source", ""))[:2_000_000])
            (self.history / f"{self.n:03d}.report.json").write_text(json.dumps(r.get("report"), indent=1)[:2_000_000])
            return {"returncode": 0, "stderr": "", "record": self.n}
        if kind == "record":  # a named record from one of the agent's commands (e.g. the score `compare` printed)
            self.n += 1
            name = "".join(ch for ch in str(r.get("name", "record")) if ch.isalnum())[:20] or "record"
            (self.history / f"{self.n:03d}.{name}.json").write_text(json.dumps(r.get("data"), indent=1)[:200_000])
            if r.get("source"):
                (self.history / f"{self.n:03d}.{name}.build.py").write_text(str(r["source"])[:2_000_000])
            return {"returncode": 0, "stderr": "", "record": self.n}
        if kind == "view":  # BrickAgent's own view(): argv as it would be given to node
            _, model, out, az, el, w, h = r["argv"][:7]
            size = (int(w), int(h))
        elif kind == "angle":
            model, out, az, el, size = r["model"], r["out"], r["az"], r["el"], SINGLE
        elif kind == "sheet":
            model, out, az, el, size = r["model"], r["out"], "", "", TILE
        else:
            raise ValueError(f"unknown request {kind!r}")
        model, out = self._paths(r, model, out)
        if not all(0 < v <= 2400 for v in size):
            raise ValueError("picture size out of range")
        out.parent.mkdir(parents=True, exist_ok=True)
        p = sheet(model, out, self.ldraw) if kind == "sheet" else node_view(model, out, self._angle(az), self._angle(el), size, self.ldraw)
        res = {"returncode": p.returncode, "stderr": p.stderr[-4000:]}
        if p.returncode == 0 and out.exists():
            self.n += 1
            shutil.copy(out, self.history / f"{self.n:03d}.png")
            res["record"] = self.n
        return res
