from brickagent import Assembly, UP, ID, at, spin, check, connections, view
from brickagent import connectors


def loc(stem, typ, pt):
    cs = connectors(stem, typ)
    best = None
    bd = 1e9
    for i, c in enumerate(cs):
        d = sum((a - b) ** 2 for a, b in zip(c.at, pt))
        if d < bd:
            bd = d
            best = i
    return best


def build():
    m = Assembly("model")

    axles = []
    for x in (0, 220, 280):
        p = m.add(
            "6157",
            pose=at(x=x / 20, y=0, z=0) @ spin(UP, 90),
            color="black",
        )
        axles.append(p)
        for i in range(2):
            w = m.attach("6014a", to=p.hinge[i], by=("hinge", 0), color="white")
            m.attach("6015", to=w.fixed[0], by=("fixed", 0), color="black")

    rails = []
    for zsign in (1, -1):
        stud = axles[0].stud.near((-10, 8, 10 * zsign))
        rails.append(
            m.attach(
                "2465",
                to=stud,
                by=("hole", 1),
                orient=ID,
                color="light grey",
            )
        )

    deck = m.attach(
        "3032",
        to=rails[0].stud.near((70, -16, 10)),
        by=("hole", loc("3032", "hole", (-30, 8, 10))),
        color="black",
    )
    ys = -24
    left = m.attach(
        "3010",
        to=deck.stud.near((130, ys, 30)),
        by=("hole", loc("3010", "hole", (10, 24, 0))),
        color="red",
    )
    right = m.attach(
        "3010",
        to=deck.stud.near((130, ys, -30)),
        by=("hole", loc("3010", "hole", (10, 24, 0))),
        color="red",
    )
    front = m.attach(
        "3010",
        to=deck.stud.near((70, ys, 10)),
        by=("hole", loc("3010", "hole", (10, 24, 0))),
        orient=spin(UP, 90),
        color="red",
    )
    box = m.attach(
        "2456",
        to=deck.stud.near((110, ys, 10)),
        by=("hole", loc("2456", "hole", (-40, 24, 10))),
        color="black",
    )
    m.attach(
        "2437",
        to=front.stud.near((70, -48, 10)),
        by=("hole", loc("2437", "hole", (10, 32, -20))),
        orient=spin(UP, 270),
        color="trans light blue",
    )
    m.attach(
        "3001",
        to=box.stud.near((190, -48, 10)),
        by=("hole", loc("3001", "hole", (30, 24, 10))),
        orient=ID,
        color="black",
    )
    m.attach(
        "71075a",
        to=box.stud.near((110, -52, 10)),
        by=("hole", 0),
        color="chrome silver",
    )

    return m


if __name__ == "__main__":
    m = build()
    check(m)
    print(len(connections(m).components))
    view(m, "preview.png", az=30, el=25)
