from brickagent import Assembly, Pose, check

# Rotation matrices (LDraw row-major)
I = (1, 0, 0, 0, 1, 0, 0, 0, 1)
R180 = (-1, 0, 0, 0, 1, 0, 0, 0, -1)
RZ = (0, 0, -1, 0, 1, 0, 1, 0, 0)      # long axis along Z
RZ2 = (0, 0, 1, 0, 1, 0, -1, 0, 0)
WL = (0, 0, 1, 1, 0, 0, 0, 1, 0)       # wheel, left side
WR = (0, 0, -1, 1, 0, 0, 0, -1, 0)     # wheel, right side

PARTS = [
    # ---------------- tractor chassis ----------------
    ("3034", "black", (-50, -16, -30), RZ),
    ("3034", "black", (-50, -24, 10), RZ),
    ("3020", "black", (-50, -16, 110), RZ),
    ("3022", "black", (-50, -24, 150), RZ2),
    ("3680c01", "light grey", (-50, -32, 150), I),
    # ---------------- tractor body ----------------
    ("3788", "red", (-50, -40, -70), R180),
    ("3032", "red", (-50, -32, 10), RZ),
    ("3010", "red", (-50, -56, 40), I),
    ("3002", "red", (-50, -56, -80), RZ),
    ("3822", "red", (-20, -56, -20), I),
    ("3821", "red", (-80, -56, -20), I),
    ("3023b", "blue", (-50, -64, 40), I),
    ("3023b", "blue", (-80, -64, -30), RZ2),
    ("3023b", "blue", (-20, -64, -30), RZ2),
    ("3021", "blue", (-50, -64, -60), RZ2),
    ("4175", "light grey", (-50, -64, -100), I),
    ("3068b", "white", (-50, -72, -90), I),
    ("4214", "white", (-50, -112, 40), I),
    ("3823", "trans clear", (-50, -112, -20), I),
    ("4213", "white", (-50, -120, 10), I),
    ("3024", "trans yellow", (-80, -128, -20), I),
    ("3024", "trans yellow", (-20, -128, -20), I),
    ("3957a", "black", (-80, -40, 60), I),
    ("3957a", "black", (-20, -40, 60), I),
    # ---------------- trailer box (z 130..450) ----------------
    ("3029", "white", (-50, -40, 250), RZ),          # floor
    # row 1 (-64..-40): sides 130..410, back = striped brick
    ("3008", "white", (-80, -64, 210), RZ),
    ("3009", "white", (-80, -64, 350), RZ),
    ("3008", "white", (-20, -64, 210), RZ),
    ("3009", "white", (-20, -64, 350), RZ),
    ("3001p0d", "white", (-50, -64, 430), R180),
    ("3004", "white", (-50, -64, 140), I),
    # row 2 (-88..-64): sides 150..430
    ("3009", "white", (-80, -88, 210), RZ),
    ("3008", "white", (-80, -88, 350), RZ),
    ("3009", "white", (-20, -88, 210), RZ),
    ("3008", "white", (-20, -88, 350), RZ),
    ("3622", "white", (-60, -88, 140), I),
    # row 3
    ("3008", "white", (-80, -112, 230), RZ),
    ("3009", "white", (-80, -112, 370), RZ),
    ("3008", "white", (-20, -112, 230), RZ),
    ("3009", "white", (-20, -112, 370), RZ),
    ("3010", "white", (-50, -112, 140), I),
    # row 4
    ("3009", "white", (-80, -136, 210), RZ),
    ("3008", "white", (-80, -136, 350), RZ),
    ("3009", "white", (-20, -136, 210), RZ),
    ("3008", "white", (-20, -136, 350), RZ),
    ("3010", "white", (-50, -136, 140), I),
    # back doors
    ("3853", "white", (-50, -136, 440), R180),
    ("3856", "white", (-10, -136, 452), RZ2),
    ("3856", "white", (-90, -136, 452), RZ),
    # roof
    ("3029", "white", (-50, -144, 250), RZ),
    ("3031", "white", (-50, -144, 410), R180),
    # trailer running gear
    ("3062b", "black", (-40, -32, 360), I),
]

AXLES = [-70, 110, 350]


def build():
    model = Assembly("mail truck")
    for stem, col, t, rot in PARTS:
        model.add(stem, pose=Pose(rot, t), color=col)
    for z in AXLES:
        model.add("4600", pose=Pose(I, (-50, -8, z)), color="light grey")
        for x, rot in ((-80, WL), (-20, WR)):
            model.add("4624", pose=Pose(rot, (x, -3, z)), color="light grey")
            model.add("4084", pose=Pose(rot, (x, -3, z)), color="black")
    return model


if __name__ == "__main__":
    m = build()
    check(m)
