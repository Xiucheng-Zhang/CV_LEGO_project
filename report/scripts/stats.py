"""Every number the report quotes, computed from the stored runs. Calls no model.

    ../../.venv-brick/bin/python stats.py            prints the tables and writes ../figures/stats.json
"""
import json
import random
import statistics as st
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BUDGET = HERE.parent.parent / "budget"
sys.path.insert(0, str(BUDGET))
import features as F          # noqa: E402
import order as O             # noqa: E402

DATA = BUDGET.parent / "data"
RUNS = DATA / "budget_runs"
LEVELS = ["three_quarters", "half", "quarter", "eighth"]
FILES = [ln.strip() for ln in open(DATA / "pilot30.txt") if ln.strip()]
TAGS = {"gpt1": "pilot30_base_1", "gpt2": "pilot30_base_2", "ref1": "pilot30_ref_1", "ref2": "pilot30_ref_2",
        "plan": "pilot30_plan_1", "claude": "pilot30_claude", "deepseek": "pilot30_deepseek_t20"}


def boot(values, rounds=10000, seed=0):
    rng = random.Random(seed)
    m = sorted(sum(rng.choices(values, k=len(values))) / len(values) for _ in range(rounds))
    return m[int(0.025 * rounds)], m[int(0.975 * rounds)]


LISTS = {f: F.read_list(f)["lines"] for f in FILES}
# runs that read a feature list, the evaluation code or another run's design (outside_access.py): not scored
EXCLUDED = {(tag, r["file"], r["level"]) for tag, rows in json.load(open(HERE.parent / "figures" / "excluded.json")).items()
            for r in rows}
UNFILTERED = {}


def run(tag, f, lv):
    d = RUNS / tag / f / lv
    r = json.load(open(d / "result.json")) if (d / "result.json").exists() else None
    a = d / "features" / "answers.json"
    score = None
    if a.exists():
        ans = json.load(open(a))["answers"]
        lines = LISTS[f]
        if all(x["id"] in ans for x in lines):
            score = sum(F.kept(lines, ans).values()) / len(lines)
    if (tag, f, lv) in EXCLUDED:
        if score is not None:
            UNFILTERED[(tag, f, lv)] = score
        score = None
    return r, score


out = {"tags": {}}
table = {}
for key, tag in TAGS.items():
    t = {"levels": {}}
    for lv in LEVELS:
        legal, scores, secs, cmds, vals, rens, tin, tout, atlimit, pieces = 0, {}, [], [], [], [], [], [], 0, []
        n = 0
        for f in FILES:
            r, s = run(tag, f, lv)
            if r is None:
                continue
            n += 1
            ok = bool(r.get("judge", {}).get("ok"))
            legal += ok
            ag = r.get("agent", {})
            if ag.get("seconds") is not None:
                secs.append(ag["seconds"])
            for name, box in (("commands", cmds), ("validates", vals), ("renders", rens)):
                if ag.get(name) is not None:
                    box.append(ag[name])
            u = ag.get("usage") or {}
            if u.get("input_tokens"):
                tin.append(u["input_tokens"]); tout.append(u.get("output_tokens", 0))
            if ok:
                atlimit += r["judge"]["pieces"] == r["judge"]["limit"]
                pieces.append(r["judge"]["pieces"] / r["judge"]["limit"])
                if s is not None:
                    scores[f] = s
        v = list(scores.values())
        lo, hi = boot(v) if v else (None, None)
        aside = sum((tag, f, lv) in EXCLUDED for f in FILES)
        allv = v + [UNFILTERED[(tag, f, lv)] for f in FILES if (tag, f, lv) in UNFILTERED]
        t["levels"][lv] = {"runs": n, "legal": legal, "judged": len(v), "set_aside": aside,
                           "score_unfiltered": sum(allv) / len(allv) if allv else None, "score": sum(v) / len(v) if v else None,
                           "lo": lo, "hi": hi, "at_limit": atlimit,
                           "median_seconds": st.median(secs) if secs else None,
                           "median_commands": st.median(cmds) if cmds else None,
                           "median_validates": st.median(vals) if vals else None,
                           "median_renders": st.median(rens) if rens else None,
                           "median_input_tokens": st.median(tin) if tin else None,
                           "median_output_tokens": st.median(tout) if tout else None}
        table[(key, lv)] = scores
    allsec = [x for lv in LEVELS for x in [t["levels"][lv]["median_seconds"]] if x]
    out["tags"][key] = t

print("\nfeatures kept (mean over legal designs) [95% interval over originals]   legal/runs   at limit")
for key in TAGS:
    cells = []
    for lv in LEVELS:
        L = out["tags"][key]["levels"][lv]
        cells.append(f"{L['score']:.3f} [{L['lo']:.3f},{L['hi']:.3f}] {L['legal']}/{L['runs']} n={L['judged']} (all {L['score_unfiltered']:.3f}) @{L['at_limit']}")
    print(f"{key:9s}", "  |  ".join(cells))

print("\nmedian per run: seconds / commands / validates / renders / input tokens / output tokens (all levels pooled)")
for key, tag in TAGS.items():
    secs, cmds, vals, rens, tin, tout = [], [], [], [], [], []
    for lv in LEVELS:
        for f in FILES:
            r, _ = run(tag, f, lv)
            if not r:
                continue
            ag = r.get("agent", {})
            if ag.get("seconds") is not None: secs.append(ag["seconds"])
            if ag.get("commands") is not None: cmds.append(ag["commands"])
            if ag.get("validates") is not None: vals.append(ag["validates"])
            if ag.get("renders") is not None: rens.append(ag["renders"])
            u = ag.get("usage") or {}
            if u.get("input_tokens"): tin.append(u["input_tokens"]); tout.append(u.get("output_tokens", 0))
    med = lambda v: st.median(v) if v else None
    out["tags"][key]["pooled"] = {"seconds": med(secs), "commands": med(cmds), "validates": med(vals),
                                  "renders": med(rens), "input_tokens": med(tin), "output_tokens": med(tout), "n": len(secs)}
    print(f"{key:9s}", out["tags"][key]["pooled"])

# GPT = mean of its two repeats per original
gpt = {lv: {f: (table[("gpt1", lv)][f] + table[("gpt2", lv)][f]) / 2 for f in FILES
            if f in table[("gpt1", lv)] and f in table[("gpt2", lv)]} for lv in LEVELS}
out["gpt_mean"] = {}
print("\nGPT, mean of two repeats")
for lv in LEVELS:
    v = list(gpt[lv].values()); lo, hi = boot(v)
    gap = [abs(table[("gpt1", lv)][f] - table[("gpt2", lv)][f]) for f in gpt[lv]]
    out["gpt_mean"][lv] = {"score": sum(v) / len(v), "lo": lo, "hi": hi, "n": len(v), "repeat_gap": sum(gap) / len(gap),
                           "min": min(v), "max": max(v),
                           "min_file": min(gpt[lv], key=gpt[lv].get), "max_file": max(gpt[lv], key=gpt[lv].get)}
    print(lv, {k: (round(x, 3) if isinstance(x, float) else x) for k, x in out["gpt_mean"][lv].items()})

# paired differences on shared tasks
def paired(a, b, name):
    res = {}
    for lv in LEVELS:
        A = gpt[lv] if a == "gpt" else table[(a, lv)]
        B = gpt[lv] if b == "gpt" else table[(b, lv)]
        common = [f for f in FILES if f in A and f in B]
        d = [B[f] - A[f] for f in common]
        lo, hi = boot(d)
        res[lv] = {"n": len(common), "a": sum(A[f] for f in common) / len(common),
                   "b": sum(B[f] for f in common) / len(common), "diff": sum(d) / len(d), "lo": lo, "hi": hi,
                   "b_higher": sum(x > 0 for x in d), "a_higher": sum(x < 0 for x in d)}
    out[name] = res
    print(f"\n{name} (b - a on shared originals)")
    for lv in LEVELS:
        print(" ", lv, {k: (round(x, 3) if isinstance(x, float) else x) for k, x in res[lv].items()})

paired("gpt", "claude", "claude_vs_gpt")
paired("gpt", "deepseek", "deepseek_vs_gpt")
paired("claude", "deepseek", "deepseek_vs_claude")
# reference picture and plan-first, against plain GPT
ref = {lv: {f: (table[("ref1", lv)][f] + table[("ref2", lv)][f]) / 2 for f in FILES
            if f in table[("ref1", lv)] and f in table[("ref2", lv)]} for lv in LEVELS}
for lv in LEVELS:
    table[("ref", lv)] = ref[lv]
paired("gpt", "ref", "reference_vs_plain")
paired("gpt", "plan", "plan_vs_plain")

# all three models legal
print("\noriginals x budgets where all three models have a legal, judged design")
out["shared3"] = {}
for lv in LEVELS:
    common = [f for f in FILES if f in gpt[lv] and f in table[("claude", lv)] and f in table[("deepseek", lv)]]
    row = {"n": len(common)}
    for k, T in (("gpt", gpt[lv]), ("claude", table[("claude", lv)]), ("deepseek", table[("deepseek", lv)])):
        row[k] = sum(T[f] for f in common) / len(common)
    out["shared3"][lv] = row
    print(" ", lv, {k: (round(x, 3) if isinstance(x, float) else x) for k, x in row.items()})

# feature lists
n = [len(v) for v in LISTS.values()]
tops = sum(x["of"] is None for v in LISTS.values() for x in v)
out["lists"] = {"originals": len(n), "lines": sum(n), "min": min(n), "max": max(n), "median": st.median(n), "top_lines": tops}
print("\nlists", out["lists"])

# loss order
print("\nloss order: mean within-original Spearman with 'stays' [95% interval over originals], originals used, lines")
out["order"] = {}
for key, tag in TAGS.items():
    per = {f: rows for f in FILES if (rows := O.load(tag, f, False))}
    # deepseek: only originals legal at all four budgets
    if key == "deepseek":
        per = {f: rows for f, rows in per.items()
               if all(json.load(open(RUNS / tag / f / lv / "result.json"))["judge"]["ok"] for lv in LEVELS)
               and not any((tag, f, lv) in EXCLUDED for lv in LEVELS)}
    res = {}
    for name in O.NUMBERS:
        cs = []
        for f, rows in per.items():
            have = [r for r in rows if r[name] is not None]
            s = O.spearman([r["stays"] for r in have], [r[name] for r in have])
            if s is not None:
                cs.append(s)
        lo, hi = boot(cs)
        allrows = [r for rows in per.values() for r in rows if r[name] is not None]
        pooled = O.spearman([r["stays"] for r in allrows], [r[name] for r in allrows])
        res[name] = {"within": sum(cs) / len(cs), "lo": lo, "hi": hi, "originals": len(cs), "pooled": pooled, "lines": len(allrows)}
    out["order"][key] = res
    print(f"{key:9s}", "  ".join(f"{n} {res[n]['within']:+.2f} [{res[n]['lo']:+.2f},{res[n]['hi']:+.2f}] ({res[n]['originals']})" for n in O.NUMBERS),
          " lines", res["area"]["lines"])
    if key == "gpt1":
        rows = [r for v in per.values() for r in v]
        out["order"]["lines_total"] = len(rows)
        out["order"]["lines_tied"] = sum(r["area"] is not None for r in rows)
        out["order"]["never_lost"] = sum(r["stays"] == 4 for r in rows)
        out["order"]["first_lost_at"] = [sum(r["stays"] == k for r in rows) for k in range(4)]
        both = [r for r in rows if r["area"] is not None]
        out["order"]["place_area"] = O.spearman([r["place"] for r in both], [r["area"] for r in both])
        # median area of lines by when first lost
        out["order"]["median_area_by_stays"] = [st.median([r["area"] for r in both if r["stays"] == k]) for k in range(5)]
        out["order"]["median_place_by_stays"] = [st.median([r["place"] for r in rows if r["stays"] == k]) for k in range(5)]
        print("  first lost at 3/4,1/2,1/4,1/8:", out["order"]["first_lost_at"], "never:", out["order"]["never_lost"],
              "place~area", round(out["order"]["place_area"], 2))
        print("  median area by stays 0..4:", [round(x, 3) for x in out["order"]["median_area_by_stays"]])
        print("  median place by stays 0..4:", [round(x, 2) for x in out["order"]["median_place_by_stays"]])

(HERE.parent / "figures").mkdir(exist_ok=True)
json.dump(out, open(HERE.parent / "figures" / "stats.json", "w"), indent=1)
json.dump({f"{k}|{lv}": v for (k, lv), v in table.items()}, open(HERE.parent / "figures" / "scores.json", "w"), indent=1)

# ---- extra: thirds by area and by place, top lines against lines under them, partial correlations (GPT run 1)
def thirds(tag, name, only_legal=False):
    per = {f: rows for f in FILES if (rows := O.load(tag, f, False))}
    kept = [[[], [], []] for _ in LEVELS]
    for f, rows in per.items():
        have = [r for r in rows if r[name] is not None]
        order = sorted(have, key=lambda r: r[name])
        n = len(order)
        for i, r in enumerate(order):
            g = min(2, i * 3 // n)
            for k in range(4):
                kept[k][g].append(0 if r["lost"][k] else 1)
    return [[sum(v) / len(v) for v in lvl] for lvl in kept], [len(v) for v in kept[0]]

out["thirds"] = {}
for key in ("gpt1", "claude"):
    for name in ("area", "place"):
        v, n = thirds(TAGS[key], name)
        out["thirds"][f"{key}|{name}"] = {"kept": v, "n": n}
        print(f"\nshare of lines still kept, by third of {name} inside each original (low, mid, high) {key} n={n}")
        for lv, row in zip(LEVELS, v):
            print("  ", lv, [round(x, 3) for x in row])

per = {f: rows for f in FILES if (rows := O.load(TAGS["gpt1"], f, False))}
rows = [r for v in per.values() for r in v]
ids_top = {(f, x["id"]) for f in FILES for x in LISTS[f] if x["of"] is None}
print("\ntop lines against the lines under them, share kept (GPT run 1)")
out["top_sub"] = {}
for k, lv in enumerate(LEVELS):
    top = [not r["lost"][k] for r in rows if (r["file"], r["id"]) in ids_top]
    sub = [not r["lost"][k] for r in rows if (r["file"], r["id"]) not in ids_top]
    out["top_sub"][lv] = {"top": sum(top) / len(top), "sub": sum(sub) / len(sub), "n_top": len(top), "n_sub": len(sub)}
    print("  ", lv, out["top_sub"][lv])
both = [r for r in rows if r["area"] is not None]
sa = O.spearman([r["stays"] for r in both], [r["area"] for r in both])
sp = O.spearman([r["stays"] for r in both], [r["place"] for r in both])
ap = O.spearman([r["area"] for r in both], [r["place"] for r in both])
part = lambda xy, xz, yz: (xy - xz * yz) / (((1 - xz ** 2) * (1 - yz ** 2)) ** 0.5)
out["partial"] = {"stays_area": sa, "stays_place": sp, "area_place": ap, "area_given_place": part(sa, sp, ap), "place_given_area": part(sp, sa, ap), "n": len(both)}
print("\npooled", {k: round(v, 3) for k, v in out["partial"].items()})
json.dump(out, open(HERE.parent / "figures" / "stats.json", "w"), indent=1)
