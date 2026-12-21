"""Bricktober Town Hall, reduced to at most 75 pieces.

Coordinates follow the original model's frame (LDU, -Y up). The street, ground floor,
porch, two tan storeys separated by white bands, sand green roof and clock tower are kept;
stacked plates were merged into bricks, window stacks became open window bays and the
tan floor plates were dropped (each storey sits directly on the one below).
"""
from brickagent import Assembly, Pose, check

I = (1, 0, 0, 0, 1, 0, 0, 0, 1)
R = (0, 0, 1, 0, 1, 0, -1, 0, 0)       # 90 deg about Y (long axis along Z)
L = (0, 0, -1, 0, 1, 0, 1, 0, 0)       # -90 deg about Y
H = (-1, 0, 0, 0, 1, 0, 0, 0, -1)      # 180 deg about Y
F1 = (0.707106781186547, 0, 0.707106781186548, 0, 1, 0,
      -0.707106781186548, 0, 0.707106781186547)
F2 = (-0.707106781186547, 0, 0.707106781186548, 0, 1, 0,
      -0.707106781186548, 0, -0.707106781186547)
CLOCK = (0, 0, 1, 1, 0, 0, 0, 1, 0)

LBG = "light bluish grey"
DBG = "dark bluish grey"


def build():
    m = Assembly("town hall")

    def put(stem, color, x, y, z, rot=I):
        return m.add(stem, pose=Pose(rot, (x, y, z)), color=color)

    # --- base and street -------------------------------------------------
    put("3036", "black", -10, 0, -20, R)
    put("3023b", "green", -50, -8, -90)
    put("3023b", "green", 30, -8, -90)
    put("2412b", "white", -10, -8, -90)
    put("64644", "black", -60, -48, -90)
    put("3666", LBG, -10, -8, -70)                       # sidewalk
    for x in (-60, 40):                                  # flower beds
        put("3794b", LBG, x, -8, -40, R)
        put("6141", "red", x, -16, -40)

    # --- ground floor ----------------------------------------------------
    put("3710", LBG, -60, -8, 20, R)
    put("3710", LBG, 40, -8, 20, R)
    put("3710", LBG, -10, -8, 50)
    put("3710", DBG, -10, -8, 10)
    put("3622", LBG, -40, -32, 50, H)
    put("3622", LBG, 20, -32, 50, H)
    put("32000", LBG, -60, -32, 20, L)
    put("32000", LBG, 40, -32, 20, L)
    put("2780", "black", 50, -22, 10)
    put("2780", "black", 50, -22, 30)
    put("3065", "trans clear", -30, -32, 10)
    put("3065", "trans clear", 10, -32, 10)

    # --- porch -----------------------------------------------------------
    put("3021", "tan", -30, -8, -30, R)
    put("3021", "tan", 10, -8, -30, R)
    put("33320", DBG, -40, -8, -50)
    put("33320", DBG, 20, -8, -50)
    put("15332", "white", -10, -56, -30)                 # colonnade
    put("32028", "white", -30, -64, -30)
    put("32028", "white", 10, -64, -30)
    put("54200", "sand green", -40, -64, -30, R)
    put("54200", "sand green", 20, -64, -30, L)
    put("6141", LBG, -20, -72, -30)
    put("6141", LBG, 0, -72, -30)
    put("54200", "sand green", -20, -72, -30, R)
    put("54200", "sand green", 0, -72, -30, L)

    # --- two tan storeys -------------------------------------------------
    for y, front in ((-56, ("3065", "trans clear")), (-88, ("3004", "tan"))):
        put("3005", "tan", -60, y, 50)
        put("3005", "tan", 40, y, 50)
        put("3003", "tan", -10, y, 40)
        put("2921", "tan", -60, y, 10)
        put("2921", "tan", 40, y, 10)
        put(front[0], front[1], -30, y, 10)
        put(front[0], front[1], 10, y, 10)
        band = y - 8
        for x in (-50, -10, 30):
            put("32028", "white", x, band, 10)
        put("3021", "white", -40, band, 40)
        put("3021", "white", 20, band, 40)

    # --- roof ------------------------------------------------------------
    for x in (-60, -40, -20, 0, 20, 40):
        put("54200", "sand green", x, -96, 50, H)
    put("54200", "sand green", -60, -96, 10)
    put("54200", "sand green", 40, -96, 10)

    # --- clock tower -----------------------------------------------------
    put("3004", "tan", -10, -120, 30)
    put("3022", "tan", -10, -128, 20)
    put("3004", "tan", -10, -152, 30)
    put("11211", "tan", -10, -152, 10)
    put("4150p03", "white", -10, -132, -8, CLOCK)
    put("3022", "tan", -10, -160, 20)
    put("30367b", LBG, -10, -184, 20)
    return m


if __name__ == "__main__":
    model = build()
    check(model)
