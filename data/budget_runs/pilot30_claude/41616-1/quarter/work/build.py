from brickagent import Assembly, ID, UP, at, check, connectors, move, placement, spin, view

LBG = "light bluish grey"
DBG = "dark bluish grey"
RB = "reddish brown"
XAX = (1, 0, 0)
ZAX = (0, 0, 1)

# rotations for 22885 (side studs natively face -Z)
FACE = {"front": ID, "back": spin(UP, 180), "left": spin(UP, -90), "right": spin(UP, 90)}


def _dist(t, xz):
    return (t[0] - xz[0]) ** 2 + (t[2] - xz[1]) ** 2


def snap(m, part, targets, rot, want, color):
    """Attach `part` (holes) to one of `targets` so its origin lands nearest `want`."""
    best = None
    for tgt in targets:
        for i, src in enumerate(connectors(part, "hole")):
            try:
                t = placement(tgt, src, orient=rot).t
            except Exception:
                continue
            d = sum((a - b) ** 2 for a, b in zip(t, want))
            if best is None or d < best[0]:
                best = (d, tgt, i)
    return m.attach(part, to=best[1], by=("hole", best[2]), orient=rot, color=color)


def build():
    m = Assembly("brickhead")
    m.add("3958", color="black")  # base, top at y=0

    # legs (side studs face inward, hidden)
    m.add("22885", pose=move(-30, -40, 0) @ FACE["right"], color=LBG)
    m.add("22885", pose=move(30, -40, 0) @ FACE["left"], color=LBG)

    # lower torso
    m.add("3001", pose=move(0, -64, 0), color=DBG)
    m.add("3010pzl", pose=move(0, -64, -30), color=DBG)
    m.add("3010pzl", pose=move(0, -64, 30) @ spin(UP, 180), color=DBG)
    m.add("3031", pose=move(0, -72, 0), color=LBG)

    # upper torso
    m.add("3004pz3", pose=move(0, -96, -30), color=LBG)
    m.add("3005", pose=move(-30, -96, -30), color=LBG)
    m.add("3005", pose=move(30, -96, -30), color=LBG)
    m.add("3010", pose=move(0, -96, 30), color=LBG)
    m.add("11211", pose=move(-30, -96, 0) @ FACE["left"], color=LBG)
    m.add("11211", pose=move(30, -96, 0) @ FACE["right"], color=LBG)

    # head core, layer 1 (y -136..-96)
    hf = m.add("22885", pose=move(0, -136, -30), color=LBG)
    hb = m.add("22885", pose=move(0, -136, 30) @ FACE["back"], color=LBG)
    hl = m.add("22885", pose=move(-30, -136, 0) @ FACE["left"], color=LBG)
    hr = m.add("22885", pose=move(30, -136, 0) @ FACE["right"], color=LBG)
    # layer 2 (y -176..-136)
    hf2 = m.add("22885", pose=move(0, -176, -30), color=LBG)
    hb2 = m.add("22885", pose=move(0, -176, 30) @ FACE["back"], color=LBG)

    # face
    face = snap(m, "3020", hf.open, spin(XAX, 90), (0, -116, -48), "tan")
    for x in (-30, 30):
        m.attach("98138pz1", to=face.stud.near((x, -126, -48)), by=("tube", 0), color="black")
    # fringe
    snap(m, "3020", hf2.open, spin(XAX, 90), (0, -156, -48), RB)
    # side hair
    snap(m, "3020", hl.open, spin(ZAX, -90), (-48, -136, 0), RB)
    snap(m, "3020", hr.open, spin(ZAX, 90), (48, -136, 0), RB)
    # back hair
    snap(m, "15068", hb.open, spin(XAX, -90), (0, -116, 40), RB)
    snap(m, "15068", hb2.open, spin(XAX, -90), (0, -156, 40), RB)
    # top
    for x, z in ((-20, -20), (-20, 20), (20, -20), (20, 20)):
        rot = spin(UP, -90) if x < 0 else spin(UP, 90)
        tgt = hf2 if z < 0 else hb2
        snap(m, "15068", tgt.stud, rot, (x, -176, z), RB)

    return m


if __name__ == "__main__":
    model = build()
    check(model)
    view(model, "preview.png")
