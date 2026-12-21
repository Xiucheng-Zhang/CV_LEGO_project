from brickagent import Assembly, UP, ID, at, spin, check, view, connectors, placement

GREEN = "green"
GREY = "light bluish grey"
TURN = spin(UP, 90)  # long axis along Z


def fit(m, stem, target, ttype, stype, want, color, **kw):
    """Attach `stem` to `target` so that the part origin lands at `want`."""
    taddr = getattr(target, ttype)
    srcs = connectors(stem, stype)
    for ti in range(len(connectors(target.what, ttype))):
        for si, src in enumerate(srcs):
            try:
                pose = placement(taddr[ti], src, **kw)
            except Exception:
                continue
            if all(abs(a - b) < 1e-6 for a, b in zip(pose.t, want)):
                return m.attach(stem, to=taddr[ti], by=(stype, si), color=color, **kw)
    raise ValueError(f"no placement of {stem} at {want}")


def build():
    m = Assembly("street_speeder")
    # chassis: rear 4x8 (z -80..80) and front 4x6 (z -200..-80), long along Z
    rear = m.add("3035", pose=TURN, color=GREY)
    front = m.add("3032", pose=at(z=-7) @ TURN, color=GREY)

    # green sill across the chassis joint, bridging the two halves
    fit(m, "3034", front, "stud", "hole", (0, -8, -80), GREEN, orient=ID)

    # wheel holders on the chassis, pins pointing outwards
    holders = {}
    for zc in (-160, 40):
        base = front if zc < -80 else rear
        for side in (-1, 1):
            h = fit(m, "2458", base, "stud", "hole", (side * 30, -24, zc), GREY,
                    align=((0, 0, -1), (side, 0, 0)))
            holders[zc, side] = h
            rim = m.attach("55981", to=h.pin[0], by=("socket", 0), color=GREY)
            m.attach("30648", to=rim.fixed[0], by=("fixed", 0), color="rubber black")

    # bumper bricks across the holders, then fender plates over the wheels
    fb = fit(m, "30414", holders[-160, -1], "stud", "hole", (0, -48, -150), "black", orient=ID)
    ff = fit(m, "3034", fb, "stud", "hole", (0, -56, -140), GREEN, orient=ID)
    rb = fit(m, "3001", holders[40, -1], "stud", "hole", (0, -48, 60), "red", orient=ID)
    fit(m, "3034", rb, "stud", "hole", (0, -56, 60), GREEN, orient=ID)

    # windscreen and roof
    ws = fit(m, "58181", ff, "stud", "hole", (0, -80, -90), "trans clear", orient=ID)
    fit(m, "3032", ws, "stud", "hole", (0, -88, -60), GREEN, orient=ID)
    return m


if __name__ == "__main__":
    model = build()
    check(model)
    view(model, "preview.png")
