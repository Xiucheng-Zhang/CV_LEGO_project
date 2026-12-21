import math

from brickagent import Assembly, Pose, spin, UP, check

# Rotations about the vertical axis (LDraw row-major matrices)
I = (1, 0, 0, 0, 1, 0, 0, 0, 1)
A = (0, 0, 1, 0, 1, 0, -1, 0, 0)   # local +z -> world +x
B = (0, 0, -1, 0, 1, 0, 1, 0, 0)   # local +z -> world -x
R = (-1, 0, 0, 0, 1, 0, 0, 0, -1)  # half turn
C, S = math.cos(math.radians(30)), math.sin(math.radians(30))


def P(x, y, z, rot=I):
    return Pose(rot=tuple(float(v) for v in rot), t=(float(x), float(y), float(z)))


def build():
    m = Assembly("helicopter")
    add = m.add

    # --- base and landing skids -------------------------------------------
    base = add("3036", pose=P(0, 0, 0), color="red")
    for z in (-50, 50):
        add("3005", pose=P(10, 8, z), color="red")          # leg
        add("3008", pose=P(0, 32, z), color="red")          # skid

    # --- cockpit -------------------------------------------------------------
    add("3010", pose=P(-70, -24, 0, A), color="trans clear")
    for z in (-40, 0, 40):
        add("3678a", pose=P(-70, -72, z, A), color="trans clear")
    add("3939", pose=P(-30, -96, 0, A), color="trans clear")   # front canopy
    add("3939", pose=P(-10, -96, 0, B), color="trans clear")   # rear canopy

    # --- body side walls --------------------------------------------------------
    for z in (-50, 50):
        add("3010", pose=P(20, -24, z), color="red")
    add("3010p04", pose=P(20, -48, -50), color="light grey")
    add("3010p04", pose=P(20, -48, 50, R), color="light grey")
    for z in (-40, 40):
        add("3001", pose=P(60, -72, z), color="red")

    # --- tail boom, hung from the rear roof plate -------------------------------
    add("3020", pose=P(80, -80, 0, A), color="red")
    for z in (-10, 10):
        add("3008", pose=P(160, -72, z), color="red")
    add("3298", pose=P(270, -96, 0, A), color="red")         # tail fin

    # --- mast and main rotor ---------------------------------------------------
    mast = add("3003", pose=P(80, -104, 0), color="red")
    top = add("3622", pose=P(50, -128, -10), color="red")
    rot = Pose(rot=(C, 0, -S, 0, 1, 0, S, 0, C))
    hub = m.attach("3461", to=top.stud[1], by=("hole", 9), orient=rot, color="yellow")
    u1 = m.attach("3460", to=hub.stud[0], by=("hole", 1), orient=rot, color="red")
    lo_l = m.attach("3795", to=u1.hole[0], by=("stud", 11), orient=rot, color="red")
    lo_r = m.attach("3795", to=u1.hole[6], by=("stud", 1), orient=rot, color="red")
    m.attach("3666", to=lo_l.stud[3], by=("hole", 5), orient=rot, color="red")
    m.attach("3460", to=lo_r.stud[9], by=("hole", 0), orient=rot, color="red")

    return m


if __name__ == "__main__":
    model = build()
    check(model)
