from brickagent import Assembly, move, spin, UP, check, connections

R = spin(UP, 90)


def build():
    m = Assembly("town_house")
    P = lambda part, x, y, z, color, rot=False: m.add(
        part, pose=(move(x, y, z) @ R) if rot else move(x, y, z), color=color)
    P("3857", -3, 24, -2, "green")
    # ground floor front windows
    P("4347c01", 17, -96, 8, "yellow")
    P("4347c01", -63, -96, 8, "yellow")
    # ground floor side walls (along z)
    layers = [("3009", "black", "3009", "blue", 58), ("3008", "blue", "3008", "blue", 78),
              ("3009", "blue", "3009", "blue", 58), ("3008", "blue", "3008", "blue", 78),
              ("3009", "blue", "3009", "blue", 58), ("3009", "blue", "3009", "blue", 78)]
    for i, (pl, cl, pr, cr, z) in enumerate(layers):
        y = -24 * i
        P(pl, -113, y, z, cl, True)
        P(pr, 67, y, z, cr, True)
    # floor plate
    P("3028", -23, -128, 98, "blue")
    # roof rows: (y, z)
    for y, z in ((-120, 8), (-200, 68), (-224, 108), (-248, 148)):
        P("3298", -103, y, z, "red")
        P("3297", -43, y, z, "red")
        P("3297", 37, y, z, "red")
    # upper windows
    for x in (-63, -23, 17):
        P("3081bc01", x, -176, 68, "yellow")
    # upper walls
    for x in (-93, 47):
        P("3010", x, -152, 98, "blue", True)
        P("3010", x, -176, 98, "blue", True)
        P("3010", x, -200, 118, "blue", True)
        P("3004", x, -224, 138, "blue", True)
    # chimney
    P("3003", 57, -272, 158, "red")
    for dx in (-10, 10):
        for dz in (-10, 10):
            P("3062b", 57 + dx, -296, 158 + dz, "black")
    # annex
    m.add("3861c", pose=move(-193, -96, 68) @ spin(UP, -90), color="yellow")
    P("3622", -213, -120, 68, "blue")
    P("3033", -243, -128, 98, "red")
    # garden umbrella and mailbox
    P("3957a", 287, 16, 128, "light grey")
    P("3960p04", 287, -77, 128, "white")
    P("3022", -263, 16, -122, "black")
    P("4345ap03", -263, -32, -122, "yellow", True)
    P("4346p03", -263, -32, -122, "yellow", True)
    return m


if __name__ == "__main__":
    m = build()
    check(m)
    print(len(connections(m).components))
