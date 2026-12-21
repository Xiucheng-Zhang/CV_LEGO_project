from brickagent import Assembly, at, ID, spin, UP, check, parts

R, G, Y, TC = "red", "light grey", "yellow", "trans clear"


def build():
    m = Assembly("Helicopter")

    floor = m.add("3036", color=R)                        # 6x8 chassis / hull floor

    m.add("3008", color=R, pose=at(x=0, y=-3, z=0.5))     # lower hull (2 wide, 8 long)
    m.add("3008", color=R, pose=at(x=0, y=-3, z=-0.5))

    roof = m.add("3010", color=R, pose=at(x=-2, y=-6, z=0.5))   # cabin roof, one brick up
    m.add("3010", color=R, pose=at(x=-2, y=-6, z=-0.5))

    m.add("3008", color=R, pose=at(x=6, y=-6, z=0.5))     # tail boom, one brick up
    m.add("3008", color=R, pose=at(x=6, y=-6, z=-0.5))

    mast = m.add("3005", color=R, pose=at(x=0.5, y=-6, z=0.5))  # rotor mast
    mast2 = m.attach("3005", color=R, to=mast.stud[0], by=("hole", 0))
    m.attach("3461", color=Y, to=mast2.stud[0], by=("hole", 9))  # main rotor (4 blades)

    m.attach("3678a", color=TC, to=roof.stud.near((-70, -48, 10)),   # windscreen
             by=("hole", 0), orient=spin(UP, 90))

    tm = m.add("3005", color=R, pose=at(x=9.5, y=-9, z=0.5))     # tail rotor mast
    m.attach("3461", color=Y, to=tm.stud[0], by=("hole", 0))     # tail rotor (4 blades)

    for z in (0.5, -0.5):                                  # skid rails under the hull
        m.attach("3666", color=G, to=floor.hole.near((-10, 8, z * 20)),
                 by=("stud", 2))

    return m


if __name__ == "__main__":
    m = build()
    print("pieces:", len(parts(m)))
    check(m)
