from brickagent import Assembly, UP, spin


def build():
    """A minimal, 19 piece tribute to the Bricktober Town Hall.

    A tan hall with a green sloped roof, a narrow clock tower topped by a grey
    dome, standing on a dark plinth trimmed with green and red flowers.
    """
    m = Assembly("town hall")

    base = m.add("3036", color="black")                       # 6x8 plinth

    # --- main hall: two tan storeys on a 3 x 2 footprint -------------
    core1 = m.attach("3003", to=base.stud.near((-30, 0, -30)), by=("hole", 0), color="tan")
    side1 = m.attach("3004", to=base.stud.near((10, 0, -30)), by=("hole", 0),
                     orient=spin(UP, 90), color="tan")
    core2 = m.attach("3003", to=core1.stud[0], by=("hole", 0), color="tan")
    side2 = m.attach("3004", to=side1.stud[0], by=("hole", 0),
                     orient=spin(UP, 90), color="tan")

    # --- narrow clock tower with a wide grey dome -------------------
    tower = m.attach("3004", to=core2.stud[0], by=("hole", 0), color="tan")
    sign = m.attach("11211", to=tower.stud[0], by=("hole", 0), color="tan")
    m.attach("4150p03", to=sign.open[0], by=("hole", 0), color="white")   # clock face
    m.attach("30367b", to=sign.stud[0], by=("hole", 0), color="light bluish grey")

    # --- green hip roof around the tower ----------------------------
    m.attach("54200", to=core2.stud[1], by=("hole", 0), color="sand green", yaw=0)
    m.attach("54200", to=core2.stud[3], by=("hole", 0), color="sand green", yaw=0)
    m.attach("54200", to=side2.stud[0], by=("hole", 0), color="sand green", yaw=270)
    m.attach("54200", to=side2.stud[1], by=("hole", 0), color="sand green", yaw=90)

    # --- plaza: green trim + flowers --------------------------------
    m.attach("3023b", to=base.stud.near((-50, 0, -50)), by=("hole", 0), color="green")
    m.attach("3023b", to=base.stud.near((-70, 0, -10)), by=("hole", 0), color="green")
    m.attach("6141", to=base.stud.near((-10, 0, -50)), by=("tube", 0), color="red")
    m.attach("6141", to=base.stud.near((30, 0, -50)), by=("tube", 0), color="red")
    m.attach("54200", to=base.stud.near((10, 0, -50)), by=("hole", 0), color="sand green", yaw=180)
    m.attach("54200", to=base.stud.near((50, 0, -50)), by=("hole", 0), color="sand green", yaw=180)
    return m


if __name__ == "__main__":
    from brickagent import check, parts, view

    model = build()
    print("pieces:", len(parts(model)))
    check(model)
    print("connected:", "ok")
    for az in (30, 120, 210, 300):
        view(model, f"build_{az}.png", az=az, el=25)
