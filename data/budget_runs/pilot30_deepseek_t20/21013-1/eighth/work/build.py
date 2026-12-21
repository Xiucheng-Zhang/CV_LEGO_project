from brickagent import Assembly, spin, UP, check

# "Big Ben" mini build.
#   * black 6x10 platform
#   * a square tan tower of stacked 2x2 brick levels
#   * a clock band of four side-stud bricks, one per face, each carrying a
#     white round clock tile
#   * a 2x2 level above the clocks, a dark grey belfry band, a 2x2 cap
#     plate and a dark grey spire (slope + cone)
#   * a small tan building block at the front of the plaza
#   * dark green grass and the black "Big Ben" sign tile

# rotation (deg about UP) that points each holder's side stud outward
FACE_ROT = {(-10, -10): 0, (10, -10): 90, (10, 10): 180, (-10, 10): 270}
CORNERS = ((-10, -10), (10, -10), (-10, 10), (10, 10))
LEVELS = 4  # stacked 2x2 tower levels below the clock band


def build():
    m = Assembly("Big Ben")

    base = m.add("3033", color="black")

    # --- tower: 1x2 bricks (bottom level) + 1x1 bricks ---
    b1 = m.attach("3004", to=base.stud.near((-10, 0, -10)), by=("hole", 0), color="tan")
    b2 = m.attach("3004", to=base.stud.near((-10, 0, 10)), by=("hole", 0), color="tan")
    level = {}
    for pos in CORNERS:
        parent = b1 if pos[1] < 0 else b2
        level[pos] = m.attach("3005", to=parent.stud[0 if pos[0] < 0 else 1],
                              by=("hole", 0), color="tan")
    for _ in range(LEVELS - 2):
        level = {pos: m.attach("3005", to=s.stud[0], by=("hole", 0), color="tan")
                 for pos, s in level.items()}

    # --- clock band ---
    holders = {}
    for pos, rot in FACE_ROT.items():
        holders[pos] = m.attach("87087", to=level[pos].stud[0], by=("hole", 0),
                                orient=spin(UP, rot), color="white")
        m.attach("4150p03", to=holders[pos].open[0], by=("hole", 3), color="white")

    # --- cap plate, upper level, spire ---
    plate = m.attach("3022", to=holders[(-10, -10)].stud[0], by=("hole", 0), color="tan")
    upper = {pos: m.attach("3005", to=plate.stud.near((pos[0], 0, pos[1])),
                           by=("hole", 0), color="tan") for pos in CORNERS}
    belfry = {pos: m.attach("3024", to=upper[pos].stud[0], by=("hole", 0),
                            color="dark bluish grey") for pos in CORNERS}
    spire = m.attach("3688", to=belfry[(-10, -10)].stud[0], by=("hole", 0),
                     color="dark bluish grey")
    m.attach("59900", to=spire.open[0], by=("tube", 0), color="dark bluish grey")

    # --- lower building at the front (3 x 2 footprint) ---
    bld = {}
    for x in (-30, -10, 10):
        for z in (30, 50):
            bld[(x, z)] = m.attach("3005", to=base.stud.near((x, 0, z)),
                                   by=("hole", 0), color="tan")
    m.attach("3021", to=bld[(-30, 30)].stud[0], by=("hole", 0), color="tan")

    # --- plaza ---
    m.attach("3021", to=base.stud.near((-90, 0, -10)), by=("hole", 0), color="dark green")
    m.attach("3021", to=base.stud.near((-90, 0, 30)), by=("hole", 0), color="dark green")
    m.attach("4162p0g", to=base.stud.near((-70, 0, -30)), by=("hole", 0), color="black")

    return m


if __name__ == "__main__":
    model = build()
    check(model)
    model.write("model.mpd")
