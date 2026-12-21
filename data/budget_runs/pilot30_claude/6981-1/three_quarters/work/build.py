import os
from brickagent import Assembly, Pose

HERE = os.path.dirname(os.path.abspath(__file__))
COL = {0: "black", 15: "white", 42: "trans neon green", 256: "rubber black"}
DROP = set([25, 26, 31, 32, 40, 41, 42, 43, 44, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 113, 114, 123, 124, 174, 175, 184, 186, 187, 188, 189, 197, 198, 206, 207, 216, 218, 219, 220, 221, 228, 229])


def lines():
    out = []
    with open(os.path.join(HERE, "original", "model.mpd")) as f:
        for ln in f:
            t = ln.split()
            if t and t[0] == "1":
                c = int(t[1]); v = [float(x) for x in t[2:14]]
                out.append((c, tuple(v[3:12]), tuple(v[0:3]), t[14][:-4]))
    return out


def build():
    model = Assembly("model")
    for i, (c, rot, pos, stem) in enumerate(lines()):
        if i in DROP:
            continue
        model.add(stem, pose=Pose(rot=rot, t=pos), color=COL[c])
    return model


if __name__ == "__main__":
    from brickagent import check
    check(build())
