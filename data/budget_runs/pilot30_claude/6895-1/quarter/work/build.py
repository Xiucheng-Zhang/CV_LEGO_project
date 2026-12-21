"""Spy-Trak style police monster rover, condensed to 35 pieces.

Layout (native LDraw axes, -Y up, front of the vehicle toward -Z):
  * low axle plates carry the four big wheels,
  * four black technic bricks lift the main blue/black body plates one brick higher,
  * cockpit with the trans-red canopy in front, a POLICE slope section in the middle,
  * a sideways-built rear box (hinged on a hinge tile) with the POLICE side panels.
"""
from brickagent import Assembly, ID, Pose, UP, check, connectors, move, spin


def li(stem, kind, pos):
    """Source connector address chosen by its part-local position."""
    cs = connectors(stem, kind)
    best = min(range(len(cs)), key=lambda i: sum((a - b) ** 2 for a, b in zip(cs[i].at, pos)))
    return (kind, best)


def R(*rows):
    return Pose(rot=tuple(float(v) for v in rows), t=(0.0, 0.0, 0.0))


# rear box parts: part up (-Y) points forward (-Z)
BOX = R(-1, 0, 0, 0, 0, 1, 0, 1, 0)       # part +Z points down
WIN = R(1, 0, 0, 0, 0, -1, 0, 1, 0)       # part +Z points up
PANEL_L = R(0, 0, -1, -1, 0, 0, 0, 1, 0)  # printed face toward -X
PANEL_R = R(0, 0, 1, 1, 0, 0, 0, 1, 0)    # printed face toward +X

TL = -18       # top of the low axle plates
HT = TL - 32   # top of the raised body plates


def build():
    m = Assembly("spy_trak")

    # ---- low axle plates and wheels ----
    front = m.add("3034", pose=move(0, TL, -120), color="black")
    rear = m.add("3666", pose=move(0, TL, 110), color="black")
    for sx in (1, -1):
        holder = m.attach("2458", to=front.hole.near((70 * sx, TL + 8, -130 if sx > 0 else -110)),
                          by=("stud", 0), orient=spin(UP, 90 * sx), color="black")
        m.attach("2515a", to=holder.pin[0], by=("socket", 0), flip=False, color="black")

        plate = m.attach("2444", to=rear.hole.near((50 * sx, TL + 8, 110)),
                         by=li("2444", "open", (-10, 0, -10) if sx > 0 else (-10, 0, 10)),
                         orient=ID if sx > 0 else spin(UP, 180), color="black")
        pin = m.attach("3673", to=plate.socket[0], by=("pin", 0), color="light grey")
        m.attach("2515a", to=pin.pin[1], by=("socket", 0), flip=True, color="black")

    # ---- risers and raised body plates ----
    fr = {}
    rr = {}
    for sx in (1, -1):
        fr[sx] = m.attach("3700", to=front.stud.near((30 * sx, TL, -130)),
                          by=li("3700", "hole", (-10, 24, 0)), orient=spin(UP, 90), color="black")
        rr[sx] = m.attach("3700", to=rear.stud.near((20 * sx - 10, TL, 110)),
                          by=li("3700", "hole", (-10, 24, 0)), orient=ID, color="black")
    body_f = m.attach("3032", to=fr[1].open.near((30, TL - 24, -110)),
                      by=li("3032", "hole", (-50, 8, -30)), orient=spin(UP, 90), color="blue")
    body_r = m.attach("3032", to=rr[1].open.near((30, TL - 24, 110)),
                      by=li("3032", "hole", (50, 8, -30)), orient=spin(UP, 90), color="black")

    # ---- cockpit with canopy ----
    blk = m.attach("3001", to=body_f.stud.near((30, HT, -110)),
                   by=li("3001", "hole", (30, 24, -10)), orient=ID, color="blue")
    slope = m.attach("3037", to=blk.stud.near((30, HT - 24, -110)),
                     by=li("3037", "hole", (-30, 24, 0)), orient=spin(UP, 180), color="blue")
    roof = m.attach("4315", to=slope.stud.near((-30, HT - 48, -110)),
                    by=li("4315", "hole", (-30, 8, 0)), orient=ID, color="black")
    m.attach("2507", to=roof.hinge[0], by=("hinge", 0), color="trans red")

    # ---- nose under the canopy ----
    m.attach("3795", to=body_f.hole.near((-10, HT + 8, -110)),
             by=li("3795", "stud", (50, 0, 10)), orient=spin(UP, 90), color="black")

    # ---- middle POLICE section with positioning rockets ----
    rockets = {}
    for sx in (1, -1):
        rockets[sx] = m.attach("3963", to=(body_f if sx > 0 else body_r).stud.near(
                                   (30 * sx, HT, -10 if sx > 0 else 10)),
                               by=li("3963", "hole", (0, 24, 0)),
                               orient=ID if sx > 0 else spin(UP, 180), color="black")
    slopes = {}
    for sx in (1, -1):
        slopes[sx] = m.attach("3298p53", to=rockets[sx].stud.near((30 * sx, HT - 24, -10)),
                              by=li("3298p53", "hole", (-10 * sx, 24, -20)),
                              align=((0, 0, -1), (sx, 0, 0)), color="black")
    m.attach("3020", to=slopes[1].stud.near((10, HT - 48, -10)),
             by=li("3020", "hole", (10, 8, -10)), orient=ID, color="blue")

    # ---- rear POLICE box, built sideways on a hinge tile ----
    tile = m.attach("4625", to=body_r.stud.near((-30, HT, 70)),
                    by=li("4625", "hole", (-30, 8, 0)), orient=ID, color="blue")
    cap = m.attach("4857", to=tile.hinge[0], by=("hinge", 0), orient=BOX, color="blue")
    c = cap.hole[0].at  # (x, y, z) of an inner hole on the +X side
    m.attach("2362ap54", to=cap.hole.near((30, c[1], c[2])), by=("stud", 0),
             orient=PANEL_R, color="black")
    m.attach("2362ap53", to=cap.hole.near((-30, c[1] + 20, c[2])), by=("stud", 0),
             orient=PANEL_L, color="black")
    top = max(range(len(cap.hole)), key=lambda i: (cap.hole[i].at[2], -cap.hole[i].at[0]))
    win = m.attach("4033", to=cap.hole[top], by=("open", 0), orient=WIN, color="blue")
    m.attach("3855b", to=win.hinge[0], by=("hinge", 0), orient=WIN, color="trans red")
    m.attach("4854", to=win.hole[3], by=li("4854", "open", (-30, 0, -30)), orient=BOX, color="blue")
    return m


if __name__ == "__main__":
    model = build()
    check(model)
