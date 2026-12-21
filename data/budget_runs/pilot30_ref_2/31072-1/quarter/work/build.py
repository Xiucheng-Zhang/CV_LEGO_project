from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly("Extreme Engines — 28 piece racer")
    longitudinal = spin(UP, 90)
    chassis = model.add("4282", color="light bluish grey", pose=longitudinal)

    # A single bearing brick per axle replaces the original paired supports.
    for stem, support_z, hole, socket in (
        ("3700", -90, 2, 0),
        ("3701", 110, 6, 2),
    ):
        bearing = model.attach(
            stem, to=chassis.stud.near((10, 0, support_z)),
            by=("hole", hole), orient=longitudinal, color="dark bluish grey",
        )
        axle = model.attach("44294", to=bearing.socket[socket], by=("axle", 0),
                            orient=ID, slide=-10, color="light bluish grey")
        for side in (-1, 1):
            wheel = model.attach("55982", to=axle.axle[0], by=("cross", 0),
                                 orient=spin(UP, side * 90), slide=-side * 50,
                                 color="white")
            model.attach("89201", to=wheel.fixed[0], by=("fixed", 0),
                         orient=spin(UP, side * 90), color="rubber black")

    # The original stepped bracket supports both the nose and the cockpit hood.
    front = model.attach("11215", to=chassis.stud.near((10, 0, -50)),
                         by=("hole", 6), orient=spin(UP, 180), color="white")
    nose = model.attach("93589", to=front.stud.near((-10, -32, -90)),
                        by=("hole", 0), orient=ID, color="white")
    hood = model.attach("30350b", to=front.stud.near((-10, -32, -50)),
                        by=("hole", 1), orient=ID, color="white")
    model.attach("24299", to=nose.stud[0], by=("hole", 0),
                 orient=spin(UP, 90), color="dark azure")
    model.attach("24307", to=nose.stud[1], by=("hole", 0),
                 orient=spin(UP, -90), color="dark azure")

    # Broad cross plate ties the two curved blue sidepods to the spine.
    deck = model.attach("3795", to=chassis.stud.near((-10, 0, 50)),
                        by=("hole", 4), orient=ID, color="bright light orange")
    for x in (-50, -30, 30, 50):
        model.attach("61678", to=deck.stud.near((x, -8, 50)),
                     by=("hole", 2), orient=ID, color="dark azure")

    column = model.attach("4697b", to=hood.clip[0], by=("bar", 1),
                          orient=spin((1, 0, 0), 105) @ spin(UP, 90), color="light bluish grey")
    model.attach("30663", to=column.bar[2], by=("clip", 0),
                 orient=spin((1, 0, 0), -75), slide=-5.25, color="black")

    # The longer rear bearing raises the intake and tail without extra risers.
    rear = model.attach("11215", to=bearing.open.near((10, -24, 110)),
                        by=("hole", 8), orient=ID, color="white")
    model.attach("50943", to=rear.stud.near((-10, -56, 130)),
                 by=("hole", 1), orient=ID, color="pearl silver")
    model.attach("47759", to=rear.stud.near((-10, -56, 170)),
                 by=("hole", 4), orient=spin(UP, 180), color="white")
    return model


if __name__ == "__main__":
    from brickagent import check
    check(build())
