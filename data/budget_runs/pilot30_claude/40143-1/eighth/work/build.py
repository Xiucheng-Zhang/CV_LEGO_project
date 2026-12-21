from brickagent import Assembly, UP, check, move, spin

TURN = spin(UP, 90)


def build():
    m = Assembly("bakery")

    def put(part, x, y, z, color, turn=False):
        pose = move(x, y, z) @ TURN if turn else move(x, y, z)
        return m.add(part, pose=pose, color=color)

    # ground level: black base under the building, white plates under the yard
    put("3035", 20, 0, 50, "black")
    put("3034", 20, 0, -50, "white")
    put("3034", 20, 0, -10, "white")
    # yard: grey path into the shop (ties the base plates together), green hedge row
    put("3666", 10, -8, 10, "light bluish grey", turn=True)
    put("3460", 20, -8, -60, "green")

    # ground floor: sand green back wall; the shop front stays open
    for x in (-40, 20, 80):
        put("98283", x, -24, 80, "sand green")

    # white band above the shop
    for x in (-20, 60):
        for z in (20, 80):
            put("3710", x, -32, z, "white")

    def floor(y):
        for x in (-40, 80):
            for z in (20, 80):
                put("4216", x, y, z, "sand blue")
        put("4216", 20, y, 80, "sand blue")

    floor(-56)
    # white band between upper floors
    put("4510", 20, -64, 20, "white")
    put("3666", 0, -64, 80, "white")
    put("3023b", 80, -64, 80, "white")
    floor(-88)

    # dark roof
    put("3035", 20, -96, 50, "black")
    return m


if __name__ == "__main__":
    from brickagent import connections
    model = build()
    print(len(connections(model).components))
    check(model)
