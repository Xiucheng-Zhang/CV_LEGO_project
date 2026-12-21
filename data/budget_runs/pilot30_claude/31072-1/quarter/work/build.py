"""Reduced-part version of the white/azure formula racer (28 pieces).

Car runs along Z (front at -Z). Native LDraw frame, -Y up.
"""
from brickagent import ID, Assembly, Pose, check, move

# rotations (row-major) reused from the original model
TURN_L = (0, 0, 1, 0, 1, 0, -1, 0, 0)    # quarter turn about Y
TURN_R = (0, 0, -1, 0, 1, 0, 1, 0, 0)
FLIP = (-1, 0, 0, 0, 1, 0, 0, 0, -1)     # half turn about Y
WHEEL_L = (0, 0, 1, 0, 1, 0, -1, 0, 0)
WHEEL_R = (0, 0, -1, 0, 1, 0, 1, 0, 0)
POD_R = Pose((0, -1, 0, -1, 0, 0, 0, 0, -1))   # curved slope on its side, facing +X
POD_L = Pose((0, 1, 0, 1, 0, 0, 0, 0, -1))     # facing -X


def place(model, part, rot, t, color):
    return model.add(part, pose=Pose(rot, t), color=color)


def build():
    m = Assembly("formula racer")

    # chassis: long base plate, axle holders, axles
    place(m, "4282", (0, 0, 1, 0, 1, 0, -1, 0, 0), (0, 0, 0), "light bluish grey")
    front_hub = place(m, "3700", TURN_R, (10, -24, -80), "dark bluish grey")
    rear_hub = place(m, "3701", TURN_L, (-10, -24, 140), "dark bluish grey")
    front_axle = place(m, "44294", (1, 0, 0, 0, 1, 0, 0, 0, 1), (0, -14, -80), "light bluish grey")
    rear_axle = place(m, "44294", (1, 0, 0, 0, 1, 0, 0, 0, 1), (0, -14, 160), "light bluish grey")

    # wheels
    for x, z in ((60, -80), (-60, -80), (-60, 160), (60, 160)):
        rot = WHEEL_R if x > 0 else WHEEL_L
        place(m, "55982", rot, (x, -14, z), "white")
        place(m, "89201", rot, (x, -14, z), "rubber black")

    # front wing and nose
    place(m, "3666", (1, 0, 0, 0, 1, 0, 0, 0, 1), (0, -8, -150), "bright light orange")
    place(m, "11215", FLIP, (0, -32, -50), "white")
    place(m, "93589", (1, 0, 0, 0, 1, 0, 0, 0, 1), (0, -40, -120), "white")
    place(m, "24299", TURN_R, (-40, -24, -140), "dark azure")
    place(m, "24307", TURN_L, (40, -24, -140), "dark azure")

    # rear body: stepped bracket over the rear axle holder
    place(m, "11215", (1, 0, 0, 0, 1, 0, 0, 0, 1), (0, -32, 90), "white")
    right = place(m, "44728", TURN_R, (10, -40, 100), "black")
    left = place(m, "44728", TURN_L, (-10, -40, 100), "black")

    # side pods: curved slopes on the brackets' side studs
    for k in (0, 2):
        m.attach("61678", to=right.open[k], by=("hole", 4), orient=POD_R, color="dark azure")
    for k in (1, 3):
        m.attach("61678", to=left.open[k], by=("hole", 4), orient=POD_L, color="dark azure")

    # engine
    m.attach("50943", to=right.stud[0], by=("hole", 1), orient=ID, color="pearl silver")

    # rear wing
    post = m.attach("3004", to=rear_hub.open.near((-10, -24, 170)), by=("hole", 0), orient=ID, color="white")
    m.attach("47759", to=post.stud[0], by=("hole", 3), orient=ID, color="white")
    return m


if __name__ == "__main__":
    model = build()
    check(model)
    model.write("model.mpd")
