"""Reduced Aerial Intruder: central hull, tilted canopy with radar, rear wing,
two side pods with green canopy balls, outrigger engines."""
from brickagent import Assembly, Pose, check

# Common rotations (LDraw row-major 3x3).
I = (1, 0, 0, 0, 1, 0, 0, 0, 1)
R180 = (-1, 0, 0, 0, 1, 0, 0, 0, -1)
RZP = (0, 0, 1, 0, 1, 0, -1, 0, 0)   # +90 about Y
RZN = (0, 0, -1, 0, 1, 0, 1, 0, 0)   # -90 about Y

# Canopy / hinge tilt (from the original).
C, S = 0.7046324585374, 0.709572475773644


def P(x, y, z, m=I):
    return Pose(rot=tuple(float(v) for v in m), t=(float(x), float(y), float(z)))


def build():
    m = Assembly("aerial_intruder")
    add = lambda stem, color, *a: m.add(stem, pose=P(*a), color=color)

    # ---- hull ---------------------------------------------------------
    base = add("3036", "black", 0, 0, 0)
    add("3934", "black", 140, -8, -40, RZN)          # lower wings
    add("3933", "black", -140, -8, -40, RZP)
    add("2465", "black", 70, -32, -100, RZN)         # fuselage walls
    add("2465", "black", -70, -32, -100, RZN)
    add("3666", "black", 70, -8, -280, RZN)
    add("3666", "black", -70, -8, -280, RZN)
    add("3936", "black", 100, 0, -260)               # front wings
    add("3935", "black", -100, 0, -260)
    add("3039", "black", 90, -32, -240, RZN)         # nose slopes
    add("3039", "black", -90, -32, -240, RZP)
    add("6019", "black", 110, -8, -230, RZN)         # antenna clips
    add("6019", "black", -110, -8, -230, RZP)
    add("2569", "trans neon green", 130, -6, -224, (0, 0, 1, 1, 0, 0, 0, 1, 0))
    add("2569", "trans neon green", -130, -6, -224, (0, 0, 1, 1, 0, 0, 0, 1, 0))
    add("4229", "white", 80, 8, -260, R180)          # under-hull engines
    add("4229", "white", -80, 8, -260, R180)
    add("3029", "black", 0, -8, -100, RZN)           # cockpit deck

    # ---- cockpit canopy on hinges ------------------------------------
    add("3001", "black", 60, -56, 20, RZP)
    add("3001", "black", -60, -56, 20, RZP)
    add("4531", "white", 50, -72, 40, RZP)
    hz = (0, 0, -1, S, C, 0, C, -S, 0)
    add("4275b", "black", 50, -92.10535, -8.30132, hz)
    add("2408p01", "trans neon green", 0, -93.56398, -21.02422, (1, 0, 0, 0, C, S, 0, -S, C))

    # ---- radar dish on a hinge atop the canopy -----------------------
    rb = add("4276b", "white", -10, -106.29677, -22.394, (0, 0, 1, -S, C, 0, -C, -S, 0))
    rh = m.attach("4275b", to=rb.hinge[0], by=("hinge", 0), yaw=148, flip=True, color="black")
    dish = m.attach("4285a", to=rh.open[0], by=("hole", 1), yaw=0, color="black")
    m.attach("4596", to=dish.stud[0], by=("hole", 0), yaw=0, color="white")
    m.attach("4596", to=dish.stud[1], by=("hole", 1), yaw=180, color="white")

    # ---- rear ---------------------------------------------------------
    add("2443", "black", 0, -72, 50, R180)
    add("2418a", "trans neon green", 0, -36, 112, (-1, 0, 0, 0, 0, -1, 0, -1, 0))

    # ---- pods ---------------------------------------------------------
    for sx in (1, -1):
        X = 200 * sx
        add("3020", "black", X, 0, 20, RZP)
        add("4229", "white", X, 8, 20, R180)
        add("2434", "black", X, -56, 20, RZP)                    # rear block
        add("3004", "black", X + 10 * sx, -80, 0, RZP)           # spacer
        add("3020", "black", X, -88, -40, RZP)                   # bridge
        add("2434", "black", X, -80, -80, RZP)                   # front block
        add("3937", "black", 156 * sx, -60, -110, (0, 1, 0, 1, 0, 0, 0, 0, -1) if sx > 0 else (0, -1, 0, -1, 0, 0, 0, 0, -1))
        add("3937", "black", 244 * sx, -60, -110, (0, -1, 0, -1, 0, 0, 0, 0, -1) if sx > 0 else (0, 1, 0, 1, 0, 0, 0, 0, -1))
        add("2418a", "trans neon green", 132 * sx, -60, -160, (0, 1, 0, -1, 0, 0, 0, 0, 1) if sx > 0 else (0, -1, 0, 1, 0, 0, 0, 0, 1))
        add("2418a", "trans neon green", 268 * sx, -60, -160, (0, -1, 0, 1, 0, 0, 0, 0, 1) if sx > 0 else (0, 1, 0, -1, 0, 0, 0, 0, 1))
        # upper rear wing resting on the pod
        add("3933" if sx > 0 else "3934", "black", 140 * sx, -88, 40, RZN if sx > 0 else RZP)
        # outrigger engine
        add("4476", "black", 340 * sx, -36, 60, (0, -sx, 0, sx, 0, 0, 0, 0, 1))
        add("3956", "black", 320 * sx, -36, 80, (0, 0, -sx, -sx, 0, 0, 0, 1, 0))
        add("4591", "white", 320 * sx, -36, 88, (0, 0, -sx, -sx, 0, 0, 0, 1, 0))
    return m


if __name__ == "__main__":
    from brickagent import parts, connections
    model = build()
    print(len(parts(model)), "parts;", len(connections(model).components), "components")
    check(model)
