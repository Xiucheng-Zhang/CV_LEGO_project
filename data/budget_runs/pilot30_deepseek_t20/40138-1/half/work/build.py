from brickagent import Assembly, ID, UP, move, spin


def build():
    m = Assembly("model")
    centers = [(-120, "red"), (0, "red"), (120, "white")]

    bases = []
    for zc, col in centers:
        bases.append(m.add("3795", pose=move(0, 0, zc) @ spin(UP, 90),
                           color=col))

    # Couplers bridge each pair of car bases along the train's long axis.
    for z in (-60, 60):
        target = bases[0 if z < 0 else 1].stud.near(
            (10, 0, z + (-40 if z < 0 else 40))
        )
        m.attach("3460", to=target, by=("hole", 0),
                 orient=spin(UP, 90), color="red")

    # Two axle assemblies under each car; two spacer plates clear the wheels.
    spacer_cols = ["red"] * 10 + ["dark green"] * 8
    ci = 0
    for bi, base in enumerate(bases):
        zc = centers[bi][0]
        for zo in (-30, 30):
            z0 = zc + zo
            p = m.attach("3023b", to=base.hole.near((10, 8, z0 + 10)),
                         by=("stud", 0), orient=spin(UP, 90),
                         color=spacer_cols[ci])
            ci += 1
            p2 = m.attach("3023b", to=p.hole.near((10, 16, z0 + 10)),
                          by=("stud", 0), orient=spin(UP, 90),
                          color=spacer_cols[ci])
            ci += 1
            holder = m.attach("4600", to=p2.hole.near((10, 24, z0 + 10)),
                              by=("stud", 2), orient=ID, color="black")
            for j in (0, 1):
                m.attach("93595", to=holder.hinge[j], by=("hinge", 0),
                         color="black")

    # Low body layer over the couplers.
    m.add("3020", pose=move(0, -16, -120) @ spin(UP, 90), color="red")
    m.add("3020", pose=move(0, -16, 0) @ spin(UP, 90), color="dark green")
    m.add("3020", pose=move(0, -16, 120) @ spin(UP, 90), color="red")

    # Upper deck: 4x4 over the locomotive, 2x8 over the coach.
    m.add("3031", pose=move(0, -24, -120) @ spin(UP, 90), color="red")
    passenger_upper = m.add("3034", pose=move(0, -24, 120) @ spin(UP, 90),
                            color="white")

    # Curved dark-green roofs.
    m.add("88930", pose=move(0, -24, -120) @ spin(UP, 90),
          color="dark green")
    m.add("88930", pose=move(0, -16, 0) @ spin(UP, 90),
          color="dark green")
    # Tall red-framed window walls form the passenger coach cabin.
    for z in (100, 140):
        for x in (-10, 10):
            m.attach("60592c01",
                     to=passenger_upper.stud.near((x, -24, z - 10)),
                     by=("hole", 0), orient=spin(UP, 90), color="red")
    for x in (-10, 10):
        m.add("6191", pose=move(x, -104, 120) @ spin(UP, 90),
              color="dark green")

    return m


if __name__ == "__main__":
    from brickagent import check, clashes, connections, parts, view
    model = build()
    print("parts", len(parts(model)))
    print("components", len(connections(model).components))
    print("clashes", clashes(model))
    print(check(model))
    view(model, "preview.png")
    model.write("model.mpd")
