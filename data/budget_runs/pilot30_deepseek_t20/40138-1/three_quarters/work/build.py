"""Rebuild of the original LEGO train model with at most 157 pieces.

The model is derived from the original MPD: decorative loose parts and
fenders are removed, a handful of under-frame pieces are dropped, and the
wheel/truck assemblies are raised slightly so the simplified chassis stays
connected and collision-free.
"""

from pathlib import Path

from brickagent import Assembly, Pose, move, check, view, connections, parts

ORIGINAL = Path(__file__).resolve().parent / "original" / "model.mpd"

# Loose decorative parts and fenders that can be omitted outright.
_DECOR = set(range(119, 138))
_FENDERS = {1, 5, 6, 77, 78, 142, 143}

# Further under-frame pieces removed to reach the piece budget.
_EXTRA_DROP = {
    11, 13, 14, 15, 17, 24, 43, 44, 47, 48, 52, 80, 81, 82, 83, 85,
    102, 107, 108, 109, 116, 117, 118, 151, 161, 189,
}

# Wheel/truck parts shifted 7 LDU upward (native -Y is up).
_WHEELS = {
    7, 8, 9, 70, 71, 72, 73, 74, 75, 110, 111, 112, 113, 114, 115,
    192, 193, 194, 195, 196, 197,
}


def _read_rows(path):
    """Yield (color, translation, rotation, stem) for direct MPD part lines."""
    rows = []
    with open(path) as fh:
        for line in fh:
            fields = line.split()
            if not fields or fields[0] != "1":
                continue
            color = int(fields[1])
            translation = tuple(map(float, fields[2:5]))
            rotation = tuple(map(float, fields[5:14]))
            stem = fields[14].removesuffix(".dat")
            rows.append((color, translation, rotation, stem))
    return rows


def build():
    model = Assembly("train")
    for index, (color, translation, rotation, stem) in enumerate(_read_rows(ORIGINAL)):
        if index in _DECOR or index in _FENDERS or index in _EXTRA_DROP:
            continue
        pose = Pose(rotation, translation)
        if index in _WHEELS:
            pose = move(0, -7, 0) @ pose
        model.add(stem, pose=pose, color=color)
    return model


if __name__ == "__main__":
    m = build()
    print("pieces:", len(parts(m)))
    print("components:", len(connections(m).components))
    check(m)
    m.write("model.mpd")
    view(m, "render.png")
