from brickagent import Assembly, at, check, connections, parts


def build():
    """A small Brandenburg Gate: grey platform, colonnaded gate with a green roof,
    two lower wings with green roofs, and a quadriga on top."""
    m = Assembly("Brandenburg Gate")

    # --- platform: two 6x10 plates -> 20 studs wide, 6 deep ---
    bl = m.add("3033", pose=at(x=-5), color="dark bluish grey")
    br = m.add("3033", pose=at(x=5), color="dark bluish grey")

    # --- a plate spanning the seam joins the two base plates ---
    m.attach("3020", to=bl.stud.near((-10, 0, 30)), by=("hole", 5), color="tan")

    # --- central gate: six round columns, 3 bricks tall, on the front row ---
    cols = {}
    for x in (-110, -70, -30, 10, 50, 90):
        plate = bl if x < 0 else br
        c = m.attach("3062b", to=plate.stud.near((x, 0, -10)), color="tan")
        c = m.attach("3062b", to=c.open[0], color="tan")
        c = m.attach("3062b", to=c.open[0], color="tan")
        cols[x] = c

    # --- architrave: two 2x6 plates meeting at the centre ---
    beamL = m.attach("3795", to=cols[-110].open[0], by=("hole", 0), color="tan")
    beamR = m.attach("3795", to=cols[10].open[0], by=("hole", 0), color="tan")

    # --- green roof: tiles along the architrave ---
    for x, z in ((-110, -10), (-70, -10), (50, -10), (90, -10), (-110, 10), (90, 10)):
        beam = beamL if x < 0 else beamR
        m.attach("3069b", to=beam.stud.near((x, -80, z)), by=("hole", 0), color="sand green")

    # --- quadriga: four horses carrying a carriage ---
    horses = []
    for x in (-30, -10, 10, 30):
        beam = beamL if x < 0 else beamR
        horses.append(m.attach("3062b", to=beam.stud.near((x, -80, -10)), color="tan"))
    carriage = m.attach("3020", to=horses[0].open[0], by=("hole", 0), color="tan")
    figure = m.attach("6141", to=carriage.stud.near((-10, -88, -10)), by=("tube", 0),
                      color="light bluish grey")
    m.attach("3070b", to=figure.stud[0], by=("hole", 0), color="tan")

    # --- wings: fence colonnade + plate + green roof tiles ---
    for wx, bx in ((-160, bl), (160, br)):
        f = m.attach("30055", to=bx.stud.near((wx - 10, 0, -10)), by=("hole", 1), color="tan")
        wb = m.attach("3020", to=f.open[0], by=("hole", 0), color="tan")
        for dx in (-30, 10):
            m.attach("3069b", to=wb.stud.near((wx + dx, -56, -10)), by=("hole", 0), color="sand green")

    # --- label tile on the platform ---
    m.attach("4162p07", to=bl.stud.near((-10, 0, -30)), by=("hole", 0), color="black")

    return m


if __name__ == "__main__":
    model = build()
    print(len(parts(model)), "pieces;", len(connections(model).components), "components")
    check(model)
