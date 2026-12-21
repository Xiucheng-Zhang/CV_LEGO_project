from brickagent import Assembly, Pose, check

# Rotation matrices (LDraw row-major) used by the original model
I = (1, 0, 0, 0, 1, 0, 0, 0, 1)
R180 = (-1, 0, 0, 0, 1, 0, 0, 0, -1)
RZP = (0, 0, 1, 0, 1, 0, -1, 0, 0)   # quarter turn about the vertical
RZN = (0, 0, -1, 0, 1, 0, 1, 0, 0)   # opposite quarter turn


def P(x, y, z, rot=I):
    return Pose(rot=tuple(float(v) for v in rot), t=(float(x), float(y), float(z)))


def build():
    m = Assembly("island hopper")

    def put(part, color, x, y, z, rot=I):
        return m.add(part, pose=P(x, y, z, rot), color=color)

    # ---------------- hull -----------------
    put("2626", "white", 0, -24, -140, I)
    put("2626", "white", 0, -24, 140, R180)
    put("3008", "white", -50, -24, 0, RZP)
    put("3008", "white", 50, -24, 0, RZP)
    put("50303", "black", 0, -32, -130, I)
    put("50303", "black", 0, -32, 130, R180)

    # ---------------- nose -----------------
    put("6565", "red", 40, -56, -110, I)
    put("6565", "red", 20, -56, -170, I)
    put("6564", "red", -20, -56, -170, I)
    put("6564", "red", -40, -56, -110, I)
    put("2437", "trans brown", 0, -88, -90, I)

    # ---------------- cabin walls -----------------
    for s in (-1, 1):
        rot = RZP if s < 0 else RZN
        put("2377", "red", 50 * s, -80, -60, rot)
        put("2377", "red", 50 * s, -80, -20, rot)
        put("3010", "red", 50 * s, -56, 40, RZP)
        put("3004", "red", 50 * s, -80, 60, RZP)

    # ---------------- wing roots / wings / nacelles -----------------
    for s in (-1, 1):
        # wing root sits on the cabin walls
        put("3032", "light grey", 80 * s, -88, 0, RZP)
        # tan plate fills the one-stud gap between root and wing
        put("3022", "tan", 140 * s, -88, -40, I)
        # pin brick bridges root and tan plate and carries the propeller
        hub = put("2458", "dark grey", 120 * s, -112, -50, I)
        m.attach("30332", to=hub.pin[0], by=("socket", 0), yaw=60, color="brown")
        put("3795", "red", 140 * s, -120, 0, RZP)
        put("3795", "red", 100 * s, -120, 0, RZP)
        # float: strut bridges tan plate and wing from below
        put("4864ap01", "black", 160 * s, -80, -30, I)
        put("3795", "red", 160 * s, -32, 0, RZP)
        put("3003", "white", 160 * s, -24, -20, I)
    # cabin roof
    put("3031", "light grey", 0, -96, -60, I)
    put("30356", "light grey", 280, -88, 0, RZN)
    put("30355", "light grey", -280, -88, 0, RZP)

    # ---------------- rear fuselage / tail -----------------
    put("32083", "light grey", 0, -112, 80, RZP)
    put("4857", "light grey", 0, -112, 160, RZP)
    put("4856", "red", 0, -56, 210, I)
    put("3795", "red", -40, -88, 160, RZP)   # carries the 4x4 double slope
    put("4856", "red", 0, -80, 290, I)
    put("2413", "light grey", -90, -88, 320, RZP)
    put("2413", "light grey", 90, -88, 320, RZN)
    put("6239", "black", 0, -96, 310, I)

    return m


if __name__ == "__main__":
    from brickagent import connections, clashes, parts
    model = build()
    print("parts", len(parts(model)))
    comps = connections(model).components
    print("components", len(comps), [sorted(c) for c in comps] if len(comps) > 1 else "")
    print("clashes", clashes(model))
    check(model)
