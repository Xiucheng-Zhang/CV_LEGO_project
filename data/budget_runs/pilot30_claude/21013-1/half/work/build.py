import os
from brickagent import Assembly, Pose

HERE = os.path.dirname(os.path.abspath(__file__))
STORIES_REMOVED = 2   # tower stories (56 LDU each) dropped


def _load():
    out = []
    for line in open(os.path.join(HERE, "original", "model.mpd")):
        t = line.split()
        if t and t[0] == "1":
            out.append((t[14].replace(".dat", ""), int(t[1]), tuple(map(float, t[2:5])),
                        tuple(map(float, t[5:14]))))
    return out


def _keep(s, c, xyz, r):
    x, y, z = xyz
    rotated = r[4] != 1  # sideways (SNOT)
    if s == "2412b":
        return False
    if s == "3070b" and c == 19:
        return False
    if s in ("3023b", "3069b") and rotated and c == 19:
        return False
    if s in ("3069b", "4162", "4162p0g") and c == 0 and y >= -16:
        return False
    if s in ("3794b", "2431"):
        return False
    if s == "47905" or (s == "4733" and y != -128):
        return False
    if s == "3005" and x == 40 and z == -30:
        return False
    if y > -160 and (s in ("3024", "6141") or (s == "3070b" and c == 72)) and c != 0:
        return False
    if s == "4162" and c == 71:
        return False
    return True


def build():
    model = Assembly("big_ben")
    for s, c, (x, y, z), r in _load():
        if not _keep(s, c, (x, y, z), r):
            continue
        base = y >= -8 or (y == -16 and s in ("3021", "4162"))
        if not base:
            # drop tower stories
            if y <= -192 and y > -192 - 56 * STORIES_REMOVED:
                continue
            if y <= -192:
                y += 56 * STORIES_REMOVED
            # jumpers removed: sit directly on the baseplates
            x += 10
            y += 8
        model.add(s, pose=Pose(r, (x, y, z)), color=c)
    return model


if __name__ == "__main__":
    from brickagent import check, view
    m = build()
    check(m)
