"""Download every official-set model in the LDraw OMR (library.ldraw.org/omr).

Listing  : https://library.ldraw.org/omr/sets?page=N       (25 sets per page, Filament table)
Set page : https://library.ldraw.org/omr/sets/<record_id>  (links to one MPD per model)
Media    : https://library.ldraw.org/media/omr_models/<model_id>/<file>.mpd

Writes
  data/sets.json          one record per set: number, name, theme, year, models_count, record_id, models[]
  data/mpd/<set>/<file>   the MPD files (skipped when already present, so re-runs resume)
  data/fetch.log          progress
Run:  python3 -I fetch_omr.py [--workers 4] [--limit N]
Stdlib only.  Models are CCAL 2.0 / CC BY 4.0 (see the !LICENSE line inside each file).
"""
import argparse
import html
import json
import os
import re
import sys
import tempfile
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, "data")
MPD_DIR = os.path.join(DATA, "mpd")
SETS_JSON = os.path.join(DATA, "sets.json")
BASE = "https://library.ldraw.org"
UA = {"User-Agent": "Mozilla/5.0 (research crawler; NYU CV course project; contact xz5473@nyu.edu)"}


def get(url, retries=3, binary=False):
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                b = r.read()
                return b if binary else b.decode("utf-8", "replace")
        except Exception as e:  # noqa: BLE001
            if attempt == retries - 1:
                raise
            time.sleep(2 * (attempt + 1))


def cell_text(row_html, col):
    m = re.search(r'column\.%s"[^>]*>(.*?)</td>' % re.escape(col), row_html, re.S)
    if not m:
        return ""
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m.group(1)))).strip()


def parse_listing(page_html):
    """Return [{record_id, number, name, theme, year, models_count}] for one listing page."""
    ids = list(dict.fromkeys(re.findall(r'table\.record\.(\d+)\.column', page_html)))
    out = []
    for k, rid in enumerate(ids):
        start = page_html.find("table.record.%s.column" % rid)
        end = page_html.find("table.record.%s.column" % ids[k + 1]) if k + 1 < len(ids) else len(page_html)
        row = page_html[start:end]
        rec = {"record_id": int(rid)}
        for key, col in (("number", "number"), ("name", "name"), ("theme", "theme.name"),
                         ("year", "year"), ("models_count", "models_count")):
            rec[key] = cell_text(row, col)
        out.append(rec)
    return out


def crawl_listing(log):
    sets, seen, page = [], set(), 1
    while True:
        rows = parse_listing(get("%s/omr/sets?page=%d" % (BASE, page)))
        new = [r for r in rows if r["record_id"] not in seen]
        if not new:
            break
        for r in new:
            seen.add(r["record_id"])
        sets.extend(new)
        log("listing page %d: %d sets (total %d)" % (page, len(new), len(sets)))
        page += 1
        time.sleep(0.2)
    return sets


def model_is_complete(model):
    """Check local presence and recorded size; metadata alone is not a download."""
    path = os.path.join(DATA, model["file"])
    if not os.path.isfile(path):
        return False
    size = os.path.getsize(path)
    expected = model.get("bytes")
    return size > 0 and (expected is None or size == expected)


def download_model(url, path):
    """Replace the destination only after a nonempty response is fully written."""
    data = get(url, binary=True)
    if not data:
        raise ValueError("empty model response: %s" % url)
    folder = os.path.dirname(path)
    os.makedirs(folder, exist_ok=True)
    temp_path = None
    try:
        with tempfile.NamedTemporaryFile(mode="wb", dir=folder, suffix=".part", delete=False) as f:
            temp_path = f.name
            f.write(data)
        os.replace(temp_path, path)
    finally:
        if temp_path is not None and os.path.exists(temp_path):
            os.unlink(temp_path)


def fetch_set(rec):
    if "models" in rec:
        # The committed index already contains URLs, even on a fresh clone.
        models = [dict(m) for m in rec["models"]]
    else:
        page = get("%s/omr/sets/%d" % (BASE, rec["record_id"]))
        links = list(dict.fromkeys(re.findall(r'(https://library\.ldraw\.org/media/omr_models/\d+/[^"?]+\.mpd)', page)))
        folder = os.path.join(MPD_DIR, re.sub(r"[^A-Za-z0-9._-]", "_", rec["number"] or str(rec["record_id"])))
        models = [{"url": url, "file": os.path.relpath(os.path.join(folder, url.rsplit("/", 1)[1]), DATA)}
                  for url in links]
    for model in models:
        path = os.path.join(DATA, model["file"])
        if not model_is_complete(model):
            download_model(model["url"], path)
        model["bytes"] = os.path.getsize(path)
    rec["models"] = models
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--limit", type=int, default=0, help="only the first N incomplete sets (debug)")
    args = ap.parse_args()
    os.makedirs(MPD_DIR, exist_ok=True)
    with open(os.path.join(DATA, "fetch.log"), "a") as logf:
        def log(msg):
            line = "%s %s" % (time.strftime("%H:%M:%S"), msg)
            print(line, flush=True)
            logf.write(line + "\n")
            logf.flush()

        def save_index():
            with open(SETS_JSON, "w") as f:
                json.dump(sets, f, indent=1, ensure_ascii=False)

        if os.path.exists(SETS_JSON):
            with open(SETS_JSON) as f:
                sets = json.load(f)
            log("loaded %d sets from sets.json" % len(sets))
        else:
            sets = crawl_listing(log)
            save_index()
        todo = [s for s in sets if "models" not in s or not all(model_is_complete(m) for m in s["models"])]
        if args.limit:
            todo = todo[: args.limit]
        log("fetching models for %d incomplete sets with %d workers" % (len(todo), args.workers))
        done, failed = 0, []
        with ThreadPoolExecutor(args.workers) as ex:
            futs = {ex.submit(fetch_set, s): s for s in todo}
            for fut in as_completed(futs):
                s = futs[fut]
                try:
                    fut.result()
                except Exception as e:  # noqa: BLE001
                    failed.append(s["number"])
                    log("FAILED %s (%s): %s" % (s["number"], s["record_id"], e))
                done += 1
                if done % 50 == 0 or done == len(todo):
                    save_index()
                    log("%d/%d sets done, %d failed" % (done, len(todo), len(failed)))
        save_index()
        n_models = sum(len(s.get("models", [])) for s in sets)
        log("finished: %d sets, %d indexed model files, failed: %s" % (len(sets), n_models, failed or "none"))
        return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
