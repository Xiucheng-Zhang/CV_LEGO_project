from brickagent import (
    Assembly,
    check,
    clashes,
    connections,
    move,
    parts,
    view,
)


def build():
    m = Assembly("model")
    base = m.add("3032", color="light grey")

    lw = m.attach(
        "30355",
        to=base.stud.near((-50, 0, -10)),
        by=("hole", 24),
        yaw=-90,
        color="light grey",
    )
    rw = m.attach(
        "30356",
        to=base.stud.near((50, 0, -10)),
        by=("hole", 20),
        yaw=-90,
        color="light grey",
    )

    ls = m.attach(
        "3008",
        to=base.stud.near((-10, 0, 30)),
        by=("hole", 0),
        yaw=-90,
        color="white",
    )
    m.attach(
        "3008",
        to=base.stud.near((10, 0, 30)),
        by=("hole", 0),
        yaw=-90,
        color="white",
    )

    tail = m.attach(
        "2413",
        to=ls.stud.near((-10, 0, 150)),
        by=("hole", 10),
        yaw=90,
        color="light grey",
    )
    m.attach("2626", to=base.hole.near((0, 8, -30)), by=("stud", 4), color="white")

    tail_stud = tail.stud.near((-10, 0, 90))
    m.add(
        "6239",
        pose=move(
            tail_stud.at[0] - 10,
            tail_stud.at[1] - 8,
            tail_stud.at[2],
        ),
        color="black",
    )

    lm = m.attach(
        "2458",
        to=lw.stud.near((-130, 0, -50)),
        by=("hole", 0),
        yaw=90,
        color="dark grey",
    )
    rm = m.attach(
        "2458",
        to=rw.stud.near((130, 0, -50)),
        by=("hole", 0),
        yaw=90,
        color="dark grey",
    )
    m.attach("30332", to=lm.pin[0], by=("socket", 0), color="brown")
    m.attach("30332", to=rm.pin[0], by=("socket", 0), slide=12, color="brown")

    lr = m.attach(
        "3795",
        to=lw.stud.near((-110, 0, 10)),
        by=("hole", 0),
        color="red",
    )
    rr = m.attach(
        "3795",
        to=rw.stud.near((110, 0, 10)),
        by=("hole", 0),
        color="red",
    )
    cr = m.attach(
        "3795",
        to=base.stud.near((0, 0, -30)),
        by=("hole", 0),
        yaw=90,
        color="red",
    )
    m.attach(
        "2437",
        to=cr.stud.near((0, 0, -20)),
        by=("hole", 0),
        color="trans brown",
    )

    nl = m.attach(
        "3004",
        to=lr.stud.near((-130, -20, 10)),
        by=("hole", 0),
        color="red",
    )
    nr = m.attach(
        "3004",
        to=rr.stud.near((90, -20, 10)),
        by=("hole", 0),
        color="red",
    )
    nl2 = m.attach(
        "3004",
        to=nl.stud.near((-130, -44, 30)),
        by=("hole", 0),
        color="red",
    )
    nr2 = m.attach(
        "3004",
        to=nr.stud.near((90, -44, 30)),
        by=("hole", 0),
        color="red",
    )

    m.attach(
        "3004",
        to=cr.stud.near((-10, -12, -130)),
        by=("hole", 0),
        color="red",
    )
    m.attach(
        "3004",
        to=cr.stud.near((10, -12, -130)),
        by=("hole", 0),
        color="red",
    )

    m.attach(
        "2412b",
        to=nl2.stud.near(nl2.stud[0].at),
        by=("hole", 0),
        color="brown",
    )
    m.attach(
        "2412b",
        to=nr2.stud.near(nr2.stud[0].at),
        by=("hole", 0),
        color="brown",
    )
    return m


if __name__ == "__main__":
    model = build()
    print("parts", len(parts(model)))
    print("components", len(connections(model).components))
    print("clashes", clashes(model))
    check(model)
    view(model, "build.png")
