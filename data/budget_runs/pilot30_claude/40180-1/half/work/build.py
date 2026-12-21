from brickagent import Assembly, Pose

# LDraw rotation matrices used by the original model
I = (1, 0, 0, 0, 1, 0, 0, 0, 1)
R180 = (-1, 0, 0, 0, 1, 0, 0, 0, -1)
RZ = (0, 0, 1, 0, 1, 0, -1, 0, 0)    # long axis along Z
RZ2 = (0, 0, -1, 0, 1, 0, 1, 0, 0)   # long axis along Z, turned the other way
R45 = (0.707106781186547, 0, 0.707106781186548, 0, 1, 0, -0.707106781186548, 0, 0.707106781186547)
RSIGN = (0, 0, 1, 1, 0, 0, 0, 1, 0)  # plate standing upright, facing -Z

LBG, DBG, DB, DT = "light bluish grey", "dark bluish grey", "dark blue", "dark tan"
TC, MB, W = "trans clear", "medium blue", "white"

PARTS = [
    # base
    ("3036", "black", -10, 0, -10, RZ),
    # light grey band under the building
    ("3666", LBG, -10, -8, 60, I),
    ("3710", LBG, -60, -8, -10, RZ),
    ("3710", LBG, 40, -8, -10, RZ),
    # sidewalk
    ("3710", LBG, -10, -8, -60, I),
    ("3070b", LBG, -60, -8, -60, I),
    ("3070b", LBG, 40, -8, -60, I),
    ("3023b", LBG, -40, -8, -30, RZ2),
    ("3023b", LBG, 20, -8, -30, RZ2),
    ("3069b", "red", -20, -8, -30, RZ2),
    ("3069b", "red", 0, -8, -30, RZ2),
    ("3023b", "green", -50, -8, -80, I),
    ("3023b", "green", 30, -8, -80, I),
    ("2412b", W, -10, -8, -80, I),
    # flower pots
    ("6141", "dark purple", -40, -16, -40, R180),
    ("6141", "dark purple", 20, -16, -40, R180),
    ("33291", "bright green", -40, -24, -40, R45),
    ("33291", "bright green", 20, -24, -40, R45),
    # street lamp
    ("64644", "black", -60, -48, -80, RZ),
    # ground floor
    ("3622", DBG, -40, -32, 60, R180),
    ("3622", DBG, 20, -32, 60, R180),
    ("32000", DBG, -60, -32, 30, RZ),
    ("32000", DBG, 40, -32, 30, RZ),
    ("3065", TC, -50, -32, 0, R180),
    ("3065", TC, 30, -32, 0, R180),
    ("3065", TC, -50, -32, -20, R180),
    ("3065", TC, 30, -32, -20, R180),
    # dark blue band
    ("3710", DB, -60, -40, 10, RZ),
    ("3710", DB, 40, -40, 10, RZ),
    ("3666", DB, -10, -40, 60, R180),
    # marquee
    ("3020", LBG, -10, -40, -30, I),
    ("3710", W, -10, -48, -40, I),
    ("3710", W, -10, -48, -20, I),
    # medium blue band behind the marquee (hangs from the roof)
    ("3004", MB, -30, -64, 0, I),
    ("3004", MB, 10, -64, 0, I),
    # second floor
    ("4070", "tan", -60, -64, -20, I),
    ("4070", "tan", 40, -64, -20, I),
    ("98283", DT, -60, -64, 50, RZ2),
    ("98283", DT, -60, -64, 10, RZ2),
    ("98283", DT, 40, -64, 50, RZ),
    ("98283", DT, 40, -64, 10, RZ),
    ("98283", DT, -30, -64, 60, I),
    ("98283", DT, 10, -64, 60, I),
    # roof of the second floor
    ("3020", LBG, -50, -72, 30, RZ),
    ("3020", LBG, -10, -72, 30, RZ),
    ("3020", LBG, 30, -72, 30, RZ),
    ("3023b", DT, -50, -72, -20, R180),
    ("3023b", DT, 30, -72, -20, R180),
    # third level
    ("98283", DT, -50, -96, 40, I),
    ("98283", DT, -10, -96, 40, I),
    ("98283", DT, 30, -96, 40, I),
    ("98283", DT, -50, -96, -20, R180),
    ("98283", DT, 30, -96, -20, R180),
    ("3065", TC, -60, -96, 10, RZ),
    ("3065", TC, 40, -96, 10, RZ),
    ("3004", MB, 0, -96, 10, RZ),
    ("87079", DB, -50, -104, 10, RZ2),
    ("87079", DB, 30, -104, 10, RZ2),
    ("3068b", DB, -10, -104, 30, R180),
    # sign tower
    ("3004", MB, -10, -120, 0, I),
    ("3794b", MB, -10, -128, 0, I),
    ("6091", W, -10, -144, 0, I),
    ("87087", W, -10, -112, -20, I),
]


SIGN_HOLE = 1


def build():
    model = Assembly("theater")
    for stem, col, x, y, z, rot in PARTS:
        placed = model.add(stem, pose=Pose(rot=tuple(float(v) for v in rot), t=(x, y, z)), color=col)
        if stem == "87087":
            holder = placed
    # upright sign on the side stud, with four marquee lights
    sign = model.attach("3710", to=holder.open[0], by=("hole", SIGN_HOLE), orient=Pose(rot=RSIGN), color=W)
    for stud in sign.stud:
        model.attach("6141", to=stud, by=("tube", 0), color="trans yellow")
    return model


if __name__ == "__main__":
    from brickagent import check, connections
    m = build()
    print(len(connections(m).components))
    from brickagent import parts
    for p in parts(m)[-6:]:
        print(p.stem, p.pos)
    check(m)
