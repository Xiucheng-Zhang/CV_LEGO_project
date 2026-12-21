"""Which runs read files outside their own workspace, and what. Reads the complete command logs. No model call.

    ../../.venv-brick/bin/python outside_access.py        prints per set of runs, writes ../figures/outside.json

Every path under the project folder that a command names is sorted into:
    own       the run's own folder                                   (allowed)
    tools     the Python environment and budget/agent_tools          (allowed: where `validate` and `render` live)
    list      data/features: the feature lists, descriptions and views used for scoring
    scoring   the evaluation code in budget/ (features.py, pairs.py, order.py, ...) and other harness code
    designs   another run's folder under data/budget_runs
    data      anything else under data/
A command that changes directory to the project folder, to data/ or to budget/ and goes on with relative paths is
followed by its relative paths too.
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
RUNS = ROOT / "data" / "budget_runs"
TAGS = ["pilot30_base_1", "pilot30_base_2", "pilot30_ref_1", "pilot30_ref_2", "pilot30_plan_1", "pilot30_claude",
        "pilot30_deepseek_t20"]
P = str(ROOT)
PATH = re.compile(re.escape(P) + r"[^\s'\";|)&<>,\\\]}]*")


def commands(log: Path):
    for ln in open(log, errors="replace"):
        try:
            e = json.loads(ln)
        except Exception:
            continue
        it = e.get("item") or {}
        if isinstance(it, dict) and it.get("type") == "command_execution" and e.get("type") == "item.completed":
            yield it.get("command") or ""
        msg = e.get("message")
        content = msg.get("content") if isinstance(msg, dict) else None
        for block in content if isinstance(content, list) else []:
            if isinstance(block, dict) and block.get("type") == "tool_use":
                yield " ".join(str(v) for v in (block.get("input") or {}).values())


def kind(path: str, own: str) -> str:
    rel = path[len(P):].strip("/")
    if path.startswith(own) or rel == "" :
        return "own"
    if rel.startswith((".venv-brick", "budget/agent_tools", "budget/shell", "budget/brickagent_scripts")):
        return "tools"
    if rel.startswith("data/features"):
        return "list"
    if rel.startswith("budget"):
        return "scoring"
    if rel.startswith("data/budget_runs"):
        return "own" if (P + "/" + rel).startswith(own) else "designs"
    if rel.startswith("data"):
        return "data"
    return "data"


out = {}
for tag in TAGS:
    rows = []
    for log in sorted((RUNS / tag).glob("*/*/log/events.jsonl")):
        real = log.resolve()                           # pilot30_claude is a folder of links
        own = str(real.parent.parent)
        file, level = real.parent.parent.parent.name, real.parent.parent.name
        seen = {}
        for cmd in commands(real):
            paths = PATH.findall(cmd)
            # relative paths after a cd to the project folder, data/ or budget/
            m = re.search(r"cd\s+['\"]?(" + re.escape(P) + r"(?:/data|/budget)?)/?['\"]?\s*(?:&&|;)", cmd)
            if m:
                base = m.group(1)
                for r in re.findall(r"(?<![\w/.-])((?:data|budget|features|originals|budget_runs)/[^\s'\";|)&<>,\\\]}]*|[\w-]+\.py)", cmd):
                    cand = base + "/" + r
                    if not r.endswith(".py") or (Path(cand).exists()):
                        paths.append(cand)
            for p in paths:
                k = kind(p, own)
                if k not in ("own", "tools"):
                    seen.setdefault(k, set()).add(p[len(P) + 1:])
        if seen:
            res = json.load(open(real.parent.parent / "result.json"))
            rows.append({"file": file, "level": level, "legal": bool(res["judge"].get("ok")),
                         "kinds": {k: sorted(v)[:12] for k, v in seen.items()}})
    out[tag] = rows
    n = lambda m: sum(m in r["kinds"] for r in rows)
    print(f"{tag:22s} runs that read outside: {len(rows):3d}   list {n('list')}  scoring {n('scoring')}  designs {n('designs')}  data {n('data')}")
    for r in rows:
        print("      ", r["file"], r["level"], "" if r["legal"] else "(illegal)")
        for k, v in r["kinds"].items():
            print("           ", k, v[:5])
json.dump(out, open(HERE.parent / "figures" / "outside.json", "w"), indent=1)

# Runs left out of the scores: those that read what a design is scored with or against.
#   a feature list or description (data/features), the evaluation code, or the design of another run
EVAL = re.compile(r"budget/(features\w*|pairs|blind|order\w*|ground|night_report)\.py")
excluded = {}
for tag, rows in out.items():
    for r in rows:
        why = []
        if "list" in r["kinds"]:
            why.append("list")
        if any(EVAL.search(p) for p in r["kinds"].get("scoring", [])):
            why.append("scoring code")
        if any(re.search(r"/work(/|$)|build\.py", p) for p in r["kinds"].get("designs", [])):
            why.append("another design")
        if why:
            excluded.setdefault(tag, []).append({"file": r["file"], "level": r["level"], "legal": r["legal"], "why": why})
print("\nleft out of the scores:")
for tag, rows in excluded.items():
    for r in rows:
        print("  ", tag, r["file"], r["level"], r["why"], "" if r["legal"] else "(illegal)")
json.dump(excluded, open(HERE.parent / "figures" / "excluded.json", "w"), indent=1)
