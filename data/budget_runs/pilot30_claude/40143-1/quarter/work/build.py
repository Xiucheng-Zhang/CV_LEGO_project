from brickagent import Assembly, Pose, check

# LDraw rotation matrices (row-major) used by the original model
I = (1, 0, 0, 0, 1, 0, 0, 0, 1)
R180 = (-1, 0, 0, 0, 1, 0, 0, 0, -1)
RZ = (0, 0, 1, 0, 1, 0, -1, 0, 0)    # long axis along Z
RZb = (0, 0, -1, 0, 1, 0, 1, 0, 0)   # long axis along Z, turned the other way


def build():
    m = Assembly("bricktober bakery")

    def put(part, color, x, y, z, rot=I):
        return m.add(part, pose=Pose(rot=tuple(float(v) for v in rot), t=(x, y, z)), color=color)

    # --- base: two 4x8 plates side by side -> 8x8 ---------------------------
    put("3035", "black", 60, 8, 10, RZ)
    put("3035", "black", -20, 8, 10, RZb)

    # --- garden (front rows) -------------------------------------------------
    put("3460", "green", 20, 0, -60)                    # green strip, bridges the base halves
    put("3666", "light bluish grey", 0, 0, -40)       # pavement
    put("64644", "tan", -30, -40, -60, R180)            # parasol pole
    put("4740", "dark tan", -30, -48, -60, R180)        # parasol
    put("64644", "black", 90, -40, -60, R180)           # lamp post
    put("59900", "green", 50, -24, -60, RZ)             # little tree

    # --- ground floor (sits straight on the base) ----------------------------
    gy = -16
    put("98283", "sand green", -40, gy, 80, R180)
    put("98283", "sand green", 20, gy, 80, R180)
    put("98283", "sand green", 80, gy, 80, R180)
    put("3005", "trans clear", -10, gy, 80)
    put("3005", "sand green", 50, gy, 80)
    put("32000", "tan", -50, gy, 50, RZ)
    put("32000", "tan", 90, gy, 50, RZb)
    put("4865b", "trans clear", -40, gy, 20)            # shop window

    # --- band 1: full white floor -------------------------------------------
    b1 = gy - 8
    put("3034", "white", 20, b1, 30)
    put("3034", "white", 20, b1, 70)

    # --- floor 1 ------------------------------------------------------------
    def floor(y):
        put("4216", "sand blue", -40, y, 80, R180)
        put("4216", "sand blue", 20, y, 80, R180)
        put("4216", "sand blue", 80, y, 80, R180)
        put("4216", "sand blue", -50, y, 30, RZ)
        put("4216", "sand blue", 60, y, 20)
        put("4216", "sand blue", 90, y, 30, RZb)

    f1 = b1 - 24
    floor(f1)
    # bakery sign: croissant on a jumper on a side-stud brick
    sign = put("11211", "tan", 0, f1, 20)
    jumper = m.attach("15573", to=sign.open[0], by=("hole", 0), color="dark bluish grey",
                      orient=Pose(rot=(1.0, 0, 0, 0, 0, -1.0, 0, 1.0, 0), t=(0, 0, 0)))
    m.attach("33125", to=jumper.open[0], by=("hole", 0), color="dark orange",
             orient=Pose(rot=(0, 0, -1.0, -1.0, 0, 0, 0, 1.0, 0), t=(0, 0, 0)))

    # --- band 2 -------------------------------------------------------------
    b2 = f1 - 8
    put("4510", "white", 20, b2, 20)
    put("3666", "white", 20, b2, 80)
    put("3623", "white", -50, b2, 60, RZ)
    put("3623", "white", 90, b2, 60, RZ)

    # --- floor 2 ------------------------------------------------------------
    f2 = b2 - 24
    floor(f2)
    put("3065", "trans clear", 0, f2, 20)

    # --- band 3: ring of 1x4 plates ------------------------------------------
    b3 = f2 - 8
    for x in (-20, 60):
        put("3710", "white", x, b3, 20)
        put("3710", "white", x, b3, 80)

    # --- roof: two dark tan ridges with slopes -------------------------------
    r = b3 - 8
    for x in (-20, 60):
        put("3020", "dark tan", x, r, 50, RZ)
        for z in (30, 70):
            put("85984", "black", x - 10, r, z, RZ)
            put("85984", "black", x + 10, r, z, RZb)
    return m


if __name__ == "__main__":
    model = build()
    check(model)
