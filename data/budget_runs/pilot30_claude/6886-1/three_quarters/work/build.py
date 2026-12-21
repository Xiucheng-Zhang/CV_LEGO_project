import os
import numpy as np
from brickagent import Assembly, Pose, check

COLORS = {0: "black", 1: "blue", 36: "trans red"}
HERE = os.path.dirname(os.path.abspath(__file__))
DROP = {29, 30, 38, 39} | set(range(80, 113))


def lines():
    out = []
    with open(os.path.join(HERE, "original", "model.mpd")) as f:
        for ln in f:
            p = ln.split()
            if p and p[0] == "1":
                out.append((int(p[1]), [float(v) for v in p[2:14]], p[14][:-4]))
    return out


def build():
    model = Assembly("model")
    for i, (c, v, stem) in enumerate(lines()):
        if i in DROP:
            continue
        r = np.array(v[3:]).reshape(3, 3)
        u, _, vt = np.linalg.svd(r)
        r = u @ vt
        model.add(stem, pose=Pose(tuple(r.ravel()), tuple(v[:3])), color=COLORS[c])
    return model


if __name__ == "__main__":
    m = build()
    check(m)
