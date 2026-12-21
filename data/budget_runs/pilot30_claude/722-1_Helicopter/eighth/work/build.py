from brickagent import Assembly, ID, UP, at, move, spin, check, connections


def build():
    m = Assembly("helicopter")
    # base plate: x -80..80, z -60..60, top at y=0
    base = m.add("3036", color="red")

    # skids under the base
    for z in (-50, 50):
        m.attach("3008", to=base.hole.near((-10, 8, z)), by=("stud", 3), orient=ID, color="red")

    # windscreen: three 65 degree clear slopes facing the nose (-x)
    for z in (-40, 0, 40):
        m.add("3678a", pose=move(-50, -48, z) @ spin(UP, 270), color="trans clear")

    # lower body block
    body = m.attach("3001", to=base.stud.near((-30, 0, -10)), by=("hole", 0), orient=ID, color="red")
    # filler / cabin top in front of the boom
    m.attach("3003", to=body.stud.near((-30, -24, -10)), by=("hole", 0), orient=ID, color="red")
    # tail boom
    booms = []
    for z in (-10, 10):
        booms.append(m.attach("3008", to=body.stud.near((10, -24, z)), by=("hole", 0), orient=ID, color="red"))
    # hump bridging filler and boom
    hump = m.attach("3001", to=booms[0].stud.near((30, -48, -10)), by=("hole", 6), orient=ID, color="red")
    # main rotor
    prop = m.attach("3461", to=hump.stud.near((10, -72, 10)), by=("hole", 9), orient=spin(UP, 30), color="yellow")
    m.attach("3460", to=prop.stud[1], by=("hole", 7), orient=spin(UP, 30), color="red")
    m.attach("3460", to=prop.stud[6], by=("hole", 0), orient=spin(UP, 30), color="red")
    # tail fin with rotor holder
    m.attach("3481", to=booms[0].stud.near((150, -48, -10)), by=("hole", 2), orient=spin(UP, 270), color="red")
    return m


if __name__ == "__main__":
    model = build()
    check(model)
    print(len(connections(model).components))
