from brickagent import Assembly, ID, UP, at, check, connectors, placement, spin

LEFT = spin(UP, -90)    # slope faces -x
RIGHT = spin(UP, 90)    # slope faces +x
ALONG_Z = spin(UP, 90)  # long axis of a rectangular part along z


def near(part, kinds, x, z):
    """The connector of the given kinds on `part` closest to (x, z) horizontally."""
    best = None
    for k in kinds:
        for c in getattr(part, k):
            d = (c.at[0] - x) ** 2 + (c.at[2] - z) ** 2
            if best is None or d < best[0]:
                best = (d, c)
    return best[1]


def top(part, x, z):
    return near(part, ("stud", "open"), x, z)


def bottom(part, x, z):
    return near(part, ("hole",), x, z)


def put(m, stem, target, x, z, orient=ID, color=None, kind="hole"):
    """Attach `stem` onto connector `target` so that its origin lands at (x, z)."""
    kinds = ("stud", "open") if kind == "stud" else (kind,)
    for k in kinds:
        for i, src in enumerate(connectors(stem, k)):
            try:
                t = placement(target, src, orient=orient).t
            except Exception:
                continue
            if abs(t[0] - x) < 0.5 and abs(t[2] - z) < 0.5:
                return m.attach(stem, to=target, by=(k, i), orient=orient, color=color)
    raise ValueError(f"no {kind} of {stem} puts it at {(x, z)}")


def build():
    m = Assembly("shell tanker")

    # ---------------- truck: z -100..60 ----------------
    chassis = m.add("3034", pose=at(z=-1) @ ALONG_Z, color="black")
    put(m, "122c01", bottom(chassis, -10, -70), 0, -60, kind="stud", color="black")

    base = put(m, "4211", top(chassis, -10, -90), 0, -60, color="red")
    put(m, "3010", top(base, -30, -90), 0, -90, ID, "white")  # cab front below the windscreen
    door = m.attach("3821p60", to=base.stud[0], by=("hole", 0), orient=ID, color="white")
    m.attach("3822p60", to=base.stud[2], by=("hole", 0), orient=ID, color="white")
    ws = m.attach("3823", to=door.stud[0], by=("hole", 1), orient=ID, color="trans clear")
    m.attach("4213", to=ws.open[0], by=("hole", 0), orient=ID, color="white")

    # ---------------- trailer: z 40..280 ----------------
    rears = {}
    for s, rot in ((-1, LEFT), (1, RIGHT)):
        hull = put(m, "3660b", top(chassis, 10 * s, 50), 10 * s, 60, rot, "yellow")
        w1 = put(m, "3009", top(hull, 30 * s, 50), 30 * s, 100, ALONG_Z, "white")
        mid = put(m, "3660b", bottom(w1, 30 * s, 150), 10 * s, 160, rot, "yellow", kind="stud")
        w2 = put(m, "3009", top(mid, 30 * s, 170), 30 * s, 220, ALONG_Z, "white")
        put(m, "3037", top(w1, 30 * s, 70), 10 * s, 80, rot, "white")
        put(m, "3037", top(w1, 30 * s, 150), 10 * s, 160, rot, "white")
        put(m, "3037", top(w2, 30 * s, 230), 10 * s, 240, rot, "white")
        rears[s] = put(m, "3660b", bottom(w2, 30 * s, 250), 10 * s, 260, rot, "yellow", kind="stud")
    # one plate of spacing brings the rear wheels level with the truck's
    spacer = put(m, "3022", bottom(rears[-1], -10, 250), 0, 260, kind="stud", color="black")
    put(m, "122c01", bottom(spacer, -10, 250), 0, 260, kind="stud", color="black")
    return m


if __name__ == "__main__":
    from brickagent import connections, parts
    model = build()
    print(len(parts(model)), "parts;", len(connections(model).components), "components")
    check(model)
