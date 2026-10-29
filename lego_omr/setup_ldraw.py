"""Download the LDraw parts library into data/ldraw/ and generate parts.lst (needed by parse_omr.py / ldraw_geom.py).

complete.zip is ~146 MB; it unpacks to data/ldraw/ldraw/{parts,p,...} (~620 MB). parts.lst is rebuilt from the
first line (description) of every parts/*.dat because recent complete.zip releases no longer include it.
Run:  python3 -I setup_ldraw.py
"""
import os
import urllib.request
import zipfile

ROOT = os.path.dirname(os.path.abspath(__file__))
DEST = os.path.join(ROOT, "data", "ldraw")
URL = "https://library.ldraw.org/library/updates/complete.zip"


def main():
    os.makedirs(DEST, exist_ok=True)
    zpath = os.path.join(DEST, "complete.zip")
    if not os.path.isdir(os.path.join(DEST, "ldraw", "parts")):
        print("downloading", URL)
        urllib.request.urlretrieve(URL, zpath)
        print("unpacking")
        with zipfile.ZipFile(zpath) as z:
            z.extractall(DEST)
        os.remove(zpath)
    parts_dir = os.path.join(DEST, "ldraw", "parts")
    lines = []
    for fn in sorted(os.listdir(parts_dir)):
        if not fn.lower().endswith(".dat"):
            continue
        with open(os.path.join(parts_dir, fn), encoding="utf-8", errors="replace") as f:
            first = f.readline().strip()
        lines.append("%s %s" % (fn, first[2:].strip() if first.startswith("0") else first))
    with open(os.path.join(DEST, "ldraw", "parts.lst"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("parts.lst:", len(lines), "parts")


if __name__ == "__main__":
    main()
