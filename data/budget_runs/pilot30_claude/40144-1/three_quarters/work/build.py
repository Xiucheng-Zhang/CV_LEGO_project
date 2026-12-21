from pathlib import Path
from brickagent import Assembly
from brickagent.pose import Pose

_SRC = Path(__file__).resolve().parent / "original" / "model.mpd"
SKIP = {5, 7, 8, 34, 39, 40, 41, 45, 47, 48, 50, 51, 52, 53, 54, 57, 72, 73, 74, 75, 76, 77, 83, 84, 85, 88, 97, 104, 105, 114, 115, 118, 124}


def _lines():
    out = []
    for ln in _SRC.read_text().splitlines():
        t = ln.split()
        if t and t[0] == "1":
            out.append(t)
    return out


def build(skip=None):
    skip = SKIP if skip is None else skip
    model = Assembly("model")
    for i, t in enumerate(_lines()):
        if i in skip:
            continue
        c = int(t[1])
        x, y, z = map(float, t[2:5])
        rot = tuple(float(v) for v in t[5:14])
        model.add(t[14].replace(".dat", ""), pose=Pose(rot=rot, t=(x, y, z)), color=c)
    return model


if __name__ == "__main__":
    from brickagent import check, connections
    m = build()
    print(len(connections(m).components))
    check(m)
