from brickagent import Assembly, UP, check, move, spin


def build():
    m = Assembly("town_house")
    P = lambda x, y, z: move(x, y, z)

    # ground
    m.add("3857", pose=P(-3, 24, -2), color="green")

    # house ground floor: two tall windows
    for x in (-63, 17):
        m.add("4347c01", pose=P(x, -96, 8), color="yellow")

    # lower roof row
    for x in (-103, -23, 57):
        m.add("3297", pose=P(x, -120, 8), color="red")

    # upper floor windows
    for x in (-63, -23, 17):
        m.add("3081bc01", pose=P(x, -168, 8), color="yellow")

    # upper roof: three rows stepping back
    for x in (-103, -23, 57):
        m.add("3297", pose=P(x, -192, 48), color="red")
    for x in (-103, -23, 57):
        m.add("3297", pose=P(x, -216, 88), color="red")
    for stem, x in (("3298", -123), ("3297", -63), ("3297", 17), ("3298", 77)):
        m.add(stem, pose=P(x, -240, 128), color="red")

    # chimney on the roof top
    m.add("3003", pose=P(57, -264, 138), color="red")
    m.add("3062b", pose=P(47, -288, 128), color="black")

    # side wing: door carrying the flat roof
    m.add("3861c", pose=P(-193, -96, 68) @ spin(UP, 90), color="yellow")
    m.add("3008", pose=P(-203, -120, 68), color="blue")
    m.add("3033", pose=P(-243, -128, 98), color="red")

    # garden wall with parasol
    m.add("3009", pose=P(137, 0, 148), color="blue")
    m.add("3009", pose=P(257, 0, 148), color="blue")
    ant = m.add("3957a", pose=P(307, -8, 148), color="light grey")
    m.attach("3960p04", to=ant.bar[0], by=("cross", 0), slide=40, color="white")
    return m


if __name__ == "__main__":
    model = build()
    check(model)
