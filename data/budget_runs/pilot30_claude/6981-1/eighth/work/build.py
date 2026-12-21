import os
from brickagent import Assembly, Pose, check, connections

_HERE = os.path.dirname(os.path.abspath(__file__))
CN = {0: "black", 15: "white", 42: "trans neon green", 256: "rubber black"}
R = (0, 24, 20)  # rear pod shift so it seats on the pod top plate
SPEC = [1, 9, 10, 14, 15, 126, 130,
        92, (181,) + R, (174,) + R, (177,) + R, (178,) + R, (200,) + R, (201,) + R,
        91, (213,) + R, (206,) + R, (209,) + R, (210,) + R, (231,) + R, (232,) + R,
        161, 162, 163, 164, 165, 166, 104, 105]


def _lines():
    with open(os.path.join(_HERE, "original", "model.mpd")) as f:
        return [l.split() for l in f if l.startswith("1 ")]


def build():
    L = _lines()
    m = Assembly("blacktron_mini")
    for s in SPEC:
        i, dx, dy, dz = s if isinstance(s, tuple) else (s, 0, 0, 0)
        l = L[i - 1]
        v = list(map(float, l[2:14]))
        m.add(l[14][:-4], pose=Pose(rot=tuple(v[3:]), t=(v[0] + dx, v[1] + dy, v[2] + dz)),
              color=CN[int(l[1])])
    return m


if __name__ == "__main__":
    m = build()
    print(len(connections(m).components))
    check(m)
