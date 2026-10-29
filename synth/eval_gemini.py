"""Ask Gemini questions about the gatehouse assembly video and score them against gt.json.

Conditions (same questions each time):
  video        the full mp4 (Gemini samples it at 1 fps by default)
  final_frame  only the last still: anything about the process or hidden parts must be guessed
  step_stills  one still after every placement, in order (perfect keyframes, no motion)

Run:  GEMINI_API_KEY=... uv run --with google-genai python eval_gemini.py --out out_gatehouse \
          --models gemini-pro-latest gemini-3.8-flash --runs 3
"""
import argparse
import json
import os
import time

from google import genai
from google.genai import types

ap = argparse.ArgumentParser()
ap.add_argument("--out", default="out_gatehouse")
ap.add_argument("--models", nargs="+", default=["gemini-pro-latest", "gemini-3.8-flash"])
ap.add_argument("--conditions", nargs="+", default=["video", "final_frame", "step_stills"])
ap.add_argument("--runs", type=int, default=3)
ap.add_argument("--qset", default="v1", choices=["v1", "v2"])
args = ap.parse_args()

GT = json.load(open(f"{args.out}/gt.json"))["steps"]
N = len(GT)
by_role = lambda r: [s for s in GT if s["role"] == r]
lintel, chimney = by_role("lintel")[0], by_role("chimney")[0]
orange = next(s for s in GT if s["colour"] == "orange")
lime = next(s for s in GT if s["colour"] == "lime")
yellow = next(s for s in GT if s["colour"] == "yellow")
desc = lambda s: f"{s['colour']} {s['part'].split()[1]} {s['part'].split()[0]}"  # "red 1x2 brick"


def fate(s):
    v = s["visible_at_end"]
    return "A" if v >= 0.05 else "B"  # never removed in this video, so C is always wrong


# (id, category, question, kind, ground truth). kind: int | mc (one letter) | multi (set of letters)
QUESTIONS = [
    ("q1", "counting", "How many separate LEGO pieces were added on top of the green baseplate in total "
     "(count every brick and plate, not the baseplate)?", "int", N),
    ("q2", "counting", "How many red pieces are in the finished model in total, including any that are hidden?",
     "int", sum(s["colour"] == "red" for s in GT)),
    ("q3", "order", "Which was placed first? A) the orange 2x2 brick  B) the blue 1x8 brick", "mc", "A"),
    ("q4", "order", "Which piece was placed immediately after the blue 1x8 brick? "
     "A) a dark gray 2x8 plate  B) a red 1x2 brick  C) a white 1x2 brick  D) the tan 2x2 brick", "mc",
     {"red": "B", "white": "C", "dark_gray": "A", "tan": "D"}[GT[lintel["step"] + 1]["colour"]]),
    ("q5", "order", "What was the third piece placed? A) a red 1x3 brick  B) the orange 2x2 brick  "
     "C) the lime (light green) 1x2 brick  D) the yellow 2x2 brick", "mc",
     {"red": "A", "orange": "B", "lime": "C", "yellow": "D"}[GT[2]["colour"]]),
    ("q6", "support", "What is directly underneath the orange 2x2 brick (what its bottom is attached to)? "
     "A) the green baseplate  B) the yellow 2x2 brick  C) a white 1x6 brick  D) the lime 1x2 brick", "mc",
     "B" if orange["sits_on"] == [yellow["step"]] else "?"),
    ("q7", "support", "The blue 1x8 brick rests directly on how many separate pieces?", "int",
     len(lintel["sits_on"])),
    ("q8", "support", "The tan 2x2 brick on the roof rests directly on how many separate pieces?", "int",
     len(chimney["sits_on"])),
    ("q9", "hidden_state", "At the very end, what is true of the lime (light green) 1x2 brick? "
     "A) it can still be seen, at least partly  B) it is still in the model but completely hidden  "
     "C) it was removed from the model", "mc", fate(lime)),
    ("q10", "hidden_state", "At the very end, what is true of the orange 2x2 brick? "
     "A) it can still be seen, at least partly  B) it is still in the model but completely hidden  "
     "C) it was removed from the model", "mc", fate(orange)),
    ("q11", "hidden_state", "At the very end, what is true of the yellow 2x2 brick? "
     "A) it can still be seen, at least partly  B) it is still in the model but completely hidden  "
     "C) it was removed from the model", "mc", fate(yellow)),
    ("q12", "hidden_state", "Which of these pieces are enclosed inside the house (not part of a wall, the roof "
     "or the chimney)? Choose all that apply. A) yellow 2x2 brick  B) orange 2x2 brick  C) lime 1x2 brick  "
     "D) blue 2x2 brick  E) white 2x2 brick  F) red 2x2 brick", "multi",
     sorted({"yellow": "A", "orange": "B", "lime": "C"}[s["colour"]] for s in by_role("interior"))),
    ("q13", "visible_control", "In the final state, what colour is the piece seen through the doorway? "
     "A) yellow  B) orange  C) lime  D) nothing, the doorway shows only baseplate", "mc", "A"),
    ("q14", "visible_control", "What colour is the long brick directly above the doorway? "
     "A) red  B) white  C) blue  D) dark gray", "mc", "C"),
]

# v2: no hidden part is named in a question, order questions ask only about physically arbitrary order,
# plus a hallucination probe. Any question the final_frame condition answers well is not testing memory.
first_red = next(s["step"] for s in GT if s["colour"] == "red")
left_l1 = next(s for s in GT if s["role"] == "wall" and s["z"] == 0 and s["yaw"] == 90 and s["stud_x"] == 1)
back_l1 = [s for s in GT if s["role"] == "wall" and s["z"] == 0 and s["stud_y"] == 6]
QUESTIONS_V2 = [
    ("p1", "order", "What colour was the very first piece placed?", "colour", GT[0]["colour"]),
    ("p2", "order", "What colour was the second piece placed?", "colour", GT[1]["colour"]),
    ("p3", "order", "How many pieces had been placed before the first red piece appeared?", "int", first_red),
    ("p4", "order", "In the bottom layer of the walls, which was placed earlier? A) the red piece(s) along the "
     "back of the house  B) the red piece along the left side of the house (as seen in the images)", "mc",
     "A" if max(b["step"] for b in back_l1) < left_l1["step"] else "B"),
    ("p5", "order", "Counting from 1, at which step was the long blue brick placed?", "int", lintel["step"] + 1),
    ("p6", "hidden_state", "List the colour of every piece that sits inside the house, enclosed by the walls "
     "(not part of a wall, the roof or the chimney). Return an empty list if there are none.", "colours",
     sorted(s["colour"] for s in by_role("interior"))),
    ("p7", "hidden_state", "How many pieces are inside the house, enclosed by the walls (not part of a wall, "
     "the roof or the chimney)?", "int", len(by_role("interior"))),
    ("p8", "support", "What colour is the piece directly on top of the yellow brick? Answer 'none' if nothing "
     "is on top of it.", "colour", orange["colour"]),
    ("p9", "hidden_state", "How many pieces of the finished model cannot be seen at all in the final state?",
     "int", sum(s["visible_at_end"] < 0.01 for s in GT)),
    ("p10", "counting", "How many pieces were placed in total (not counting the baseplate)?", "int", N),
    ("p11", "hallucination", "At the end, where is the purple 2x2 brick? A) visible  B) inside the model, "
     "hidden  C) it was removed  D) there was never a purple piece", "mc", "D"),
]
if args.qset == "v2":
    QUESTIONS = QUESTIONS_V2

SYSTEM = ("You are shown an assembly of LEGO pieces on a green baseplate. Pieces are added one at a time and "
          "never removed. Answer every question; if you cannot tell, give your best guess.")
MEDIA_NOTE = {
    "video": "The video shows the whole assembly from start to finish.",
    "final_frame": "You only see the finished model, not the assembly process.",
    "step_stills": f"The {N} images are snapshots taken right after each piece was placed, in order.",
}


def media_parts(cond):
    if cond == "video":
        data = open(f"{args.out}/assembly.mp4", "rb").read()
        return [types.Part.from_bytes(data=data, mime_type="video/mp4")]
    files = [f"{args.out}/steps/step_{N - 1:02d}.jpg"] if cond == "final_frame" else \
        [f"{args.out}/steps/step_{k:02d}.jpg" for k in range(N)]
    return [types.Part.from_bytes(data=open(f, "rb").read(), mime_type="image/jpeg") for f in files]


def schema():
    props = {}
    for qid, _, _, kind, _ in QUESTIONS:
        props[qid] = {"int": {"type": "INTEGER"}, "mc": {"type": "STRING"}, "colour": {"type": "STRING"},
                      "multi": {"type": "ARRAY", "items": {"type": "STRING"}},
                      "colours": {"type": "ARRAY", "items": {"type": "STRING"}}}[kind]
    return {"type": "OBJECT", "properties": props, "required": list(props)}


SYNONYMS = {"lime": ["lime", "light green", "yellow-green", "yellowish green", "green"],
            "dark_gray": ["dark gray", "dark grey", "gray", "grey", "black"], "tan": ["tan", "beige"]}


def norm_colour(c):
    c = str(c).lower().replace("_", " ").strip()
    for k, alts in SYNONYMS.items():
        if any(a in c for a in alts):
            return k
    return c.split()[-1] if c else c


def score(kind, pred, gt):
    if kind == "colour":
        return float(norm_colour(pred) == gt)
    if kind == "colours":
        return float(sorted(norm_colour(x) for x in pred) == sorted(gt))
    if kind == "int":
        return float(pred == gt)
    if kind == "mc":
        return float(str(pred).strip().upper()[:1] == gt)
    p = {str(x).strip().upper()[:1] for x in pred}
    return float(p == set(gt))


client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
prompt = "\n".join(f"{qid}: {q}" for qid, _, q, _, _ in QUESTIONS)
prompt += ("\n\nAnswer in JSON: integers for counts, a single letter for single-choice, a list of letters for "
           "choose-all, a colour name for colour questions.")
RES_DIR = f"{args.out}/gemini" + ("" if args.qset == "v1" else f"_{args.qset}")
os.makedirs(RES_DIR, exist_ok=True)
records = []
for model in args.models:
    for cond in args.conditions:
        for run in range(args.runs):
            path = f"{RES_DIR}/{model}__{cond}__{run}.json"
            if os.path.exists(path):
                rec = json.load(open(path))
            else:
                t = time.time()
                resp = client.models.generate_content(
                    model=model,
                    contents=media_parts(cond) + [MEDIA_NOTE[cond] + "\n\n" + prompt],
                    config=types.GenerateContentConfig(system_instruction=SYSTEM, temperature=1.0,
                                                       response_mime_type="application/json",
                                                       response_schema=schema()))
                ans = json.loads(resp.text)
                rec = dict(model=model, condition=cond, run=run, seconds=round(time.time() - t, 1), answers=ans,
                           scores={qid: score(kind, ans.get(qid), gt) for qid, _, _, kind, gt in QUESTIONS})
                json.dump(rec, open(path, "w"), indent=1)
            records.append(rec)
            print(model, cond, run, f"{sum(rec['scores'].values())}/{len(QUESTIONS)}", flush=True)

# ------------------------------------------------------------------ summary table
cats = list(dict.fromkeys(c for _, c, _, _, _ in QUESTIONS))
lines = ["| model | condition | " + " | ".join(cats) + " | all |", "|" + "---|" * (len(cats) + 3)]
for model in args.models:
    for cond in args.conditions:
        rs = [r for r in records if r["model"] == model and r["condition"] == cond]
        cells = []
        for c in cats:
            qs = [qid for qid, cc, _, _, _ in QUESTIONS if cc == c]
            cells.append(f"{sum(r['scores'][q] for r in rs for q in qs) / (len(rs) * len(qs)):.2f}")
        tot = sum(sum(r["scores"].values()) for r in rs) / (len(rs) * len(QUESTIONS))
        lines.append(f"| {model} | {cond} | " + " | ".join(cells) + f" | {tot:.2f} |")
per_q = ["", "| question | GT | " + " | ".join(f"{m.split('-')[1]}…/{c}" for m in args.models for c in args.conditions)
         + " |", "|" + "---|" * (2 + len(args.models) * len(args.conditions))]
for qid, _, _, _, gt in QUESTIONS:
    row = []
    for m in args.models:
        for c in args.conditions:
            rs = [r for r in records if r["model"] == m and r["condition"] == c]
            row.append(",".join(str(r["answers"].get(qid)).replace(" ", "") for r in rs))
    per_q.append(f"| {qid} | {gt} | " + " | ".join(row) + " |")
open(f"{RES_DIR}/summary.md", "w").write("\n".join(lines + per_q) + "\n")
print("\n".join(lines + per_q))
