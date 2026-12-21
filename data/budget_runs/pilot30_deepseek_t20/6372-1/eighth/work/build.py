from brickagent import Assembly, UP, at, spin


def build():
    m = Assembly("townhouse")
    bp = m.add("3857", color="green")

    def bpstud(x, z):
        return bp.stud.near((x, 0.0, z))

    # footprint studs: x L..L+140 (8 wide), z Z..Z+100 (6 deep)
    L, Z = -290.0, -130.0

    # ---- walls ----
    # front / back: 1x8 for the lower two layers
    f1 = m.attach("3008", to=bpstud(L, Z), by=("hole", 0), color="blue")
    b1 = m.attach("3008", to=bpstud(L, Z + 100), by=("hole", 0), color="blue")
    f2 = m.attach("3008", to=f1.stud[0], by=("hole", 0), color="blue")
    b2 = m.attach("3008", to=b1.stud[0], by=("hole", 0), color="blue")
    # third front / back layer: 1x6 + 1x2
    m.attach("3009", to=f2.stud[0], by=("hole", 0), color="blue")
    m.attach("3004", to=f2.stud[6], by=("hole", 0), color="blue")
    m.attach("3009", to=b2.stud[0], by=("hole", 0), color="blue")
    m.attach("3004", to=b2.stud[6], by=("hole", 0), color="blue")
    # sides: 1x4 x3 layers
    l1 = m.attach("3010", to=bpstud(L, Z + 20), by=("hole", 0), yaw=-90, color="blue")
    r1 = m.attach("3010", to=bpstud(L + 140, Z + 20), by=("hole", 0), yaw=-90, color="blue")
    l2 = m.attach("3010", to=l1.stud[0], by=("hole", 0), color="blue")
    r2 = m.attach("3010", to=r1.stud[0], by=("hole", 0), color="blue")
    m.attach("3010", to=l2.stud[0], by=("hole", 0), color="blue")
    m.attach("3010", to=r2.stud[0], by=("hole", 0), color="blue")

    # ---- roof: 4 x 33-degree 3x4 slopes, ridge along x at z = Z+50 ----
    ry = -12  # top of 3 layers (-96 LDU)
    rf = m.add("3297", pose=at(x=(L + 30) / 20, y=ry, z=(Z + 40) / 20), color="red")
    m.add("3297", pose=at(x=(L + 110) / 20, y=ry, z=(Z + 40) / 20), color="red")
    m.add("3297", pose=at(x=(L + 30) / 20, y=ry, z=(Z + 60) / 20) @ spin(UP, 180), color="red")
    m.add("3297", pose=at(x=(L + 110) / 20, y=ry, z=(Z + 60) / 20) @ spin(UP, 180), color="red")

    # ---- chimney on the roof ----
    ch = m.attach("3062b", to=rf.stud.near((L + 20, -96.0, Z + 40)), by=("tube", 0), color="black")
    m.attach("3062b", to=ch.open[0], by=("tube", 0), color="black")

    # ---- umbrella ----
    pole = m.attach("3957a", to=bpstud(L + 250, Z + 60), by=("tube", 0), color="light grey")
    m.attach("3960p04", to=pole.bar[0], by=("cross", 0), slide=40, color="white")

    # ---- patio: white table + chair ----
    m.attach("3020", to=bpstud(L + 200, Z + 20), by=("hole", 0), color="white")
    m.attach("4079", to=bpstud(L + 290, Z + 20), by=("hole", 0), color="white")

    # ---- door step ----
    m.attach("3069b", to=bpstud(L + 70, Z - 20), by=("hole", 0), color="yellow")

    # ---- plants ----
    for x, z in ((L + 190, Z + 100), (L + 250, Z + 100)):
        m.attach("3741a", to=bpstud(x, z), by=("tube", 0), color="green")

    return m


if __name__ == "__main__":
    from brickagent import check, view, connections, parts
    model = build()
    print("components", len(connections(model).components), "parts", len(parts(model)))
    check(model)
    view(model, "preview.png")
