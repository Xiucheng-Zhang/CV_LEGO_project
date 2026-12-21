"""Reduced 137-piece version of the logging truck.

The model is rebuilt from the original LDraw file with a set of pieces
omitted (interior, underside and small decorative bits) so that the
silhouette, six wheels, green body, bed rack and yellow crane remain.
"""

import os

from brickagent import Assembly, Pose

_HERE = os.path.dirname(os.path.abspath(__file__))
_ORIGINAL = os.path.join(_HERE, "original", "model.mpd")

# Pieces dropped from the original 182-piece model to reach <=137 pieces.
# Indices refer to the successive "1 <colour> ..." records of the original.
_OMIT = {
    26,                       # original 5L axle (replaced below)
    147, 148,                 # disconnected control sticks
    # cab interior / hidden furniture
    76, 75, 74, 146,          # cup, steering, seat
    # small decorative trim
    21, 22,                   # front clips
    33, 34, 37, 38, 39,       # grille tiles (front bumper)
    84, 85, 86, 87,           # grille tiles
    112, 83, 94,              # deck tile details
    81, 82, 90, 91, 92, 93,   # front lights / small slopes
    96, 97, 103, 104,         # door rails and handles
    47, 52, 4150, 159,        # assorted small tiles
    # structural plates hidden below the cab / bed
    78, 79, 80, 62, 67, 63, 64, 28,
    # four small clips on the bed rails
    126, 127, 128, 129,
}


def _records():
    out = []
    with open(_ORIGINAL) as fh:
        for line in fh:
            p = line.split()
            if len(p) >= 15 and p[0] == "1":
                pose = Pose(tuple(map(float, p[5:14])), tuple(map(float, p[2:5])))
                out.append((int(p[1]), p[14].removesuffix(".dat"), pose))
    return out


def build():
    model = Assembly("model")
    ops = {}
    for i, (color, stem, pose) in enumerate(_records()):
        if i in _OMIT:
            continue
        ops[i] = model.add(stem, pose=pose, color=color)

    # Re-seat the crane axle so it clears the tilted tower.
    model.attach(
        "15462",
        to=ops[136].cross[0],
        by=("axle", 0),
        align=((1, 0, 0), (0, 1, 0)),
        slide=9.75,
        color="dark tan",
    )
    return model


if __name__ == "__main__":
    from brickagent import check, view

    truck = build()
    check(truck)
    for az in (30, 120, 210, 300):
        view(truck, f"render_{az}.png", az=az, el=25)
    truck.write("model.mpd", check=True)
