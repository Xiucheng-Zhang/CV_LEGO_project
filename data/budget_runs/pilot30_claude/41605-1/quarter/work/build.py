"""Thanos BrickHeadz, rebuilt with 27 pieces.

Layout (LDraw frame, -Y up, front of the figure faces -Z):
  * black 6x6 base
  * two 1x2x1 2/3 bricks as legs, their side studs carrying the arms
    (gold gauntlet on the right, lavender fist on the left)
  * dark blue body: printed belt brick over a plain 1x4 brick in front,
    another plain 1x4 behind the belt brick
  * head: six 1x2x1 2/3 side-stud bricks as the core, covered with
    lavender plates and tiles (studded top and back, smooth sides),
    face = forehead tile, eye plate with two printed eyes, chin tile
"""
from brickagent import Assembly, UP, move, spin, check

LAV = "medium lavender"
GREY = "light bluish grey"
NAVY = "dark blue"
GOLD = "pearl gold"

X, Z = (1, 0, 0), (0, 0, 1)

# spin about UP that makes the side studs of a 22885 face a direction
FACE = {"-z": 0, "+x": 90, "+z": 180, "-x": 270}

# stand a plate/tile up with its top surface facing outward
OUT_FRONT = spin(X, 90)                  # top faces -z, long axis along x
OUT_LEFT = spin(Z, -90)                  # top faces -x, long axis vertical
OUT_RIGHT = spin(Z, 90)                  # top faces +x, long axis vertical
OUT_BACK = spin(X, -90) @ spin(UP, 90)   # top faces +z, long axis vertical


def side_brick(x, y, z, face):
    return move(x, y, z) @ spin(UP, FACE[face])


def build():
    m = Assembly("thanos")
    m.add("3958", color="black")  # 6x6 base, top surface at y=0

    # legs (y -40..0), side studs facing outward for the arms
    m.add("22885", pose=side_brick(-30, -40, 0, "-x"), color=GREY)
    m.add("22885", pose=side_brick(30, -40, 0, "+x"), color=GREY)

    # arms hung on the upper stud row of each leg
    m.add("3068b", pose=move(-48, -40, 0) @ OUT_LEFT, color=LAV)    # fist
    m.add("3022", pose=move(48, -40, 0) @ OUT_RIGHT, color=GOLD)    # gauntlet

    # body: belt brick under the chin, a second brick hanging below it in
    # front of the legs, and a brick behind the belt resting on the legs
    m.add("3010py0", pose=move(0, -64, -30), color=NAVY)
    m.add("3010", pose=move(0, -40, -30), color=NAVY)
    m.add("3010", pose=move(0, -64, -10), color=NAVY)

    # head core: lower layer (y -104..-64) sits on the body,
    # upper layer (y -144..-104) carries the top plates
    m.add("22885", pose=side_brick(0, -104, -30, "-z"), color=GREY)
    m.add("22885", pose=side_brick(-30, -104, 0, "-x"), color=GREY)
    m.add("22885", pose=side_brick(0, -144, -30, "-z"), color=GREY)
    m.add("22885", pose=side_brick(-30, -144, 0, "-x"), color=GREY)
    m.add("22885", pose=side_brick(30, -144, 0, "+x"), color=GREY)
    m.add("22885", pose=side_brick(0, -144, 30, "+z"), color=GREY)

    # top of the head
    for x in (-20, 20):
        m.add("3020", pose=move(x, -152, 0) @ spin(UP, 90), color=LAV)

    # face: forehead tile, eye plate with eyes, chin tile with beard lines
    m.add("87079", pose=move(0, -124, -48) @ OUT_FRONT, color=LAV)
    m.add("92593", pose=move(0, -94, -48) @ OUT_FRONT, color=LAV)
    m.add("2431pzi", pose=move(0, -74, -48) @ OUT_FRONT, color=LAV)
    for x in (-30, 30):
        m.add("98138pz0", pose=move(x, -94, -56) @ OUT_FRONT, color="black")

    # smooth sides of the head
    for z in (-20, 20):
        m.add("87079", pose=move(-48, -104, z) @ OUT_LEFT, color=LAV)
        m.add("87079", pose=move(48, -104, z) @ OUT_RIGHT, color=LAV)

    # back of the head
    for x in (-20, 20):
        m.add("3020", pose=move(x, -104, 48) @ OUT_BACK, color=LAV)

    return m


if __name__ == "__main__":
    from brickagent import connections
    model = build()
    check(model)
    print("components:", len(connections(model).components))
