from brickagent import Assembly, Pose

I = (1, 0, 0, 0, 1, 0, 0, 0, 1)
ROT_Y90 = (0, 0, 1, 0, 1, 0, -1, 0, 0)      # brick turned to run along Z
ROT_Y270 = (0, 0, -1, 0, 1, 0, 1, 0, 0)
ROT_Y180 = (-1, 0, 0, 0, 1, 0, 0, 0, -1)

C30 = 0.866026552831468
S30 = 0.499998009786883

DROP = 8  # everything above the base sits one plate lower (no riser)

# (part, color, (x, y, z), rotation) in LDraw units, -Y up.
PARTS = [
    # ---- base and feet
    ("3958", "black", (0, -8, 0), I),
    ("3023b", "black", (-30, -24, 0), ROT_Y90),
    ("3023b", "black", (30, -24, 0), ROT_Y90),
    ("3024", "pearl gold", (-30, -32, -10), I),
    ("3024", "pearl gold", (-30, -40, -10), I),
    ("3024", "pearl gold", (30, -32, -10), I),
    ("3024", "pearl gold", (30, -40, -10), I),
    # ---- hips and belt
    ("3020", "black", (0, -48, 0), I),
    ("3022", "dark blue", (-20, -56, 20), I),
    ("3022", "dark blue", (20, -56, 20), I),
    ("3020", "black", (0, -56, -20), I),
    ("3022", "pearl gold", (0, -64, -20), I),
    ("3710", "dark blue", (0, -72, -30), I),
    ("3710", "dark blue", (0, -80, -30), I),
    ("3010", "dark blue", (0, -80, 30), I),
    # ---- chest
    ("3010py0", "dark blue", (0, -104, -30), I),
    ("3010", "dark blue", (0, -104, 30), I),
    ("11211", "red", (-10, -104, 0), ROT_Y90),
    ("11211", "red", (10, -104, 0), ROT_Y270),
    # ---- neck
    ("3022", "pearl gold", (0, -112, -20), I),
    ("3022", "pearl gold", (0, -112, 20), I),
    # ---- head core (bricks with side studs)
    ("22885", "light bluish grey", (0, -152, -30), I),
    ("22885", "light bluish grey", (0, -152, 30), ROT_Y180),
    ("22885", "light bluish grey", (0, -192, -30), I),
    ("22885", "light bluish grey", (-30, -192, 0), ROT_Y90),
    ("22885", "light bluish grey", (30, -192, 0), ROT_Y270),
    # ---- head top
    ("3020", "medium lavender", (0, -200, 20), I),
    ("3020", "medium lavender", (0, -200, -20), I),
    # ---- face
    ("87079", "medium lavender", (0, -172, -48), (1, 0, 0, 0, 0, -1, 0, 1, 0)),
    ("92593", "medium lavender", (0, -142, -48), (1, 0, 0, 0, 0, -1, 0, 1, 0)),
    ("2431pzi", "medium lavender", (0, -122, -48), (1, 0, 0, 0, 0, -1, 0, 1, 0)),
    ("98138pz0", "black", (-30, -142, -56), (1, 0, 0, 0, 0, -1, 0, 1, 0)),
    ("98138pz0", "black", (30, -142, -56), (1, 0, 0, 0, 0, -1, 0, 1, 0)),
    # ---- head sides: two upright 2x4 tiles each
    ("87079", "medium lavender", (-48, -152, -20), (0, 1, 0, 1, 0, 0, 0, 0, -1)),
    ("87079", "medium lavender", (-48, -152, 20), (0, 1, 0, 1, 0, 0, 0, 0, -1)),
    ("87079", "medium lavender", (48, -152, -20), (0, -1, 0, 1, 0, 0, 0, 0, 1)),
    ("87079", "medium lavender", (48, -152, 20), (0, -1, 0, 1, 0, 0, 0, 0, 1)),
    # ---- head back
    ("3020", "medium lavender", (20, -152, 48), (0, 0, -1, 1, 0, 0, 0, -1, 0)),
    ("3020", "medium lavender", (-20, -152, 48), (0, 0, -1, 1, 0, 0, 0, -1, 0)),
    # ---- shoulders and hinged forearms
    ("99206", "white", (-36, -94, 0), (0, 1, 0, 0, 0, 1, 1, 0, 0)),
    ("99206", "white", (36, -94, 0), (0, -1, 0, 0, 0, 1, -1, 0, 0)),
    ("3937", "black", (-60, -94, 0), (0, 1, 0, 0, 0, -1, -1, 0, 0)),
    ("3937", "black", (60, -94, 0), (0, -1, 0, 0, 0, -1, 1, 0, 0)),
    ("6134", "medium lavender", (-58.66039, -89, 0), (0, C30, S30, 0, -S30, C30, 1, 0, 0)),
    ("6134", "medium lavender", (58.66034, -89, 0), (0, -C30, -S30, 0, -S30, C30, -1, 0, 0)),
    # ---- left fist
    ("3023b", "medium lavender", (-60.58863, -76.3397, 10), (-S30, C30, 0, -C30, -S30, 0, 0, 0, 1)),
    ("3023b", "medium lavender", (-60.58863, -76.3397, -10), (-S30, C30, 0, -C30, -S30, 0, 0, 0, 1)),
    ("3023b", "medium lavender", (-72.51687, -81, 0), (0, C30, S30, 0, -S30, C30, 1, 0, 0)),
    ("54200", "medium lavender", (-72.51687, -81, -10), (0, C30, S30, 0, -S30, C30, 1, 0, 0)),
    # ---- right gauntlet
    ("3023b", "medium lavender", (60.58858, -76.3397, -10), (-S30, -C30, 0, C30, -S30, 0, 0, 0, 1)),
    ("99780", "black", (67.51682, -72.3397, -10), (-S30, -C30, 0, C30, -S30, 0, 0, 0, 1)),
    ("3022", "pearl gold", (74.44506, -68.3397, 0), (-S30, -C30, 0, C30, -S30, 0, 0, 0, 1)),
    ("3069bpzj", "pearl gold", (69.24888, -71.3397, -32), (-S30, 0, C30, C30, 0, S30, 0, 1, 0)),
]


def build():
    model = Assembly("thanos")
    for part, color, t, rot in PARTS:
        if part != "3958":
            t = (t[0], t[1] + DROP, t[2])
        model.add(part, pose=Pose(tuple(float(v) for v in rot), tuple(float(v) for v in t)), color=color)
    return model


if __name__ == "__main__":
    from brickagent import check, connections

    m = build()
    print("components", len(connections(m).components))
    check(m)
