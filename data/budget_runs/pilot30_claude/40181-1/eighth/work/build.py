from brickagent import Assembly, ID, UP, check, connectors, move, spin

R90 = spin(UP, 90)


def _rot(pose, v):
    r = pose.rot
    return tuple(r[3 * i] * v[0] + r[3 * i + 1] * v[1] + r[3 * i + 2] * v[2] for i in range(3))


def put(m, stem, target, center, color, orient=ID, src="hole", dst="stud", **kw):
    """Attach `stem` so its origin lands at `center` (x, z) via any matching connector pair."""
    for t in getattr(target, dst):
        for c in connectors(stem, src):
            p = _rot(orient, c.at)
            if abs(t.at[0] - p[0] - center[0]) < 1e-6 and abs(t.at[2] - p[2] - center[1]) < 1e-6:
                return m.attach(stem, to=t, by=(src, c.index), orient=orient, color=color, **kw)
    raise ValueError(f"no fit for {stem} at {center}")


def build():
    m = Assembly("pizza_place")
    tan, grey = "medium nougat", "light bluish grey"

    # 6x8 base, long side along Z (x -80..40, z -90..70)
    base = m.add("3036", pose=move(-20, 0, -10) @ R90, color="black")

    # ground floor: two long side walls (z -10..70)
    low_l = put(m, "15533", base, (-70, 30), tan, orient=R90)
    low_r = put(m, "15533", base, (30, 30), tan, orient=R90)

    # grey lintel across the shop front
    lintel = put(m, "3666", low_l, (-20, 0), grey)

    # first floor: side walls at the back half
    mid_l = put(m, "98283", low_l, (-70, 50), tan, orient=R90)
    mid_r = put(m, "98283", low_r, (30, 50), tan, orient=R90)

    # second floor: back wall corners with a window between them, then the roof
    top_l = put(m, "98283", mid_l, (-60, 60), tan)
    put(m, "98283", mid_r, (20, 60), tan)
    roof = put(m, "3795", top_l, (-20, 50), grey)

    # tricolor awning hanging forward off the lintel
    for x, c in ((-50, "green"), (-30, "white"), (-10, "red")):
        put(m, "11477", lintel, (x, -10), c)

    # pizza sign hanging from the roof above the awning
    holder = put(m, "11211", roof, (-20, 40), "red", src="stud", dst="hole")
    m.attach("4150p02", to=holder.open[0], by=("hole", 1), color="yellow")
    return m


if __name__ == "__main__":
    from brickagent import view
    model = build()
    check(model)
    view(model, "preview.png")
