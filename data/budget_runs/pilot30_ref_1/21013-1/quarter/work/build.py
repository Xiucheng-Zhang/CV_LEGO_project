"""A compact Big Ben: a columned tower, four clocks and the palace wing."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly("Big Ben — compact")
    base = model.add("3033", color="black")

    def put(part, x, y, z, color="tan", turn=0):
        return model.add(part, pose=move(x, y, z) @ spin(UP, turn), color=color)

    # The black display plinth retains its printed name and a small lawn.
    put("4162p0g", 0, -8, -50, "black")
    put("4162", 0, -8, 50, "light bluish grey")
    for x in (-90, 90):
        put("2431", x, -8, 0, "light bluish grey", 90)
    for x in (-50, 10):
        put("3021", x, -8, -20, "dark green")

    # Solid lower walls become four stone columns above the palace roof.
    # Thin square courses tie the columns together.
    supports = [base] * 4
    corners = [(50, -30), (50, -10), (70, -30), (70, -10)]
    for floor in range(4):
        stem = "3005" if floor < 2 else "3062b"
        bottom = "hole" if floor < 2 else "tube"
        for course in range(2):
            next_supports = []
            for s, (x, z) in zip(supports, corners):
                target = (s.stud[0] if floor < 2 else s.open[0]) if course else s.stud.near((x, -1000, z))
                column = model.attach(stem, to=target, by=(bottom, 0),
                                      orient=ID, color="tan")
                next_supports.append(column)
            supports = next_supports
        top = supports[0].stud[0] if floor < 2 else supports[0].open[0]
        band = model.attach("3022", to=top,
                            by=("hole", 0), orient=ID, color="tan")
        supports = [band] * 4

    # Each corner supports one outward-facing clock. The off-centre underside
    # holes in the round clock tiles centre all four dials on the tower.
    clock_corners = [(50, -30), (70, -30), (70, -10), (50, -10)]
    for i, (x, z) in enumerate(clock_corners):
        turn = spin(UP, i * 90)
        holder = model.attach("87087", to=band.stud.near((x, -224, z)),
                              by=("hole", 0), orient=turn, color="white")
        model.attach("4150p03", to=holder.open[0], by=("hole", 1),
                     orient=turn @ spin((1, 0, 0), 90), color="white")
    cap = put("3022", 60, -256, -20)
    # A gray collar separates the stone clock chamber from its pointed roof.
    front = None
    for i in (0, 2):
        p = model.attach("3024", to=cap.stud[i], by=("hole", 0),
                         orient=ID, color="dark bluish grey")
        if i == 0:
            front = p
    model.attach("3069b", to=cap.stud[1], by=("hole", 0),
                 orient=ID, color="dark bluish grey")
    roof = model.attach("3688", to=front.stud[0], by=("hole", 0),
                        orient=ID, color="dark bluish grey")
    model.attach("59900", to=roof.open[0], by=("tube", 0),
                 orient=ID, color="dark bluish grey")

    # The lower palace wing uses long bricks for its solid walls, round
    # end columns, horizontal cornices, and four pitched roof sections.
    for y in (-24, -56):
        for z in (10, 30):
            put("3062b", -50, y, z)
            put("3622", -10, y, z)
            put("3004", 40, y, z)
            put("3062b", 70, y, z)
    for y in (-32, -64):
        for x in (-30, 30):
            put("3021", x, y, 20)
        put("3023b", 70, y, 20, turn=90)
    for x in (-50, -10, 30, 70):
        put("3044b", x, -88, 20, "dark bluish grey")
    for x in (-30, 10):
        for z in (10, 30):
            put("59900", x, -88, z)
    return model


if __name__ == "__main__":
    from brickagent import check
    check(build())
