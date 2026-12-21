from brickagent import Assembly, UP, spin, check, view


def wheels(m, brick, axle_slide):
    ax = m.attach("44294", to=brick.socket[0], by=("axle", 0), slide=axle_slide,
                  color="light bluish grey")
    for s, fl in ((50, False), (-50, True)):
        rim = m.attach("55982", to=ax.axle[0], by=("cross", 0), slide=s, flip=fl, color="white")
        m.attach("89201", to=rim.fixed[0], by=("fixed", 0), color="rubber black")
    return ax


def build():
    m = Assembly("f1_racer")
    ch = m.add("4282", pose=spin(UP, 90), color="light bluish grey")
    front = m.attach("3700", to=ch.stud.near((10, 0, -90)), by=("hole", 2),
                     orient=spin(UP, 90), color="dark bluish grey")
    wheels(m, front, -10)
    m.attach("93589", to=front.open.near((10, -24, -90)), by=("hole", 1), orient=spin(UP, 0),
             color="white")
    rear = m.attach("3701", to=ch.stud.near((10, 0, 110)), by=("hole", 6),
                    orient=spin(UP, 90), color="dark bluish grey")
    wheels(m, rear, -10)
    return m


if __name__ == "__main__":
    model = build()
    check(model)
    view(model, "preview.png")
