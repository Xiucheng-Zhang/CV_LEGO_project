from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly("reduced_semi_tractor")
    longitudinal = spin(UP, 90)
    left = model.add("2465", pose=move(-10, 0, 100) @ longitudinal,
                     color="light grey")

    for z in (-40, 180, 240):
        axle = model.attach("6157", to=left.hole.near((-10, 24, z-10)),
                            by=("stud", 0), orient=ID, color="black")
        for side in range(2):
            rim = model.attach("6014a", to=axle.hinge[side],
                               by=("hinge", 0), color="white")
            model.attach("6015", to=rim.fixed[0],
                         by=("fixed", 0), color="black")

    nose = model.attach("3010", to=left.stud.near((-10, 0, 10)),
                        by=("hole", 1), orient=ID, color="red")
    hood = model.attach("4858", to=nose.stud[0],
                        by=("hole", 2), orient=ID, color="black")
    glass = model.attach("2437", to=hood.stud[0],
                         by=("hole", 0), orient=ID, color="trans light blue")

    floor = model.attach("3032", to=left.stud.near((-10, 0, 50)),
                         by=("hole", 2), orient=longitudinal, color="black")
    doors = []
    for stem, x in (("3189", -30), ("3188", 30)):
        doors.append(model.attach(stem, to=floor.stud.near((x, -8, 150)),
                                  by=("hole", 0), orient=spin(UP, 180), color="red"))

    # Both door-top studs support the full-width sleeper wall.
    wall = model.attach("4215b", to=doors[0].stud[0],
                        by=("hole", 0), orient=ID, color="black")
    holder = model.attach("4315", to=wall.open[0],
                          by=("hole", 0), orient=ID, color="black")
    model.attach("4474", to=holder.hinge[0],
                 by=("hinge", 0), orient=spin((1, 0, 0), 2), color="black")
    scene = Assembly("semi_tractor")
    scene.add(model, pose=spin(UP, -60))
    return scene


if __name__ == "__main__":
    from brickagent import check
    model = build()
    check(model)
    model.write("model.mpd")
