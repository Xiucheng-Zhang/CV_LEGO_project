from brickagent import Assembly, UP, ID, at, spin, placement


def build():
    m = Assembly("Christmas Train")

    # ---- running gear: one wheel holder + two wheels per car ----
    specs = [(0, "3795", 5), (140, "3020", 3), (280, "3795", 5)]
    risers = ["black", "pearl gold", "black"]
    floors = {}
    for (cz, stem, fh), rc in zip(specs, risers):
        holder = m.add("4600", pose=at(z=cz / 20), color="black")
        m.attach("93595", to=holder.hinge[0], by=("hinge", 0), color="black")
        m.attach("93595", to=holder.hinge[1], by=("hinge", 0), color="black")
        riser = m.attach("3024", to=holder.stud[0], by=("hole", 0), color=rc)
        floors[cz] = m.attach(stem, to=riser.stud[0], by=("hole", fh),
                              orient=spin(UP, 90), color="red")

    # ---- couplers between the cars ----
    for cz in (0, 140):
        for x in (-10, 10):
            m.attach("3710", to=floors[cz].stud.near((x, -16, cz + 50)),
                     by=("hole", 0), orient=spin(UP, 90), color="red")

    f1, f2, f3 = floors[0], floors[140], floors[280]

    # ---- locomotive ----
    for x in (-10, 10):
        m.attach("3666", to=f1.stud.near((x, -16, -50)), by=("hole", 0),
                 orient=spin(UP, 90), color="red")
    for x in (-10, 10):
        m.attach("61409b", to=f1.stud.near((x, -16, -50)), by=("hole", 0),
                 orient=spin(UP, 90), color="black")
    m.attach("4740", to=f1.stud.near((10, -16, -50)), by=("tube", 0),
             color="pearl gold")
    boiler = m.attach("6143", to=f1.stud.near((10, -16, -10)), by=("hole", 0),
                      orient=spin(UP, 90), color="red")
    m.attach("3062b", to=f1.stud.near((10, -16, -30)), by=("tube", 0),
             color="red")
    m.attach("6141", to=f1.stud.near((10, -16, -30)), by=("tube", 0),
             color="red")
    windows1 = []
    for x in (-10, 10):
        windows1.append(m.attach("60592c01", to=f1.stud.near((x, -16, 30)),
                                 by=("hole", 0), orient=spin(UP, 90), color="red"))
    m.attach("88930", to=windows1[1].open[0], by=("hole", 0),
             orient=spin(UP, 90), color="dark green")

    # ---- cargo car ----
    for z in (130, 150):
        m.attach("15068", to=f2.stud.near((10, -16, z)), by=("hole", 2),
                 orient=spin(UP, 90), color="dark green")
    cols = []
    for x, z in ((-10, 110), (10, 170)):
        c = m.attach("3062b", to=f2.stud.near((x, -16, z)), by=("tube", 0),
                     color="white")
        m.attach("6141", to=c.open[0], by=("tube", 0), color="red")
        cols.append(c)
    m.attach("6141", to=cols[0].open[0], by=("tube", 0), color="pearl gold")

    # ---- passenger car ----
    for x in (-10, 10):
        for z in (250, 290):
            m.attach("60592c01", to=f3.stud.near((x, -16, z)), by=("hole", 0),
                     orient=spin(UP, 90), color="red")
    m.attach("88930", to=f3.stud.near((10, -16, 250)), by=("hole", 0),
             orient=spin(UP, 90), color="dark green")
    return m


if __name__ == "__main__":
    from brickagent import check, parts, connections, clashes, view
    m = build()
    print("parts", len(parts(m)))
    print("components", len(connections(m).components))
    print("clashes", clashes(m))
    check(m)
    view(m, "preview.png")
