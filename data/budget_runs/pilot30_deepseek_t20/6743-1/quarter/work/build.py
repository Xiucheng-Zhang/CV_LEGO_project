from brickagent import Assembly, at, spin, UP, ID, move, check, connectors


def seat(m, stem, stud, center, color, yaw=None, **kw):
    """Attach `stem` to `stud`, choosing the hole that lands its origin nearest `center`."""
    best = None
    for i, h in enumerate(connectors(stem, "hole")):
        hx, hy, hz = h.at
        if yaw == 180:
            hx, hz = -hx, -hz
        org = (stud.at[0] - hx, stud.at[1] - hy, stud.at[2] - hz)
        d = sum((org[k] - center[k]) ** 2 for k in range(3))
        if best is None or d < best[0]:
            best = (d, i)
    if yaw is not None:
        return m.attach(stem, to=stud, by=("hole", best[1]), yaw=yaw, color=color, **kw)
    return m.attach(stem, to=stud, by=("hole", best[1]), orient=ID, color=color, **kw)


def build():
    m = Assembly("speeder")
    floor = m.add("3035", color="light bluish grey")

    # side rails + wheels near the ends of the car
    mounts = {}
    for sgn in (-1, 1):
        rail = seat(m, "3460", floor.stud.near((-70, 0, 30 * sgn)), (0, -8, 30 * sgn), "green")
        for xc in (-60, 60):
            mount = seat(m, "2458", rail.stud.near((xc, -8, 30 * sgn)), (xc, -32, 30 * sgn),
                         "light bluish grey", yaw=(0 if sgn < 0 else 180))
            mounts[(xc, sgn)] = mount
            rim = m.attach("55981", to=mount.pin[0], by=("socket", 0), slide=14,
                           color="light bluish grey")
            m.attach("30648", to=rim.fixed[0], by=("fixed", 0), color="rubber black")

    # green body deck resting on the four wheel mounts
    body = seat(m, "3032", mounts[(60, 1)].stud[0], (0, -40, 0), "green")

    # racing stripe down the hood
    for zz in (-10, 10):
        seat(m, "2431", body.stud.near((-50, -40, zz)), (-50, -48, zz), "white")

    # cabin walls (raised green block toward the rear)
    cab = {}
    for zz in (-10, 10):
        cab[zz] = seat(m, "3004", body.stud.near((20, -40, zz)), (20, -64, zz), "green")

    def cabin_studs(zz):
        return cab[zz].stud.near((10, -64, zz))

    # front headlight tiles + rear tail-light plates (outer edges)
    for zz in (-30, 30):
        seat(m, "3069b", body.stud.near((-50, -40, zz)), (-50, -48, zz), "yellow")
        seat(m, "3023b", body.stud.near((50, -40, zz)), (50, -48, zz), "red")

    # windscreen on the cabin roof
    for zz in (-10, 10):
        seat(m, "54200", cabin_studs(zz), (10, -64, zz), "trans clear")

    # nose bricks on the floor at the very front
    for zz in (-10, 10):
        seat(m, "3004", floor.stud.near((-70, 0, zz)), (-70, -24, zz), "green")

    return m


if __name__ == "__main__":
    mdl = build()
    check(mdl)
    mdl.write("model.mpd")
