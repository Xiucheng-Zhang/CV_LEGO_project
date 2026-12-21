from brickagent import Assembly, Pose, check

# Rotation matrices (row-major, LDraw convention)
I3 = (1, 0, 0, 0, 1, 0, 0, 0, 1)
R180 = (-1, 0, 0, 0, 1, 0, 0, 0, -1)
# 22885 side studs face local -Z; these turn them to face +X / -X / +Z
FACE_PX = (0, 0, -1, 0, 1, 0, 1, 0, 0)
FACE_NX = (0, 0, 1, 0, 1, 0, -1, 0, 0)
FACE_PZ = R180
# vertical plates: studs pointing -Z / +Z / -X / +X
PANEL_NZ = (1, 0, 0, 0, 0, -1, 0, 1, 0)
PANEL_PZ = (1, 0, 0, 0, 0, 1, 0, -1, 0)
PANEL_NX = (0, 1, 0, 0, 0, 1, 1, 0, 0)
PANEL_PX = (0, -1, 0, 0, 0, -1, 1, 0, 0)

EAR_HOLE = 0
WHITE = "white"
LBG = "light bluish grey"


def P(x, y, z, rot=I3):
    return Pose(rot=tuple(float(v) for v in rot), t=(float(x), float(y), float(z)))


def build():
    m = Assembly("sheep")

    def put(part, color, x, y, z, rot=I3):
        return m.add(part, pose=P(x, y, z, rot), color=color)

    # ---------------- base ----------------
    put("3958", "black", 0, 32, 0, R180)
    put("4477", "black", 0, 40, 50, R180)
    put("3666", "black", 0, 40, -50, R180)
    put("30565", "lime", -100, 32, 20, FACE_NX)
    put("30565", "lime", 100, 32, 20)
    put("41740", "black", 0, 24, -10)

    # ---------------- sheep ----------------
    # legs
    put("3004", LBG, -30, 0, 0, FACE_NX)
    put("3004", LBG, 30, 0, 0, FACE_NX)
    # bottom plate layer
    put("3021", WHITE, -10, -8, -20)
    put("3021", WHITE, -10, -8, 20)
    put("3710", WHITE, 30, -8, 0, FACE_NX)
    # lower ring of white bricks with studs facing out
    y = -48
    put("22885", WHITE, -20, y, -30)
    put("22885", WHITE, 20, y, -30)
    put("22885", WHITE, -20, y, 30, FACE_PZ)
    put("22885", WHITE, 20, y, 30, FACE_PZ)
    put("22885", WHITE, -30, y, 0, FACE_NX)
    put("22885", WHITE, 30, y, 0, FACE_PX)
    # head skeleton
    y = -88
    put("22885", "tan", 0, y, -30)
    put("22885", "tan", 0, y, 30, FACE_PZ)
    put("22885", "tan", -30, y, 0, FACE_NX)
    put("22885", "tan", 30, y, 0, FACE_PX)
    put("22885", "tan", 30, -128, 0, FACE_PX)
    # head panels
    put("3031", WHITE, 0, -88, -48, PANEL_NZ)
    put("3031", WHITE, 0, -88, 48, PANEL_PZ)
    lpanel = put("3031", WHITE, -48, -88, 0, PANEL_NX)
    put("3020", WHITE, 48, -68, 0, PANEL_PX)
    rpanel = put("3020", WHITE, 48, -108, 0, PANEL_PX)
    # ears
    for panel, x, yaw in ((lpanel, -48, 0), (rpanel, 48, 180)):
        m.attach("11477", to=panel.stud.near((x, -118, 10)), by=("hole", EAR_HOLE), yaw=yaw, color=LBG)
    # cap
    put("3020", WHITE, 0, -136, -20)
    put("3020", WHITE, 0, -136, 20)
    # eyes
    put("98138pz1", "black", -30, -98, -56, PANEL_NZ)
    put("98138pz1", "black", 30, -98, -56, PANEL_NZ)

    # ---------------- eggs ----------------
    put("3623", LBG, 110, 24, 50)
    put("3040b", "dark bluish grey", 110, 0, 50, FACE_PX)
    put("24947", "yellow", 110, -32, 50)
    put("4032a", "orange", 110, -40, 50)
    put("30367b", "medium azure", 110, -64, 50)
    put("24947", "red", 90, 0, 10)
    put("4032a", "dark purple", 90, -8, 10)
    put("30367b", "dark turquoise", 90, -32, 10)

    # ---------------- flower ----------------
    put("3062b", "green", -110, 8, 50)
    put("95343", "reddish brown", -90, 32, 30)
    put("4733", "lime", -110, -16, 50)
    put("11477", "coral", -120, -16, 50, (0, 1, 0, 0, 0, -1, -1, 0, 0))
    put("11477", "coral", -110, -16, 40, (1, 0, 0, 0, 0, -1, 0, 1, 0))
    put("11477", "coral", -100, -16, 50, (0, -1, 0, 0, 0, -1, 1, 0, 0))
    put("11477", "coral", -110, -16, 60, (-1, 0, 0, 0, 0, -1, 0, -1, 0))
    return m


if __name__ == "__main__":
    model = build()
    check(model)
