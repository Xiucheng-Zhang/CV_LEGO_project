from brickagent import Assembly, Pose, check

BLACK, LBG, DBG, TAN, RB = "black", "light bluish grey", "dark bluish grey", "tan", "reddish brown"

# rotations (LDraw row-major 3x3)
I = (1, 0, 0, 0, 1, 0, 0, 0, 1)
R180 = (-1, 0, 0, 0, 1, 0, 0, 0, -1)
ALONG_Z_A = (0, 0, 1, 0, 1, 0, -1, 0, 0)    # long axis along Z
ALONG_Z_B = (0, 0, -1, 0, 1, 0, 1, 0, 0)
FACE_FRONT = (-1, 0, 0, 0, 0, 1, 0, 1, 0)   # plate studs point -Z (front)
FACE_FRONT2 = (1, 0, 0, 0, 0, -1, 0, 1, 0)  # plate studs point -Z, flipped
FACE_BACK = (1, 0, 0, 0, 0, 1, 0, -1, 0)    # plate studs point +Z (back)
FACE_PX = (0, -1, 0, 0, 0, 1, -1, 0, 0)     # plate studs point +X
FACE_NX = (0, 1, 0, 0, 0, 1, 1, 0, 0)       # plate studs point -X


DY = 8  # everything above the legs sits one plate lower than in the original


def put(m, part, color, x, y, z, rot=I, dy=DY):
    return m.add(part, pose=Pose(rot=tuple(float(v) for v in rot), t=(float(x), float(y + dy), float(z))), color=color)


def build():
    m = Assembly("hermione")

    # --- base and legs ---
    put(m, "3958", BLACK, 0, -8, 0, dy=0)
    put(m, "92593", BLACK, 0, -16, -10, dy=0)
    for x in (-30, 30):
        put(m, "3023b", LBG, x, -24, 0, ALONG_Z_A, dy=0)
        put(m, "3023b", TAN, x, -32, 0, ALONG_Z_A, dy=0)

    # --- skirt ---
    put(m, "3020", DBG, 0, -48, 0)
    put(m, "3001", DBG, 0, -72, 0)
    put(m, "3010pzl", DBG, 0, -72, -30)
    put(m, "3010pzl", DBG, 0, -72, 30, R180)
    put(m, "3031", LBG, 0, -80, 0)

    # --- torso ---
    put(m, "3010", LBG, 0, -104, 30)
    put(m, "11211", LBG, 30, -104, 0, ALONG_Z_B)
    put(m, "11211", LBG, -30, -104, 0, ALONG_Z_A)
    put(m, "3005", LBG, 30, -104, -30)
    put(m, "3005", LBG, -30, -104, -30)
    put(m, "3004pz3", LBG, 0, -104, -30)
    put(m, "3710", LBG, 0, -112, -30)
    put(m, "3710", LBG, 0, -112, 30)

    # --- arms, wand, book ---
    put(m, "3022", LBG, -48, -84, 0, (0, 1, 0, -1, 0, 0, 0, 0, 1))
    put(m, "3022", LBG, 48, -84, 0, (0, -1, 0, -1, 0, 0, 0, 0, -1))
    put(m, "11476", TAN, -56, -74, 0, (0, 1, 0, 0, 0, -1, -1, 0, 0))
    put(m, "30374", "dark brown", -54, -54, 15, (1, 0, 0, 0, 0, 1, 0, -1, 0))
    hand = put(m, "11476", TAN, 56, -74, 0, (0, -1, 0, 0, 0, -1, 1, 0, 0))
    # a brown slab on the right hand stands in for the book
    m.attach("3023b", to=hand.stud[0], by=("hole", 0), color=RB)
    put(m, "3069b", LBG, -56, -94, 0, (0, 1, 0, 0, 0, -1, -1, 0, 0))
    put(m, "3069b", LBG, 56, -94, 0, (0, -1, 0, 0, 0, -1, 1, 0, 0))

    # --- head core: two rings of bricks with side studs ---
    # lower ring: long sides; upper ring: long front and back (interlocked)
    put(m, "22885", LBG, 0, -152, -30)            # front
    put(m, "22885", LBG, 0, -152, 30, R180)       # back
    for z in (-20, 20):
        put(m, "22885", LBG, 30, -152, z, ALONG_Z_B)   # studs +X
        put(m, "22885", LBG, -30, -152, z, ALONG_Z_A)  # studs -X
    for x in (-20, 20):
        put(m, "22885", LBG, x, -192, -30)
        put(m, "22885", LBG, x, -192, 30, R180)
    put(m, "22885", LBG, 30, -192, 0, ALONG_Z_B)
    put(m, "22885", LBG, -30, -192, 0, ALONG_Z_A)

    # top of the hair
    put(m, "3020", RB, 0, -200, 0, ALONG_Z_A)
    for z in (-20, 20):
        put(m, "15068", RB, -20, -192, z, ALONG_Z_A)
        put(m, "15068", RB, 20, -192, z, ALONG_Z_B)

    # --- face ---
    put(m, "92593", TAN, 0, -142, -48, FACE_FRONT2)
    put(m, "2431", TAN, 0, -122, -48, FACE_FRONT2)
    for x in (-30, 30):
        put(m, "98138pz1", BLACK, x, -142, -56, FACE_FRONT2)

    # fringe
    put(m, "3710", TAN, 0, -162, -48, FACE_FRONT2)
    for x in (-30, -10, 10, 30):
        put(m, "11477", RB, x, -172, -40, FACE_FRONT)

    # --- side hair ---
    put(m, "3020", RB, 48, -172, 0, FACE_PX)
    put(m, "3020", RB, -48, -172, 0, FACE_NX)
    for z in (-20, 20):
        put(m, "15068", RB, 40, -132, z, FACE_PX)
        put(m, "15068", RB, -40, -132, z, FACE_NX)

    # --- back hair ---
    for y in (-182, -162, -142):
        put(m, "3710", RB, 0, y, 48, FACE_BACK)
    for x in (-20, 20):
        put(m, "3023b", RB, x, -122, 48, FACE_BACK)

    return m


if __name__ == "__main__":
    check(build())
