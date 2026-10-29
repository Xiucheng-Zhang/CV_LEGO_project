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


def fetch_set(rec):
    page = get("%s/omr/sets/%d" % (BASE, rec["record_id"]))
    links = list(dict.fromkeys(re.findall(r'(https://library\.ldraw\.org/media/omr_models/\d+/[^"?]+\.mpd)', page)))
    folder = os.path.join(MPD_DIR, re.sub(r"[^A-Za-z0-9._-]", "_", rec["number"] or str(rec["record_id"])))
    os.makedirs(folder, exist_ok=True)
    models = []
    for url in links:
        fname = url.rsplit("/", 1)[1]
        path = os.path.join(folder, fname)
        if not os.path.exists(path) or os.path.getsize(path) == 0:
            with open(path, "wb") as f:
                f.write(get(url, binary=True))
        models.append({"url": url, "file": os.path.relpath(path, DATA), "bytes": os.path.getsize(path)})
    rec["models"] = models
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--limit", type=int, default=0, help="only the first N sets (debug)")
    args = ap.parse_args()
    os.makedirs(MPD_DIR, exist_ok=True)
    logf = open(os.path.join(DATA, "fetch.log"), "a")

    def log(msg):
        line = "%s %s" % (time.strftime("%H:%M:%S"), msg)
        print(line, flush=True)
        logf.write(line + "\n")
        logf.flush()

    if os.path.exists(SETS_JSON):
        sets = json.load(open(SETS_JSON))
        log("loaded %d sets from sets.json" % len(sets))
    else:
        sets = crawl_listing(log)
        json.dump(sets, open(SETS_JSON, "w"), indent=1, ensure_ascii=False)
    todo = [s for s in sets if "models" not in s]
    if args.limit:
        todo = todo[: args.limit]
    log("fetching %d set pages with %d workers" % (len(todo), args.workers))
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
                json.dump(sets, open(SETS_JSON, "w"), indent=1, ensure_ascii=False)
                log("%d/%d sets done, %d failed" % (done, len(todo), len(failed)))
    json.dump(sets, open(SETS_JSON, "w"), indent=1, ensure_ascii=False)
    n_models = sum(len(s.get("models", [])) for s in sets)
    log("finished: %d sets, %d model files, failed: %s" % (len(sets), n_models, failed or "none"))


if __name__ == "__main__":
    sys.exit(main())
