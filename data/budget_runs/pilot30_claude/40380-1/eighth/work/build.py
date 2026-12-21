"""BrickHeadz-style sheep on a dark base, rebuilt as a hollow box of vertical plates.

Structure: two "pinwheel" chains of 1x2x1 2/3 side-stud bricks (22885) rise from the
6x6 base; each brick's side studs face one side of the body, and the white plates that
form the body's skin hang on those studs. A 4x4 plate caps the top.
"""
from brickagent import Assembly, ID, check, connectors, move, placement, spin, view

X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)

# Plate turns: studs outward; long (local x) axis horizontal along the face.
FACE = {
    "front": spin(X, 90),                  # studs toward -z
    "back": spin(X, -90),                  # studs toward +z
    "right": spin(Z, 90) @ spin(Y, 90),    # studs toward +x
    "left": spin(Z, -90) @ spin(Y, 90),    # studs toward -x
}
# Side-stud brick turns.
SIDE = {"front": ID, "back": spin(Y, 180), "right": spin(Y, -90), "left": spin(Y, 90)}


def _nearest(model_target, part, rot, center, kind="hole"):
    best = None
    for j, c in enumerate(connectors(part, kind)):
        if kind == "hole" and c.sub != "hole":
            continue
        try:
            p = placement(model_target, c, orient=rot)
        except Exception:
            continue
        d = sum((a - b) ** 2 for a, b in zip(p.t, center) if b is not None)
        if best is None or d < best[0]:
            best = (d, j)
    return best[1]


def hang(model, part, target, rot, center, color):
    """Attach `part` to stud `target` turned by `rot`, picking the hole that puts its origin nearest `center`."""
    j = _nearest(target, part, rot, center)
    return model.attach(part, to=target, by=("hole", j), orient=rot, color=color)


def stack(model, part, below, stud_xz, part_xz, rot, color):
    """Seat `part` (turned by `rot`) on the top stud of `below` nearest stud_xz, origin near part_xz."""
    stud = below.stud.near((stud_xz[0], -1000, stud_xz[1]))
    j = _nearest(stud, part, rot, (part_xz[0], None, part_xz[1]))
    return model.attach(part, to=stud, by=("hole", j), orient=rot, color=color)


def under(model, part, hole, rot, center_xz, color):
    """Hang `part` (turned by `rot`) under `hole`, picking the stud that puts its origin nearest center_xz."""
    j = _nearest(hole, part, rot, (center_xz[0], None, center_xz[1]), kind="stud")
    return model.attach(part, to=hole, by=("stud", j), orient=rot, color=color)


def build():
    m = Assembly("sheep")
    W, G = "white", "light bluish grey"

    # ---- base: black 6x6 carried by two lime quarter-round plates ----------
    base = m.add("3958", pose=move(0, 32, 0), color="black")
    lime_r = under(m, "30565", base.hole.near((50, 40, 10)), ID, (80, 20), "lime")
    under(m, "30565", base.hole.near((-50, 40, 10)), spin(Y, 90), (-80, 20), "lime")

    # ---- an Easter egg on the right lime plate ------------------------------
    egg = m.attach("24947", to=lime_r.stud.near((90, 40, 50)), by=("tube", 0), orient=ID, color="yellow")
    top = egg.open.near((80, -1000, 40))
    j = _nearest(top, "30367b", ID, (90, None, 50))
    m.attach("30367b", to=top, by=("hole", j), orient=ID, color="medium azure")

    # ---- pinwheel chains of side-stud bricks --------------------------------
    f1 = stack(m, "22885", base, (10, -30), (20, -30), SIDE["front"], W)
    b1 = stack(m, "22885", base, (-10, 30), (-20, 30), SIDE["back"], W)
    r1 = stack(m, "22885", f1, (30, -30), (30, -20), SIDE["right"], W)
    l1 = stack(m, "22885", b1, (-30, 30), (-30, 20), SIDE["left"], W)
    f2 = stack(m, "22885", r1, (30, -30), (20, -30), SIDE["front"], W)
    b2 = stack(m, "22885", l1, (-30, 30), (-20, 30), SIDE["back"], W)

    def st(brick, p):
        return brick.open.near(p)

    # ---- skin: three 40-LDU bands, B1 (y -28..12), B2 (-68..-28), B3 (-108..-68)
    # front
    hang(m, "3020", st(f1, (10, 2, -44)), FACE["front"], (0, -8, -48), W)
    hang(m, "87079", st(f2, (10, -58, -44)), FACE["front"], (0, -48, -48), G)
    face_top = hang(m, "3020", st(f2, (10, -78, -44)), FACE["front"], (0, -88, -48), W)
    # back
    hang(m, "3021", st(b1, (-10, 2, 44)), FACE["back"], (-10, -8, 48), W)
    hang(m, "3020", st(b2, (-10, -58, 44)), FACE["back"], (0, -48, 48), W)
    hang(m, "3020", st(b2, (-10, -78, 44)), FACE["back"], (0, -88, 48), W)
    # right / left: B1 band, then a 4x4 plate covering B2 and B3
    hang(m, "3020", st(r1, (44, -18, -10)), FACE["right"], (48, -8, 0), W)
    hang(m, "3031", st(r1, (44, -38, -10)), FACE["right"], (48, -68, 0), W)
    hang(m, "3021", st(l1, (-44, -18, 10)), FACE["left"], (-48, -8, 10), W)
    hang(m, "3031", st(l1, (-44, -38, 10)), FACE["left"], (-48, -68, 0), W)
    # top
    stack(m, "3031", f2, (30, -30), (0, 0), ID, W)

    # ---- eyes ---------------------------------------------------------------
    for x in (-30, 30):
        m.attach("98138pz1", to=face_top.stud.near((x, -78, -52)), by=("tube", 0), color="black")
    return m


if __name__ == "__main__":
    model = build()
    check(model)
    view(model, "preview.png")
