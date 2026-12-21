from brickagent import Assembly, UP, ID, at, spin, check, view, parts, connections


def build():
    model = Assembly("truck")

    base_a = model.add("3832", color="dark bluish grey", pose=at(z=-1))
    base_b = model.add("3832", color="dark bluish grey", pose=at(z=1))

    for x in [70, -30, -90]:
        for side, yaw in ((1, 90), (-1, -90)):
            support = base_b if side > 0 else base_a
            z = 30 if side > 0 else -10
            mount = model.attach(
                "4488",
                to=support.hole.near((x, 8, z)),
                by=("stud", 0),
                orient=spin(UP, yaw),
                color="black",
            )
            rim = model.attach("6014a", to=mount.hinge[0], by=("hinge", 0),
                               color="light bluish grey")
            model.attach("87697", to=rim.fixed[0], by=("fixed", 0),
                         color="rubber black")

    bed = model.attach("3032", to=base_b.stud.near((10, 0, 30)), by=("hole", 14), color="green")
    cab = model.attach("3020", to=base_b.stud.near((90, 0, 30)),
                       by=("hole", 3), color="dark bluish grey")

    # rear operator seat on the exposed chassis
    model.attach("4079", to=base_a.stud.near((-80, 0, 10)), by=("hole", 0),
                 yaw=180, color="blue")

    # green cab block, stacked plates
    prev = cab
    for i in range(5):
        plate = model.attach("3021", to=prev.stud[0], by=("hole", 0), color="green")
        prev = plate

    # low front hood with twin orange headlights
    hood = model.attach("3023b", to=cab.stud.near((130, 0, 20)),
                        by=("hole", 0), yaw=-90, color="green")
    for st in hood.stud:
        model.attach("6141", to=st, by=("tube", 0), color="trans orange")

    # roof beacon and clear windshield slopes
    beacon = model.attach("3062b", to=prev.stud.near((90, -56, 20)),
                          by=("tube", 0), color="black")
    model.attach("58176", to=beacon.open[0], by=("post", 0),
                 color="trans orange")
    for z in (10, 30):
        model.attach("54200", to=prev.stud.near((110, -56, z)),
                     by=("hole", 0), yaw=0, color="trans clear")

    # crane pillar
    pillar = model.attach("3941", to=bed.stud.near((-30, 0, 20)),
                          by=("hole", 0), color="yellow")
    pillar = model.attach("3941", to=pillar.stud[0], by=("hole", 0), color="yellow")

    arm1 = model.attach("30387", to=pillar.stud[0], by=("hole", 0),
                        orient=ID, color="yellow")
    arm2 = model.attach("30387", to=arm1.hinge[0], by=("hinge", 1),
                        yaw=60, color="yellow")

    # black stakes along the bed
    stakes = []
    for x in (-50, 10):
        for z in (-30, 30):
            stakes.append(model.attach("87617", to=bed.stud.near((x, 0, 20 + z)),
                                       by=("tube", 0), color="black"))

    # hanging yellow claws
    for st in (stakes[0], stakes[1], stakes[2]):
        model.attach("92220", to=st.bar[0], by=("clip", 0), color="yellow")

    scene = Assembly("logging truck")
    scene.add(model, pose=spin(UP, 180))
    return scene


if __name__ == "__main__":
    m = build()
    for i, p in enumerate(parts(m)):
        print(i, p.stem, p.pos)
    print("pieces", len(parts(m)), "components", len(connections(m).components))
    check(m)
    view(m, "preview_wide.png")
