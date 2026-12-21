"""Thanos BrickHeadz in 14 pieces.

A single column (grey legs, dark blue collar brick, grey SNOT core) stands at the front of the 6x6 base.
The head is a lavender box: two upright 2x4 plates form the face (with the two eye tiles), a lying
1x2x1 2/3 side-stud brick clipped into the top of the face carries the two 2x4 top plates, and a second
lying side-stud brick hanging under the top plates carries the two upright 2x4 plates of the back.
"""
from brickagent import Assembly, Pose, check, connectors, placement

# Orientations (row-major, LDraw convention; -Y is up, -Z is the face side).
ID = Pose()
TURN = Pose((-1, 0, 0, 0, 1, 0, 0, 0, -1))           # half turn about vertical
PANEL_FRONT = Pose((0, 0, 1, 1, 0, 0, 0, 1, 0))      # 2x4 plate standing, long side vertical, studs toward -Z
PANEL_BACK = Pose((0, 0, -1, 1, 0, 0, 0, -1, 0))     # same, studs toward +Z
LYING_FRONT = Pose((-1, 0, 0, 0, 0, 1, 0, 1, 0))     # 22885 lying: top studs -Z, side studs up
LYING_BACK = Pose((1, 0, 0, 0, 0, 1, 0, -1, 0))      # 22885 lying: top studs +Z, side studs up
TOP_TURN = Pose((0, 0, 1, 0, 1, 0, -1, 0, 0))        # plate turned to run along Z
FACE = Pose((1, 0, 0, 0, 0, -1, 0, 1, 0))            # round tile facing -Z

GREY, LAV = "light bluish grey", "medium lavender"

_probes = {}


def _probe(part, kind, i):
    if (part, kind) not in _probes:
        _probes[part, kind] = Assembly("probe").add(part)
    return getattr(_probes[part, kind], kind)[i]


def _join(model, part, target, kind, origin, orient, color):
    """Attach `part` to `target` through whichever of its `kind` connectors puts its origin at `origin`."""
    best = None
    for i in range(len(connectors(part, kind))):
        try:
            pose = placement(target, _probe(part, kind, i), orient=orient)
        except Exception:
            continue
        d = sum((a - b) ** 2 for a, b in zip(pose.t, origin))
        if best is None or d < best[0]:
            best = (d, i)
    assert best is not None and best[0] < 1e-6, (part, origin, best)
    return model.attach(part, to=target, by=(kind, best[1]), orient=orient, color=color)


def build():
    m = Assembly("thanos")
    base = m.add("3958", color="black")                                    # top surface at y=0

    # column at the front row (z=-30): legs, collar, and the core holding the face
    legs = _join(m, "22885", base.stud.near((10, 0, -30)), "hole", (0, -40, -30), TURN, GREY)
    body = _join(m, "3010py0", legs.stud.near((10, -40, -30)), "hole", (0, -64, -30), ID, "dark blue")
    core = _join(m, "22885", body.stud.near((10, -64, -30)), "hole", (0, -104, -30), ID, GREY)

    # face: two upright 2x4 plates hung by their bottom row on the core's upper side studs
    y1 = -124                                                               # middle height of the head
    faces = [_join(m, "3020", core.open.near((x / 2, -94, -40)), "hole", (x, y1, -48), PANEL_FRONT, LAV)
             for x in (-20, 20)]

    # crown: lying side-stud brick plugged into the top row of the face, carrying the top plates
    yc = y1 - 30
    crown = _join(m, "22885", faces[0].hole.near((-10, yc, -40)), "stud", (0, yc, -40), LYING_FRONT, GREY)
    yt = yc - 10                                                            # underside of the top plates
    tops = [_join(m, "3020", crown.open.near((x / 2, yt, -30)), "hole", (x, yt - 8, 0), TOP_TURN, LAV)
            for x in (-20, 20)]

    # back of the head: lying side-stud brick under the top plates, two upright 2x4 plates on it
    rear = _join(m, "22885", tops[0].hole.near((-10, yt, 30)), "open", (0, yc, 40), LYING_BACK, GREY)
    for x in (-20, 20):
        _join(m, "3020", rear.stud.near((x / 2, yc, 40)), "hole", (x, y1, 48), PANEL_BACK, LAV)

    # eyes on the outer studs of the face, 30 LDU above the bottom of the head
    for face, x in zip(faces, (-30, 30)):
        _join(m, "98138pz0", face.stud.near((x, y1 + 10, -48)), "tube", (x, y1 + 10, -56), FACE, "black")
    return m


if __name__ == "__main__":
    from brickagent import connections

    model = build()
    check(model)
    print("components", len(connections(model).components))
