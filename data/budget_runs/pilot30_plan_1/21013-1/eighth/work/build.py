"""A 44-piece miniature of Big Ben and its adjoining palace wing."""
from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly("Big Ben — reduced")
    base = model.add("3033", color="black")

    def on(part, support, target, hole=0, color="tan", orient=ID, by_type="hole"):
        return model.attach(part, to=support.stud.near(target),
                            by=(by_type, hole), orient=orient, color=color)

    on("4162p0g", base, (-70, 0, -50), color="black")
    on("3021", base, (-90, 0, -30), color="dark green")

    # Two solid lower stories, then three stories of clustered columns.
    lower = [on("3004", base, (30, 0, z)) for z in (-30, -10)]
    lower = [on("3004", b, (30, -24, z)) for b, z in zip(lower, (-30, -10))]
    band = on("3022", lower[0], (30, -48, -30))
    columns = [on("3062b", band, (x, -56, z), by_type="tube")
               for x in (30, 50) for z in (-30, -10)]
    middle_band = model.attach("3022", to=columns[0].open[0],
                               by=("hole", 0), orient=ID, color="tan")
    columns = [on("3062b", middle_band, (x, -88, z), by_type="tube")
               for x in (30, 50) for z in (-30, -10)]
    columns = [model.attach("3062b", to=c.open[0], by=("tube", 0),
                            orient=ID, color="tan") for c in columns]
    clock_floor = model.attach("3022", to=columns[0].open[0],
                               by=("hole", 0), orient=ID, color="tan")

    # Four concealed outward-facing holders, with a clock on every elevation.
    for x, z, angle in ((30, -30, 0), (50, -30, 90), (50, -10, 180), (30, -10, 270)):
        orientation = spin(UP, angle)
        holder = on("87087", clock_floor, (x, -144, z), orient=orientation, color="white")
        model.attach("4150p03", to=holder.open[0], by=("hole", 1),
                     orient=orientation @ spin((1, 0, 0), 90), color="white")
        if angle == 0:
            first_holder = holder
    cap = on("3022", first_holder, (30, -168, -30))
    neck = on("3022", cap, (30, -176, -30))
    spire = on("3688", neck, (30, -184, -30), color="dark bluish grey")
    model.attach("59900", to=spire.open[0], by=("tube", 0), orient=ID, color="dark bluish grey")

    # The low palace wing, offset behind the tower into an L-shaped grouping.
    walls = [on("3622", base, (-30, 0, z)) for z in (-10, 10)]
    walls = [on("3622", wall, (-30, -24, z)) for wall, z in zip(walls, (-10, 10))]
    cornice = on("3021", walls[0], (-30, -48, -10), hole=2)
    extension = on("3023b", walls[0], (10, -48, -10), orient=spin(UP, 90))
    for x in (-30, -10):
        on("3044b", cornice, (x, -56, -10), color="dark bluish grey")
    on("59900", cornice, (-50, -56, -10), by_type="tube")
    on("59900", extension, (10, -56, 10), by_type="tube")
    return model


if __name__ == "__main__":
    from brickagent import check
    model = build()
    check(model)
    model.write("model.mpd")
