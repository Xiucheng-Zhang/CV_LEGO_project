from brickagent import Assembly, ID, UP, check, measure, move, spin

TILT = spin((1, 0, 0), 60)


def stand(panel, base):
    """Kickstand on the back (local +Y side), as in the original."""
    sp = panel.attach("4477", to=base[0].hole.near((-90, 8, 30)), by=("stud", 0), orient=ID, color="white")
    elbows = []
    for x in (-30, 30):
        h = panel.attach("44301a", to=sp.hole.near((x, 16, 30)), by=("stud", 0), orient=spin(UP, -90), color="white")
        a = panel.attach("30553", to=h.hinge[0], by=("hinge", 0), yaw=45, color="white")
        ax = panel.attach("23948", to=a.cross[0], by=("axle", 0), slide=-100, color="light bluish grey")
        e = panel.attach("25214", to=ax.axle[0], by=("cross", 0), slide=-102, yaw=90 if x < 0 else -90, color="white")
        elbows.append(e)
    # short red axle joining the two elbow feet; also seated in the right elbow
    panel.attach("32062", to=elbows[0].cross[1], by=("axle", 0), slide=-12, color="red")
    return elbows


# Face grid in the panel frame: column c (0 = left) and row r (0 = top) of the 12x16 base.
def X(c):
    return -110 + 20 * c


def Z(r):
    return 30 - 20 * r


_TOP = {}


OFF = {"2420": (10, 10), "14719": (10, 10), "3176": (0, -10)}


def P(panel, stem, c0, c1, r0, r1, layer, rot=0, color="white"):
    """Place a part whose footprint covers cols c0..c1, rows r0..r1, resting on layer-1."""
    if stem not in _TOP:
        _TOP[stem] = measure(stem)[1][1]
    x = (X(c0) + X(c1)) / 2
    z = (Z(r0) + Z(r1)) / 2
    y = -8 * (layer - 1) - _TOP[stem]
    r = spin(UP, rot)
    ox, oz = OFF.get(stem, (0, 0))
    d = (r @ move(ox, 0, oz)).t
    return panel.add(stem, pose=move(x - d[0], y, z - d[2]) @ r, color=color)


def back(panel, base):
    """Bottom back brick and the four corner bumpers."""
    panel.attach("6111", to=base[3].hole.near((-90, 8, -270)), by=("stud", 0), orient=ID, color="white")
    for x in (-90, 90):
        for z, b in ((10, base[0]), (-250, base[3])):
            rb = panel.attach("3062b", to=b.hole.near((x, 8, z)), by=("open", 0), color="light bluish grey")
            panel.attach("2654a", to=rb.tube[0], by=("open", DISH[(x, z)]), color="white")


DISH = {(-90, 10): 2, (90, 10): 0, (-90, -250): 3, (90, -250): 1}


def face(panel, base):
    p = lambda *a, **k: P(panel, *a, **k)
    # ---- layer 1: red background and hidden supports
    p("4477", 1, 10, 0, 0, 1, color="red")
    p("3031", 0, 3, 1, 4, 1, color="red")
    p("3031", 8, 11, 1, 4, 1, color="red")
    for c in (0, 10):
        p("87079", c, c + 1, 5, 8, 1, rot=90, color="red")
        p("26603", c, c + 1, 9, 11, 1, rot=90, color="red")
    for r in (5, 7, 9):
        p("3034", 2, 9, r, r + 1, 1, color="dark turquoise")
    p("3795", 3, 8, 11, 12, 1)
    p("3832", 1, 10, 13, 14, 1)
    p("3023b", 0, 0, 13, 14, 1, rot=90, color="red")
    p("3023b", 11, 11, 13, 14, 1, rot=90, color="red")
    p("3666", 0, 5, 15, 15, 1)
    p("3666", 6, 11, 15, 15, 1)
    # ---- layer 2: dome, visor frame, lower face
    p("30565", 1, 4, 1, 4, 2, rot=180)
    p("30565", 7, 10, 1, 4, 2, rot=90)
    p("4477", 1, 10, 5, 5, 2)
    p("87079", 1, 4, 6, 7, 2, color="black")
    p("87079", 7, 10, 6, 7, 2, color="black")
    p("87079", 5, 6, 6, 9, 2, rot=90, color="black")
    p("87079", 1, 2, 8, 11, 2, rot=90, color="black")
    p("87079", 9, 10, 8, 11, 2, rot=90, color="black")
    p("87079", 4, 7, 10, 11, 2, color="black")
    p("2420", 3, 4, 8, 9, 2, color="red")
    p("2420", 7, 8, 8, 9, 2, color="red")
    p("25269", 3, 3, 11, 11, 2, color="black")
    p("25269", 8, 8, 11, 11, 2, rot=90, color="black")
    p("3623", 3, 5, 12, 12, 2)
    p("3623", 6, 8, 12, 12, 2)
    p("6636", 3, 8, 13, 13, 2)
    p("6636", 3, 8, 14, 14, 2)
    p("43722", 0, 1, 12, 14, 2)
    p("43723", 10, 11, 12, 14, 2)
    # ---- layer 3: spacers that lift the dome cap, lens and chin
    p("3623", 4, 4, 2, 4, 3, rot=90)
    p("3623", 7, 7, 2, 4, 3, rot=90)
    p("2450", 3, 5, 8, 10, 3, color="black")
    p("2450", 6, 8, 8, 10, 3, rot=-90, color="black")
    p("3623", 3, 5, 12, 12, 3)
    p("3623", 6, 8, 12, 12, 3)
    # ---- layer 4: dome cap, lens, chin
    p("30565", 2, 5, 1, 4, 4, rot=180)
    p("30565", 6, 9, 1, 4, 4, rot=90)
    p("41769", 2, 5, 7, 8, 4, rot=-90)
    p("41770", 6, 9, 7, 8, 4, rot=90)
    p("24307", 2, 3, 9, 10, 4)
    p("24307", 4, 5, 9, 10, 4, rot=90)
    p("24299", 6, 7, 9, 10, 4, rot=-90)
    p("24299", 8, 9, 9, 10, 4)
    p("43722", 3, 5, 11, 12, 4, rot=-90)
    chin = p("43723", 6, 8, 11, 12, 4, rot=90)
    panel.attach("98138", to=chin.stud.near((50, -32, -190)), by=("tube", 0), color="light bluish grey")


def build():
    panel = Assembly("panel")
    base = [panel.add("3029", pose=move(0, 0, z), color="white") for z in (0, -80, -160, -240)]
    for x in (-110, 110):
        panel.attach("2465", to=base[0].hole.near((x, 8, 30)), by=("stud", 0), orient=spin(UP, -90), color="white")
    stand(panel, base)
    back(panel, base)
    face(panel, base)
    model = Assembly("stormtrooper")
    model.add(panel, pose=TILT)
    return model


if __name__ == "__main__":
    m = build()
    check(m)
