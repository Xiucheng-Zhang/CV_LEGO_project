"""How many of an original's features a redesign keeps.

Each original gets one list of facts about how it looks. Which facts: those that a description of the original limited
to 50 words mentions. A model writes that description from the original's pictures, and a second request, which sees
only the description, rewrites it one fact per line: a part of the model, or one thing about a part (how many, its
colour, its shape, its size or place next to another part). The list is made once and then frozen. A redesign is
scored by asking, for every line, whether it is true of the redesign; the score is the share of lines that are.

Steps (run from budget/ with ../.venv-brick/bin/python). No step calls a model unless it is given --send; without it
the step writes what it would send and stops. --fake answers by chance instead, to test the scripts; what it
writes goes to data/features_fake and to features_fake/ folders, never where real lists and answers are kept.

    features.py views  --tag T                eight pictures of every original and every design of a set of runs
    features.py draft  --tag T [--send]       the description of each original, then its list (two requests each)
    features.py filter --tag T [--send]       the list is asked on the original itself; lines answered no are dropped
    (a person reads the description and data/features/<file>/list.json and deletes lines that should not be there)
    features.py freeze --tag T                the list is final from here on
    features.py judge  --tag T [--send]       every design of the runs is asked the list of its original
    features.py score  --tags T1 T2 ...       table: mean score per set of runs and level

Files:
    data/features/<file>/views/0..7.png          the original
    data/features/<file>/draft/describe/         the description: what was sent, reply.txt
    data/features/<file>/draft/decompose/        its rewriting as a list; draft/list.json is the list read from it
    data/features/<file>/filter/                 what was sent and what came back
    data/features/<file>/list.json               {"status": draft | filtered | frozen, "lines": [{"id", "text", "of"}]}
                                                 "of" is the id of the line a line hangs under, or null
    <runs>/<tag>/<file>/<level>/views/0..7.png   a design
    <runs>/<tag>/<file>/<level>/features/        what was sent, what came back, answers.json

Score: a line counts when it was answered yes and every line it hangs under was answered yes too. `flat` in answers.json is the plain share of yes.
"""

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import ask as A
from outside import EVALUATION_ANGLES as ANGLES
import task as T

ROOT = T.ROOT
RUNS = T.DATA / "budget_runs"
FEATURES = T.DATA / "features"     # lists and what was sent; data/features_fake under --fake
ORIGINAL_VIEWS = T.DATA / "features"
BLENDER = T.BLENDER
LEVELS = [lv for lv, _ in T.LEVELS]

WORDS = 50   # the length limit of the description: the one number that decides how much goes into a list

DESCRIBE = """The eight pictures show one LEGO model from different sides.

Describe how this model looks to someone who cannot see it, in at most {words} words. Describe the thing the model depicts, not the bricks it is built from, and mention only what can be seen in the pictures. Use everyday words, and give sizes by comparison with another part of the model.

Reply with the description only.
"""

DECOMPOSE = """Below is a description of a LEGO model.

Rewrite it as a list of facts, one fact per line, and never two facts in one line. Use only what the description says, and leave nothing of it out.

1. The model has <a part>.
1.1. <One thing about that part: how many there are, or its color, or its shape, or its size or place compared with another part.>
1.2. <Another thing about that part.>
2. <The next part, or one fact about the model as a whole.>

Give a part a line of its own only if a model could lack that part. Otherwise state what is said about it as a fact about the part it belongs to.

Description:
{description}

Reply with the list only.
"""

JUDGE = """The eight pictures show one LEGO model from different sides.

For each numbered statement below, decide whether it is true of this model. Use the pictures together: a feature need not be visible in every picture. Judge only what you can see. A part counts as present only if it is recognizable as that part.

Answer yes if the pictures support the statement and no if they do not. You must choose one of the two for every statement.

{statements}

End your reply with exactly {n} lines, one per statement:
<number>: <yes|no>
"""


# ---------------------------------------------------------------- pictures

def render_views(ldr: Path, out: Path) -> bool:
    """Eight pictures of a model file, out/0.png .. 7.png. The same renderer and angles for originals and designs."""
    if all((out / f"{k}.png").exists() for k in range(len(ANGLES))):
        return True
    if not ldr.exists():
        return False
    with tempfile.TemporaryDirectory(prefix="budget-views-") as tmp:
        p = subprocess.run([BLENDER, "-b", "-P", str(ROOT / "render_omr.py"), "--", "--model", str(ldr), "--out", tmp,
                            "--no-steps", "--no-lines", "--angles", ";".join(f"{az},{el}" for az, el in ANGLES)],
                           capture_output=True, encoding="utf-8", errors="replace", cwd=ROOT)
        made = [Path(tmp) / "final" / f"angle_{k}.png" for k in range(len(ANGLES))]
        if not all(m.exists() for m in made):
            out.mkdir(parents=True, exist_ok=True)
            (out / "blender.log").write_text(p.stdout[-4000:] + "\n--- stderr\n" + p.stderr[-4000:], encoding="utf-8")
            return False
        out.mkdir(parents=True, exist_ok=True)
        for k, m in enumerate(made):
            shutil.move(m, out / f"{k}.png")
    return True


def pictures(folder: Path) -> list:
    return [folder / f"{k}.png" for k in range(len(ANGLES))]


def original_ldr(file: str) -> Path:
    return T.DATA / "originals" / file / "final.ldr"


def design_dir(tag: str, file: str, level: str) -> Path:
    return RUNS / tag / file / level


def designs(tag: str, files: list, levels: list) -> list:
    """(file, level) of every finished, legal design of a set of runs."""
    out = []
    for f in files:
        for lv in levels:
            r = design_dir(tag, f, lv) / "result.json"
            if r.exists() and (json.load(open(r)).get("judge") or {}).get("ok"):
                out.append((f, lv))
    return out


# ---------------------------------------------------------------- lists

def parse_list(reply: str) -> list:
    """The model's list as lines {"id", "text", "of"}. A line numbered "3.2." hangs under line "3.", "3.2.1." under
    "3.2."; a line whose upper line is missing stands on its own. Ids are renumbered in order."""
    lines, new_id, count = [], {}, {}
    for raw in reply.splitlines():
        m = re.match(r"^\s*(\d+(?:\.\d+)*)[.):]?\s+(\S.*?)\s*$", raw)
        if not m or m.group(1) in new_id:
            continue
        old, text = m.groups()
        parent = new_id.get(old.rpartition(".")[0]) if "." in old else None
        count[parent] = count.get(parent, 0) + 1
        new_id[old] = f"{parent}.{count[parent]}" if parent else str(count[parent])
        lines.append({"id": new_id[old], "text": text, "of": parent})
    return lines


def list_hash(lines: list) -> str:
    return hashlib.sha256(json.dumps([[x["id"], x["text"], x["of"]] for x in lines]).encode()).hexdigest()[:16]


def read_list(file: str, where: str = "list.json") -> dict | None:
    p = FEATURES / file / where
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def write_list(file: str, status: str, lines: list, where: str = "list.json", **more) -> None:
    p = FEATURES / file / where
    p.parent.mkdir(parents=True, exist_ok=True)
    json.dump({"file": file, "status": status, "hash": list_hash(lines), **more, "lines": lines}, open(p, "w", encoding="utf-8"),
              indent=1, ensure_ascii=False)


# ---------------------------------------------------------------- asking and scoring

def judge_text(lines: list) -> str:
    statements = "\n".join(f"{k}. {x['text']}" for k, x in enumerate(lines, 1))
    return JUDGE.format(statements=statements, n=len(lines))


def parse_answers(reply: str, n: int) -> list | None:
    """The yes / no of statements 1..n, or None when one is missing. The last answer given to a number counts."""
    got = {}
    for raw in (reply or "").splitlines():
        m = re.match(r"^[\s*>`-]*(\d+)\s*[:.]\s*\**\s*(yes|no)\b", raw, re.I)
        if m:
            got[int(m.group(1))] = m.group(2).lower() == "yes"
    return [got[k] for k in range(1, n + 1)] if all(k in got for k in range(1, n + 1)) else None


def kept(lines: list, answers: dict) -> dict:
    """Which lines count: answered yes, and so was every line they hang under. Lines come upper line first."""
    ok = {}
    for x in lines:
        ok[x["id"]] = bool(answers[x["id"]] and (x["of"] is None or ok.get(x["of"], False)))
    return ok


def send(a, text: str, images: list, keep: Path, fake_reply):
    """One request: sent (--send), answered by chance (--fake), or only written down. Returns the reply or None."""
    if a.send:
        res = A.ask(text, images, keep, model=a.model, effort=a.effort)
        return res["reply"] if res["status"] == "ok" else None
    if a.fake:
        return A.fake(text, images, keep, fake_reply())["reply"]
    A.write_request(keep, text, images)
    return None


FAKE_DESCRIPTION = "A white body on four wheels, longer than it is tall."
FAKE_LIST = "1. The model has a body.\n1.1. The body is white.\n2. The model has wheels.\n2.1. There are four wheels.\n3. The model is longer than it is tall.\n"


def fake_answers(lines: list, seed: str) -> str:
    return "\n".join(f"{k}: {A.coin(f'{seed}/{k}')}" for k in range(1, len(lines) + 1))


# ---------------------------------------------------------------- steps

def files_of(a) -> list:
    if a.files:
        return a.files
    if not a.tag:
        sys.exit("Specify a run with --tag or select originals with --files.")
    run = RUNS / a.tag
    if not run.is_dir():
        available = sorted(d.name for d in RUNS.iterdir() if d.is_dir() and any(d.glob("*/facts.json"))) if RUNS.is_dir() else []
        sys.exit(f"Run tag {a.tag!r} was not found in {RUNS}. Available tags: {', '.join(available) or 'none'}.")
    return sorted(d.name for d in run.iterdir() if (d / "facts.json").exists())


def each(a, jobs, fn) -> list:
    with ThreadPoolExecutor(max_workers=a.jobs) as ex:
        return list(ex.map(fn, jobs))


def cmd_views(a) -> None:
    files = files_of(a)
    jobs = [("original " + f, original_ldr(f), ORIGINAL_VIEWS / f / "views") for f in files]
    if a.tag:
        jobs += [(f"{a.tag} {f} {lv}", design_dir(a.tag, f, lv) / "judge" / "model.ldr", design_dir(a.tag, f, lv) / "views")
                 for f, lv in designs(a.tag, files, a.levels)]
    todo = [j for j in jobs if not all(p.exists() for p in pictures(j[2]))]
    print(f"{len(jobs)} models, {len(todo)} to render")
    if any(ldr.exists() for _, ldr, _ in todo) and not shutil.which(BLENDER):
        sys.exit(f"Blender executable not found ({BLENDER!r}). Add Blender to PATH or set BLENDER to its full executable path.")
    bad = [name for name, ok in zip((j[0] for j in todo), each(a, todo, lambda j: render_views(j[1], j[2]))) if not ok]
    print("failed:", bad if bad else "none")


def need_views(folder: Path, what: str) -> list:
    if not all(p.exists() for p in pictures(folder)):
        sys.exit(f"no pictures of {what}: run `features.py views` first")
    return pictures(folder)


def report(name: str, n_sent: int, a, example: Path | None) -> None:
    how = "sent" if a.send else "answered by chance (--fake)" if a.fake else "written down, not sent"
    print(f"{name}: {n_sent} requests {how}")
    if example and not a.send:
        print(f"--- one request: {example}/prompt.txt, pictures in {example}/images.json")


def cmd_draft(a) -> None:
    done, example = 0, None
    for f in files_of(a):
        if (read_list(f) or {}).get("status") == "frozen" and not a.redo:
            continue
        keep = FEATURES / f / a.draft_name
        if (keep / "list.json").exists() and not a.redo:
            continue
        views = need_views(ORIGINAL_VIEWS / f / "views", f)
        said = keep / "describe" / "reply.txt"
        if not said.exists() or a.redo:
            send(a, DESCRIBE.format(words=WORDS), views, keep / "describe", lambda: FAKE_DESCRIPTION)
            done, example = done + 1, example or keep / "describe"
        if not said.exists():
            continue   # nothing was sent: the second request needs the description
        description = said.read_text(encoding="utf-8").strip()
        reply = send(a, DECOMPOSE.format(description=description), [], keep / "decompose", lambda: FAKE_LIST)
        done += 1
        if reply:
            write_list(f, "draft", parse_list(reply), where=f"{a.draft_name}/list.json", description=description,
                       words=len(description.split()))
    report("draft", done, a, example)


def cmd_filter(a) -> None:
    done, example = 0, None
    for f in files_of(a):
        if read_list(f) and not a.redo:
            continue
        draft = read_list(f, f"{a.draft_name}/list.json")
        if not draft:
            print(f"{f}: no draft yet")
            continue
        lines, keep = draft["lines"], FEATURES / f / "filter"
        reply = send(a, judge_text(lines), need_views(ORIGINAL_VIEWS / f / "views", f), keep, lambda: fake_answers(lines, f))
        done, example = done + 1, example or keep
        ans = parse_answers(reply, len(lines)) if reply else None
        if ans is None:
            continue
        ok = kept(lines, {x["id"]: v for x, v in zip(lines, ans)})
        json.dump([x for x in lines if not ok[x["id"]]], open(keep / "removed.json", "w", encoding="utf-8"),
                  indent=1, ensure_ascii=False)
        write_list(f, "filtered", [x for x in lines if ok[x["id"]]], draft_hash=draft["hash"],
                   **{k: draft[k] for k in ("description", "words") if k in draft})
    report("filter", done, a, example)


def cmd_freeze(a) -> None:
    for f in files_of(a):
        cur = read_list(f)
        if not cur:
            print(f"{f}: no list")
            continue
        lines, ids = [], set()
        for x in cur["lines"]:   # a line was deleted: the lines under it go too
            if x["of"] is None or x["of"] in ids:
                lines.append(x)
                ids.add(x["id"])
        write_list(f, "frozen", lines, **{k: cur[k] for k in ("draft_hash", "description", "words") if k in cur})
        print(f"{f}: frozen, {len(lines)} lines")


def cmd_judge(a) -> None:
    files = files_of(a)
    jobs = []
    for f, lv in designs(a.tag, files, a.levels):
        cur = read_list(f)
        if not cur or (cur["status"] != "frozen" and not a.allow_unfrozen):
            continue
        keep = design_dir(a.tag, f, lv) / ("features" + (f"_{a.name}" if a.name else ""))
        if (keep / "answers.json").exists() and not a.redo:
            continue
        jobs.append((f, lv, cur, keep))
    missing = sorted({f for f in files if not read_list(f) or (read_list(f)["status"] != "frozen" and not a.allow_unfrozen)})
    if missing:
        print(f"no frozen list for {len(missing)} originals: {' '.join(missing[:8])}{' ...' if len(missing) > 8 else ''}")

    def one(job):
        f, lv, cur, keep = job
        lines = cur["lines"]
        text, had = judge_text(lines), keep / "reply.txt"
        reply = None
        if had.exists() and not a.redo and (keep / "prompt.txt").exists() and (keep / "prompt.txt").read_text(encoding="utf-8", errors="replace") == text:
            reply = had.read_text(encoding="utf-8")  # this request was answered before
        if not reply or parse_answers(reply, len(lines)) is None:
            reply = send(a, text, need_views(design_dir(a.tag, f, lv) / "views", f"{a.tag} {f} {lv}"), keep,
                         lambda: fake_answers(lines, f"{a.tag}/{f}/{lv}/{a.name}"))
        ans = parse_answers(reply, len(lines)) if reply else None
        if ans is None:
            return reply is not None   # sent but unusable
        answers = {x["id"]: v for x, v in zip(lines, ans)}
        ok = kept(lines, answers)
        json.dump({"file": f, "level": lv, "tag": a.tag, "list": cur["hash"], "lines": len(lines),
                   "kept": sum(ok.values()), "score": sum(ok.values()) / len(lines), "flat": sum(ans) / len(lines),
                   "answers": answers}, open(keep / "answers.json", "w"), indent=1)
        return False

    unusable = sum(each(a, jobs, one))
    report("judge", len(jobs), a, jobs[0][3] if jobs else None)
    if unusable:
        print(f"{unusable} replies could not be read (kept in their features/ folder; run again with --redo for those)")


def cmd_score(a) -> None:
    name = "features" + (f"_{a.name}" if a.name else "")
    table = {}
    for tag in a.tags:
        for p in (RUNS / tag).glob(f"*/*/{name}/answers.json"):
            r = json.load(open(p))
            table.setdefault(tag, {}).setdefault(r["level"], {})[r["file"]] = r
    levels = [lv for lv in LEVELS if any(lv in table.get(t, {}) for t in a.tags)]
    print("share of the original's lines kept; only originals scored in every listed set of runs at that level\n")
    print(f"{'runs':22s}" + "".join(f"{lv:>16s}" for lv in levels))
    out = {}
    for tag in a.tags:
        row = []
        for lv in levels:
            common = set.intersection(*[set(table.get(t, {}).get(lv, {})) for t in a.tags])
            vals = [table[tag][lv][f]["score"] for f in sorted(common)]
            out.setdefault(tag, {})[lv] = {"n": len(vals), "mean": sum(vals) / len(vals) if vals else None}
            row.append(f"{sum(vals) / len(vals):>10.3f} ({len(vals):2d})" if vals else f"{'-':>16s}")
        print(f"{tag:22s}" + "".join(row))
    if a.out:
        json.dump(out, open(a.out, "w"), indent=1)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("step", choices=("views", "draft", "filter", "freeze", "judge", "score"))
    ap.add_argument("--tag", help="a set of runs under data/budget_runs")
    ap.add_argument("--tags", nargs="+", default=[], help="for score: the sets of runs to put in the table")
    ap.add_argument("--files", nargs="+", default=[], help="originals; default: every original of --tag")
    ap.add_argument("--levels", default=",".join(lv for lv in LEVELS if lv != "full"))
    ap.add_argument("--name", default="", help="a second round of judging kept apart from the first (e.g. r2)")
    ap.add_argument("--draft-name", default="draft", help="a second draft of the lists kept apart from the first")
    ap.add_argument("--send", action="store_true", help="call the model; without it nothing is sent")
    ap.add_argument("--fake", action="store_true", help="answers by chance, no model: to test the scripts")
    ap.add_argument("--allow-unfrozen", action="store_true", help="judge with lists that are not frozen (testing only)")
    ap.add_argument("--redo", action="store_true")
    ap.add_argument("--model", default="gpt-6-astra")
    ap.add_argument("--effort", default="high")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--out", help="for score: also write the table to this file")
    a = ap.parse_args()
    a.levels = [lv for lv in a.levels.split(",") if lv]
    if a.send and a.fake:
        sys.exit("--send and --fake cannot be used together")
    if a.step != "score" and not (a.tag or a.files):
        sys.exit("give --tag or --files")
    if a.step == "judge" and not a.tag:
        sys.exit("judge needs --tag")
    if a.fake:   # chance answers never land where real lists and answers are kept
        global FEATURES
        FEATURES = T.DATA / "features_fake"
        a.name = "fake" + a.name
    globals()["cmd_" + a.step](a)


if __name__ == "__main__":
    main()
