"""Which pieces of an original show each line of its feature list, and three numbers per line computed from them.

A line of a feature list is a sentence; an original is a list of pieces. To measure the thing a line is about (how much
of the picture it takes, where in the model it sits, how its colour differs from what is next to it) the line has to be
tied to pieces first. That is done once per original:

    ground.py groups  FILES      the pieces are split into numbered groups: same colour and touching, and a group of
                                 more than MAX_GROUP pieces is cut in two across its longest side until none is larger
    ground.py ids     FILES      which piece is seen at every pixel of the four views the designing model is given
                                 (same renderer, same angles as original/views.png)
    ground.py sheets  FILES      pictures of the groups: per group the view that shows most of it, and a close-up
    ground.py link    FILES [--send]   a model names, for every line, the groups that form the thing it is about
    ground.py refine  FILES [--send]   the groups a thing was given are shown piece by piece, and the model names the
                                 pieces that belong to it (a group can hold pieces of the thing next to it)
    ground.py measure FILES      the three numbers per line
    ground.py check   FILES      a picture to look at: the pieces each line was tied to, with its numbers (check.jpg)

Run from budget/ with ../.venv-brick/bin/python. Only `link --send` and `refine --send` call a model; without --send it writes what it
would send and stops.

Files, all under data/features/<file>/parts/:
    groups.json     {"groups": [{"n", "colour", "name", "parts": [index of the piece in model.mpd, from 0]}]}
    view_K.png      view K of the original as the designing model sees it
    ids.npz         ids[K, y, x]: the index of the piece in front at that pixel, -1 where there is none
    sheet_N.png     the group pictures;  shown.json: the groups that can be seen at all
    link/           what was sent, reply.txt;  link.json: {line id: [group numbers]}
    piece_R_N.png   the piece pictures of request R;  refine_R/: what was sent, reply.txt
    pieces.json     {line id: [index of the piece]}: what the three numbers are computed from when it exists
    factors.json    {line id: {"parts", "area", "away", "contrast"}}

The three numbers of a line, from the pieces of its groups:
    area      pixels at which one of its pieces is in front, over all four views / pixels of the whole model
    away      distance of a piece from the centre of the model / distance from that centre to the farthest corner of
              the model's box; the mean over its pieces (0 = at the centre, 1 = at a corner)
    contrast  colour distance (data/colour_distance.json, 0 = the same colour) between the line's main colour and the
              pieces of the model seen within one stud of it in the pictures; the mean over those pixels.
              The background does not count. None when nothing of the model is seen around it.
A line about the model as a whole has every piece. A line no group shows has no numbers.
"""

import argparse
import hashlib
import json
import math
import re
import subprocess
import sys
import tempfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
from scipy.sparse.csgraph import connected_components

import ask as A
import features as F
import model as M
import outside
import pictures
import task as T

MAX_GROUP = 10      # pieces: a larger group of one colour is cut in two
TOUCH = 1.0         # LDU: two pieces closer than this on every axis touch
MIN_SEEN = 40       # pixels over the four views: a group seen less than this is not shown and cannot be chosen
STUD = 20.0         # LDU
W, H = outside.TILE
VIEW_W, ZOOM, BAR = 400, 280, 34   # a group's tile: the whole view, its close-up, the label above them
PER_ROW, MAX_SHEETS = 2, 7

MAX_REFINE = 40     # pieces: a thing with more keeps the pieces of its groups as they are
MIN_PIECE = 15      # pixels over the four views: a piece seen less than this is not shown
MAX_TILES = 84      # piece pictures in one request

REFINE = """The first picture shows one LEGO model from four sides.

The other pictures show {pieces} single pieces of the model, numbered 1 to {pieces}, one tile per piece: in a tile only that piece is in color, with a magenta outline, and the rest of the model is pale. The left half of a tile shows the whole model, the right half a close-up of the piece.

Each statement below is about one part of the model and is followed by a list of pieces. For each statement, give the pieces of its list that belong to the thing it is about. Answer `none` if none of them does.

{statements}

End your reply with exactly {n} lines, one per statement:
<number>: <piece numbers separated by commas | none>
"""

LINK = """The first picture shows one LEGO model from four sides.

The pieces of the model have been divided into {groups} groups, numbered 1 to {groups}. The other pictures show them, one tile per group: in a tile only that group is in color, with a magenta outline, and the rest of the model is pale. The left half of a tile shows the whole model, the right half a close-up of the group.

Each statement below is about the model or about one part of it. For each statement, give the groups that form the thing it is about: every group of that thing, and no other group. Answer `all` if it is about the model as a whole, and `none` if no group shows it.

{statements}

End your reply with exactly {n} lines, one per statement:
<number>: <group numbers separated by commas | all | none>
"""


def folder(file: str) -> Path:
    return T.DATA / "features" / file / "parts"


def model_file(file: str) -> Path:
    return T.original(file) / "model.mpd"


def read(file: str, name: str):
    p = folder(file) / name
    if not p.exists():
        sys.exit(f"{file}: no {name}; run the earlier steps of ground.py first")
    return json.load(open(p))


# ---------------------------------------------------------------- groups

def centres(boxes: np.ndarray) -> np.ndarray:
    return boxes.mean(1)


def cut(members: list, centre: np.ndarray) -> list:
    """A group of more than MAX_GROUP pieces, cut in two across its longest side, again and again."""
    if len(members) <= MAX_GROUP:
        return [members]
    c = centre[members]
    axis = int(np.argmax(c.max(0) - c.min(0)))
    order = [members[k] for k in np.argsort(c[:, axis], kind="stable")]
    half = len(order) // 2
    return cut(sorted(order[:half]), centre) + cut(sorted(order[half:]), centre)


def make_groups(file: str) -> dict:
    parts = M.read_parts(model_file(file))
    boxes = M.part_boxes(parts)
    lo, hi = boxes[:, 0], boxes[:, 1]
    gap = np.maximum(lo[:, None] - hi[None], lo[None] - hi[:, None]).max(-1)     # the widest gap between two boxes
    colour = np.array([p[1] for p in parts])
    _, label = connected_components((gap <= TOUCH) & (colour[:, None] == colour[None]), directed=False)
    names = {r["code"]: r["name"] for r in json.load(open(outside.viewer_dir().parent / "_data" / "v1" / "colors.json"))["colors"]}
    groups = []
    for g in sorted(set(label), key=lambda g: int(np.flatnonzero(label == g)[0])):
        for half in cut([int(i) for i in np.flatnonzero(label == g)], centres(boxes)):
            # a cut can leave pieces that no longer touch each other in one half: each such set is a group
            _, sub = connected_components(gap[np.ix_(half, half)] <= TOUCH, directed=False)
            for members in ([half[k] for k in np.flatnonzero(sub == v)] for v in sorted(set(sub))):
                code = int(colour[members[0]])
                groups.append({"n": len(groups) + 1, "colour": code, "name": names.get(code, str(code)), "parts": members})
    out = {"file": file, "pieces": len(parts), "max_group": MAX_GROUP, "groups": groups}
    folder(file).mkdir(parents=True, exist_ok=True)
    json.dump(out, open(folder(file) / "groups.json", "w"), indent=1)
    return out


# ---------------------------------------------------------------- which piece is seen where

def piece_colour(i: int) -> int:
    """The colour that stands for piece i (from 0) in the pictures that say which piece is where: an LDraw direct
    colour whose red, green and blue each take one of eight values far apart."""
    r, g, b = [(16 + 32 * ((i + 1) >> s & 7)) for s in (0, 3, 6)]
    return 0x2000000 | r << 16 | g << 8 | b


def render_ids(file: str, jobs: int = 4) -> np.ndarray:
    """The four views, and for each the piece in front at every pixel. The piece is read from a second render of
    the view in which every piece has a colour of its own and nothing is lit or smoothed (ids.mjs)."""
    src, out = model_file(file), folder(file)
    out.mkdir(parents=True, exist_ok=True)
    lines = src.read_text().splitlines()
    index = [k for k, line in enumerate(lines) if line.startswith("1 ")]
    n = len(index)
    if n > 510:
        raise ValueError("more pieces than colours to tell them apart")
    for i, k in enumerate(index):
        t = lines[k].split()
        t[1] = str(piece_colour(i))
        lines[k] = " ".join(t)
    palette = outside.viewer_dir().parent / "_data" / "v1" / "colors.json"
    with tempfile.TemporaryDirectory(prefix="ground-ids-") as tmp:
        tmp = Path(tmp)
        (tmp / "ids.mpd").write_text("\n".join(lines) + "\n")

        def one(k):
            az = outside.VIEWS[k]
            p = outside.node_view(src, out / f"view_{k}.png", az, outside.EL, outside.TILE, T.LDRAW)
            if p.returncode:
                raise RuntimeError(p.stderr[-1500:])
            p = subprocess.run(["node", str(Path(__file__).with_name("ids.mjs")), str(outside.viewer_dir()), str(tmp / "ids.mpd"),
                                str(tmp / f"{k}.png"), str(az), str(outside.EL), str(W), str(H), str(palette), str(T.LDRAW)],
                               capture_output=True, text=True, timeout=150)
            if p.returncode:
                raise RuntimeError(p.stderr[-1500:])
            im = np.asarray(Image.open(tmp / f"{k}.png").convert("RGB")).astype(int)
            level = np.rint((im - 16) / 32).astype(int)
            exact = (np.abs(im - (16 + 32 * level)) <= 6).all(-1) & (level >= 0).all(-1) & (level <= 7).all(-1)
            number = level[..., 0] | level[..., 1] << 3 | level[..., 2] << 6
            return np.where(exact & (number >= 1) & (number <= n), number - 1, -1)

        with ThreadPoolExecutor(max_workers=jobs) as ex:
            ids = np.array(list(ex.map(one, range(len(outside.VIEWS))))).astype(np.int16)
    np.savez_compressed(out / "ids.npz", ids=ids)
    return ids


def load_ids(file: str) -> np.ndarray:
    p = folder(file) / "ids.npz"
    if not p.exists():
        sys.exit(f"{file}: no ids.npz; run `ground.py ids` first")
    return np.load(p)["ids"]


# ---------------------------------------------------------------- pictures of the groups

def group_tile(view: np.ndarray, mask: np.ndarray, there: np.ndarray, label: str) -> Image.Image:
    """One group in one view: the group in its colours with a magenta outline, the rest of the model pale, on white.
    Left the whole view, right a close-up."""
    grey = view.astype(float).mean(-1, keepdims=True)
    pale = 255 - (255 - grey) * 0.22
    pic = np.where(there[..., None], np.repeat(pale, 3, -1), 255.0)
    pic[mask] = view[mask]
    edge = ndimage.binary_dilation(mask, iterations=2) & ~mask
    pic[edge] = (255, 0, 255)
    pic = Image.fromarray(pic.astype(np.uint8))
    ys, xs = np.nonzero(mask)
    side = min(H, max(110, int(1.7 * max(xs.max() - xs.min() + 1, ys.max() - ys.min() + 1))))
    x0 = int(np.clip((xs.min() + xs.max()) // 2 - side // 2, 0, W - side))      # a square around the group, kept inside
    y0 = int(np.clip((ys.min() + ys.max()) // 2 - side // 2, 0, H - side))      # the picture
    close = pic.crop((x0, y0, x0 + side, y0 + side)).resize((ZOOM, ZOOM), Image.LANCZOS if side > ZOOM else Image.BICUBIC)
    tile = Image.new("RGB", (VIEW_W + 8 + ZOOM, BAR + ZOOM), (255, 255, 255))
    tile.paste(pic.resize((VIEW_W, VIEW_W * H // W), Image.LANCZOS), (0, BAR))
    tile.paste(close, (VIEW_W + 8, BAR))
    d = ImageDraw.Draw(tile)
    d.rectangle([0, 0, tile.width - 1, BAR - 5], fill=(30, 30, 30))
    d.text((10, 4), label, font=pictures.font(20 if len(label) < 30 else 14), fill=(255, 255, 255))
    return tile


def make_sheets(file: str) -> list:
    groups, ids, out = read(file, "groups.json")["groups"], load_ids(file), folder(file)
    views = [np.asarray(Image.open(out / f"view_{k}.png").convert("RGB")) for k in range(len(ids))]
    for old in out.glob("sheet_*.png"):
        old.unlink()
    tiles, shown = [], []
    for g in groups:
        masks = np.isin(ids, g["parts"])
        seen = masks.reshape(len(ids), -1).sum(1)
        if seen.sum() < MIN_SEEN:
            continue
        k = int(np.argmax(seen))
        shown.append(g["n"])     # in the pictures the groups that can be seen are numbered 1, 2, ... in this order
        tiles.append(group_tile(views[k], masks[k], ids[k] >= 0, f"Group {len(shown)}"))
    sheets = paste_sheets(tiles, out, "sheet")
    json.dump({"shown": shown, "sheets": [p.name for p in sheets]}, open(out / "shown.json", "w"), indent=1)
    return sheets


# ---------------------------------------------------------------- asking

def parse_link(reply: str, n: int, shown: list, total: int) -> list | None:
    """Per statement the list of groups (their numbers in groups.json), or None when a statement is missing or names
    a group that was not shown. `all` is every group of the model, also those that cannot be seen."""
    got = {}
    for raw in (reply or "").splitlines():
        m = re.match(r"^[\s*>`-]*(\d+)\s*[:.]\s*\**\s*(all|none|\d+(?:\s*,\s*\d+)*)\s*\**\s*$", raw, re.I)
        if not m:
            continue
        v = m.group(2).lower()
        if v == "all":
            got[int(m.group(1))] = list(range(1, total + 1))
        elif v == "none":
            got[int(m.group(1))] = []
        else:
            seen = sorted({int(x) for x in v.split(",")})
            if not all(1 <= x <= len(shown) for x in seen):
                return None
            got[int(m.group(1))] = [shown[x - 1] for x in seen]
    return [got[k] for k in range(1, n + 1)] if all(k in got for k in range(1, n + 1)) else None


def link(file: str, a) -> str:
    lines = F.read_list(file)["lines"]
    groups, shown, out = read(file, "groups.json")["groups"], read(file, "shown.json"), folder(file)
    text = LINK.format(groups=len(shown["shown"]), n=len(lines),
                       statements="\n".join(f"{k}. {x['text']}" for k, x in enumerate(lines, 1)))
    images = [T.original(file) / "views.png"] + [out / s for s in shown["sheets"]]
    keep = out / "link"
    if not a.send:
        A.write_request(keep, text, images)
        return "written, not sent"
    res = A.ask(text, images, keep, model=a.model, effort=a.effort)
    if res["status"] != "ok":
        return f"call {res['status']}"
    got = parse_link(res["reply"], len(lines), shown["shown"], len(groups))
    if got is None:
        return "reply could not be read (kept in link/reply.txt)"
    json.dump({"file": file, "list": F.list_hash(lines), "model": res["model"],
               "groups": hashlib.sha256(json.dumps(groups).encode()).hexdigest()[:16],
               "lines": {x["id"]: g for x, g in zip(lines, got)}}, open(out / "link.json", "w"), indent=1)
    return f"ok, {res['seconds']} s"


# ---------------------------------------------------------------- from groups to pieces

def paste_sheets(tiles: list, out: Path, stem: str) -> list:
    rows = max(5, math.ceil(len(tiles) / (PER_ROW * MAX_SHEETS)))
    per, gap, sheets = rows * PER_ROW, 12, []
    tw, th = tiles[0].size
    for s in range(0, len(tiles), per):
        chunk = tiles[s:s + per]
        sheet = Image.new("RGB", (PER_ROW * tw + (PER_ROW + 1) * gap, math.ceil(len(chunk) / PER_ROW) * (th + gap) + gap), (150, 150, 150))
        for j, t in enumerate(chunk):
            sheet.paste(t, (gap + (j % PER_ROW) * (tw + gap), gap + (j // PER_ROW) * (th + gap)))
        sheets.append(out / f"{stem}_{len(sheets) + 1}.png")
        sheet.save(sheets[-1])
    return sheets


def subjects(lines: list, linked: dict) -> dict:
    """line id -> the line whose pieces it has: itself when it hangs under no line or was given other groups than
    the line it hangs under, else the line above it."""
    out = {}
    for x in lines:
        out[x["id"]] = x["id"] if x["of"] is None or linked[x["id"]] != linked[x["of"]] else out[x["of"]]
    return out


def refine(file: str, a) -> str:
    lines = F.read_list(file)["lines"]
    groups, ids, linked, out = read(file, "groups.json")["groups"], load_ids(file), read(file, "link.json")["lines"], folder(file)
    by_group = {g["n"]: g["parts"] for g in groups}
    seen = np.bincount(ids[ids >= 0], minlength=sum(len(g["parts"]) for g in groups))
    views = [np.asarray(Image.open(out / f"view_{k}.png").convert("RGB")) for k in range(len(ids))]
    of, text = subjects(lines, linked), {x["id"]: x["text"] for x in lines}
    pieces = {i: sorted({p for g in linked[i] for p in by_group[g]}) for i in dict.fromkeys(of.values())}
    ask_for = {i: [p for p in v if seen[p] >= MIN_PIECE] for i, v in pieces.items()
               if len(linked[i]) < len(groups) and 1 < len(v) <= MAX_REFINE}
    ask_for = {i: v for i, v in ask_for.items() if len(v) > 1}
    requests, cur = [], []
    for i in ask_for:      # as many things per request as their pieces fit in
        if cur and len({p for j in cur + [i] for p in ask_for[j]}) > MAX_TILES:
            requests.append(cur)
            cur = []
        cur.append(i)
    if cur:
        requests.append(cur)
    for old in [*out.glob("piece_*.png")]:
        old.unlink()
    status = []
    for r, things in enumerate(requests, 1):
        shown = sorted({p for i in things for p in ask_for[i]})
        tiles = []
        for n, p in enumerate(shown, 1):
            masks = ids == p
            k = int(np.argmax(masks.reshape(len(ids), -1).sum(1)))
            tiles.append(group_tile(views[k], masks[k], ids[k] >= 0, f"Piece {n}"))
        sheets = paste_sheets(tiles, out, f"piece_{r}")
        number = {p: n for n, p in enumerate(shown, 1)}
        statements = "\n".join(f"{k}. {text[i]} Pieces: {', '.join(str(number[p]) for p in ask_for[i])}" for k, i in enumerate(things, 1))
        prompt = REFINE.format(pieces=len(shown), statements=statements, n=len(things))
        images, keep = [T.original(file) / "views.png"] + sheets, out / f"refine_{r}"
        if not a.send:
            A.write_request(keep, prompt, images)
            status.append(f"request {r}: {len(things)} things, {len(shown)} pieces, written")
            continue
        res = A.ask(prompt, images, keep, model=a.model, effort=a.effort)
        got = {}
        for raw in (res["reply"] or "").splitlines():
            m = re.match(r"^[\s*>`-]*(\d+)\s*[:.]\s*\**\s*(none|\d+(?:\s*,\s*\d+)*)\s*\**\s*$", raw, re.I)
            if m:
                got[int(m.group(1))] = [] if m.group(2).lower() == "none" else sorted({int(v) for v in m.group(2).split(",")})
        ok = res["status"] == "ok" and all(k in got and set(got[k]) <= {number[p] for p in ask_for[i]} for k, i in enumerate(things, 1))
        status.append(f"request {r}: {len(things)} things, {len(shown)} pieces, {'ok' if ok else 'not usable'}, {res['seconds']} s")
        if not ok:
            continue
        for k, i in enumerate(things, 1):
            kept = {shown[n - 1] for n in got[k]}
            # a piece that could not be shown stays with the thing only while something of the thing is left
            pieces[i] = sorted(p for p in pieces[i] if p in kept or (kept and p not in number)) if kept else []
            ask_for[i] = None      # answered
    if a.send and all(v is None for v in ask_for.values()):
        json.dump({"file": file, "list": F.list_hash(lines), "asked": sorted(ask_for),
                   "lines": {x["id"]: pieces[of[x["id"]]] for x in lines}}, open(out / "pieces.json", "w"), indent=1)
    return "; ".join(status) if status else "nothing to ask"


def tied(file: str) -> dict:
    """line id -> its pieces: from pieces.json when the second step was done, else every piece of its groups."""
    p = folder(file) / "pieces.json"
    if p.exists():
        return json.load(open(p))["lines"]
    by_group = {g["n"]: g["parts"] for g in read(file, "groups.json")["groups"]}
    return {i: sorted({q for g in chosen for q in by_group[g]}) for i, chosen in read(file, "link.json")["lines"].items()}


# ---------------------------------------------------------------- the three numbers

def colour_distance() -> dict:
    return json.load(open(T.DATA / "colour_distance.json"))["distance"]


def measure(file: str) -> dict:
    lines = F.read_list(file)["lines"]
    ids, linked = load_ids(file), tied(file)
    parts = M.read_parts(model_file(file))
    boxes = M.part_boxes(parts)
    colour = np.array([p[1] for p in parts])
    centre = centres(boxes)
    middle = (boxes[:, 0].min(0) + boxes[:, 1].max(0)) / 2
    reach = np.linalg.norm(boxes[:, 1].max(0) - middle)
    away = np.linalg.norm(centre - middle, axis=1) / reach
    there = ids >= 0
    # pixels per LDU in each view, from how far apart pieces are in the picture and in the model
    ring = []
    for k, az in enumerate(outside.VIEWS):
        right = np.array([math.cos(math.radians(az)), 0.0, -math.sin(math.radians(az))])
        seen = [i for i in range(len(parts)) if (ids[k] == i).sum() >= 30]
        u = np.array([np.nonzero(ids[k] == i)[1].mean() for i in seen])
        x = (centre[seen] * [1, -1, -1]) @ right          # the renderer turns the model half a turn about x
        ring.append(max(2, round(STUD * abs(np.polyfit(x, u, 1)[0]))))
    dist = colour_distance()
    out = {}
    for x in lines:
        members = linked[x["id"]]
        if not members:
            out[x["id"]] = None
            continue
        masks = np.isin(ids, members)
        seen_colours = Counter(colour[ids[masks]].tolist())
        main = seen_colours.most_common(1)[0][0] if seen_colours else Counter(colour[members].tolist()).most_common(1)[0][0]
        total, count = 0.0, 0
        for k in range(len(ids)):
            near = ndimage.binary_dilation(masks[k], iterations=ring[k]) & ~masks[k] & there[k]
            for code, c in Counter(colour[ids[k][near]].tolist()).items():
                total += c * (0.0 if code == main else dist[f"{min(code, main)}|{max(code, main)}"])
                count += c
        out[x["id"]] = {"parts": len(members), "area": float(masks.sum() / there.sum()), "away": float(away[members].mean()),
                        "contrast": total / count if count else None, "main_colour": int(main)}
    json.dump({"file": file, "ring_pixels": ring, "pieces_from": "pieces.json" if (folder(file) / "pieces.json").exists() else "link.json",
               "lines": out}, open(folder(file) / "factors.json", "w"), indent=1)
    return out


def check_page(file: str) -> Path:
    """One picture to look at: for every thing the lines were tied to, its pieces in the view that shows most of them,
    with the lines and the three numbers written above."""
    lines = F.read_list(file)["lines"]
    ids, linked, out = load_ids(file), tied(file), folder(file)
    factors = read(file, "factors.json")["lines"]
    views = [np.asarray(Image.open(out / f"view_{k}.png").convert("RGB")) for k in range(len(ids))]
    things = {}
    for x in lines:
        things.setdefault(tuple(linked[x["id"]]), []).append(x)
    tiles = []
    for members, of in things.items():
        masks = np.isin(ids, members)
        if not masks.any():
            continue
        k = int(np.argmax(masks.reshape(len(ids), -1).sum(1)))
        v = factors[of[0]["id"]]
        contrast = "-" if v["contrast"] is None else f"{v['contrast']:.2f}"
        head = f"{', '.join(x['id'] for x in of)}   area {v['area']:.3f}  away {v['away']:.2f}  contrast {contrast}  ({v['parts']} pieces)"
        t = group_tile(views[k], masks[k], ids[k] >= 0, head)
        ImageDraw.Draw(t).text((VIEW_W + 14, BAR + 4), of[0]["text"][:40], font=pictures.font(13), fill=(30, 30, 30))
        tiles.append(t)
    tw, th = tiles[0].size
    gap, rows = 12, math.ceil(len(tiles) / PER_ROW)
    page = Image.new("RGB", (PER_ROW * tw + (PER_ROW + 1) * gap, rows * (th + gap) + gap), (150, 150, 150))
    for j, t in enumerate(tiles):
        page.paste(t, (gap + (j % PER_ROW) * (tw + gap), gap + (j // PER_ROW) * (th + gap)))
    page.save(out / "check.jpg", quality=88)
    return out / "check.jpg"


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("step", choices=("groups", "ids", "sheets", "link", "refine", "measure", "check"))
    ap.add_argument("files", nargs="+")
    ap.add_argument("--send", action="store_true", help="link, refine: call the model; without it nothing is sent")
    ap.add_argument("--model", default="gpt-6-astra")
    ap.add_argument("--effort", default="high")
    a = ap.parse_args()
    for f in a.files:
        if a.step == "groups":
            g = make_groups(f)["groups"]
            print(f"{f}: {len(g)} groups, sizes {sorted((len(x['parts']) for x in g), reverse=True)}")
        elif a.step == "ids":
            ids = render_ids(f)
            n = len(M.read_parts(model_file(f)))
            print(f"{f}: {len(set(ids[ids >= 0].tolist()))} of {n} pieces seen in some view")
        elif a.step == "sheets":
            print(f"{f}: {len(read(f, 'groups.json')['groups'])} groups, {len(make_sheets(f))} sheets, {len(read(f, 'shown.json')['shown'])} groups shown")
        elif a.step == "link":
            print(f"{f}: {link(f, a)}")
        elif a.step == "refine":
            print(f"{f}: {refine(f, a)}")
        elif a.step == "check":
            print(f"{f}: {check_page(f)}")
        else:
            got = measure(f)
            print(f"{f}: {sum(v is not None for v in got.values())} of {len(got)} lines have pieces")


if __name__ == "__main__":
    main()
