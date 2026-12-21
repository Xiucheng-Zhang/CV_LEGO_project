from brickagent import Assembly, ID, UP, at, spin, check

WHITE = "white"


def build():
    m = Assembly("sheep")

    base = m.add("3958", color="black")                       # 6x6 plate, studs up

    # ---------------- legs ----------------
    legs = {}
    for xo in (-1, 1):
        legs[xo] = m.attach("3004", to=base.stud.near((xo * 20, 0, -20)),
                            by=("hole", 0), orient=ID @ spin(UP, 90),
                            color="light bluish grey")

    # ---------------- body: 22885 columns, side studs facing -Z ----------------
    body = {}
    for xo in (-1, 1):
        below = legs[xo]
        col = []
        for _ in range(2):
            b = m.attach("22885", to=below.stud[0], by=("hole", 0), orient=ID, color=WHITE)
            col.append(b)
            below = b
        body[xo] = col

    # ---------------- head ----------------
    head = {xo: m.attach("22885", to=body[xo][1].stud[0], by=("hole", 0), orient=ID, color=WHITE)
            for xo in (-1, 1)}

    # ---------------- wool ----------------
    for xo in (-1, 1):
        for b in body[xo]:
            for c in b.open:
                m.attach("98138", to=c, by=("tube", 0), color=WHITE)

    # head side studs: open[0]=(-10,10) open[1]=(10,10) open[2]=(-10,30) open[3]=(10,30)
    m.attach("98138pz1", to=head[-1].open[1], by=("tube", 0), color="black")   # eyes
    m.attach("98138pz1", to=head[1].open[0], by=("tube", 0), color="black")
    m.attach("98138", to=head[-1].open[0], by=("tube", 0), color=WHITE)
    m.attach("98138", to=head[1].open[1], by=("tube", 0), color=WHITE)
    # gray brow bar across the upper head studs
    m.attach("3710", to=head[-1].open[2], by=("hole", 0), color="light bluish grey")

    # ---------------- ears ----------------
    m.attach("11477", to=head[-1].stud[0], by=("hole", 1), orient=spin(UP, 90),
             color="light bluish grey")
    m.attach("11477", to=head[1].stud[1], by=("hole", 1), orient=spin(UP, -90),
             color="light bluish grey")

    # ---------------- eggs ----------------
    for (gx, gz), dome, basecol in ((( 50,  50), "30367b", "medium azure"),
                                    ((-50,  50), "30367b", "dark turquoise")):
        bot = m.attach("3941", to=base.stud.near((gx, 0, gz)), by=("hole", 0), color="yellow")
        m.attach(dome, to=bot.stud[0], by=("hole", 0), color=basecol)

    # ---------------- flower ----------------
    m.attach("95343", to=base.stud.near((50, 0, -50)), by=("hole", 0), color="reddish brown")
    stem = m.attach("3062b", to=base.stud.near((-50, 0, 0)), by=("tube", 0), color="green")
    leaves = m.attach("32607", to=stem.open[0], by=("tube", 0), orient=spin(UP, -90), color="bright green")
    m.attach("11477", to=leaves.open[0], by=("hole", 1), color="coral")

    # ---------------- tail & head fluff ----------------
    m.attach("98138", to=head[-1].stud[1], by=("tube", 0), color=WHITE)
    m.attach("98138", to=head[1].stud[0], by=("tube", 0), color=WHITE)

    # ---------------- lime ground ----------------
    m.attach("3023b", to=base.stud.near((-50, 0, -50)), by=("hole", 0), color="lime")
    m.attach("3023b", to=base.stud.near((50, 0, -30)), by=("hole", 0), color="lime")

    # ---------------- third egg ----------------
    egg3 = m.attach("3003", to=base.stud.near((50, 0, 10)), by=("hole", 0), color="orange")
    m.attach("24947", to=egg3.stud[0], by=("tube", 0), color="red")

    return m


if __name__ == "__main__":
    model = build()
    check(model)
