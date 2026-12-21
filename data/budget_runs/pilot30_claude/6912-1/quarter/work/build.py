from brickagent import Assembly, Pose

# LDraw-style rotation matrices (row-major)
ID3 = (1, 0, 0, 0, 1, 0, 0, 0, 1)
R180 = (-1, 0, 0, 0, 1, 0, 0, 0, -1)
ALONG_Z = (0, 0, -1, 0, 1, 0, 1, 0, 0)   # quarter turn: part's X runs along model Z
ALONG_Z2 = (0, 0, 1, 0, 1, 0, -1, 0, 0)  # opposite quarter turn
NOSE = (1, 0, 0, 0, 0, -1, 0, 1, 0)      # part's -Y (up) points to -Z (forward)

# (stem, color, x, y, z, rotation) -- nose points to -Z, -Y is up
LAYOUT = [
    # nose and front fuselage
    ("41767", "yellow", -20, -24, -30, ID3),
    ("41768", "yellow", 20, -24, -30, ID3),
    ("3003", "yellow", -20, -24, 30, ID3),
    ("3003", "yellow", 20, -24, 30, ID3),
    ("44728", "white", 0, -32, -60, ID3),
    ("3942b", "black", 0, -12, -122, NOSE),
    ("3795", "white", 0, -32, 10, ALONG_Z),
    ("3034", "black", 0, -40, 50, ALONG_Z),
    # cockpit
    ("30602", "trans brown", 0, -40, -10, ID3),
    ("30602", "trans brown", 0, -40, 30, R180),
    ("3068b", "white", 0, -48, 90, ID3),
    # main wings
    ("3832", "yellow", 100, -40, 150, ID3),
    ("3832", "yellow", -100, -40, 150, ID3),
    ("50304", "yellow", 120, -40, 100, ALONG_Z),
    ("50305", "yellow", -120, -40, 100, ALONG_Z2),
    ("4162", "dark blue", 100, -48, 160, ID3),
    ("4162", "dark blue", -100, -48, 160, ID3),
    ("43723", "white", 200, -48, 140, ID3),
    ("43722", "white", -200, -48, 140, ID3),
    ("41770", "dark blue", 40, -48, 110, ID3),
    ("41769", "dark blue", -40, -48, 110, ID3),
    # spine and tail
    ("3832", "yellow", 0, -48, 210, ALONG_Z),
    ("4162", "white", 10, -56, 170, ALONG_Z),
    ("4162", "white", -10, -56, 170, ALONG_Z),
    ("2419", "yellow", 0, -40, 280, ID3),
    ("41769", "yellow", 60, -48, 270, ALONG_Z),
    ("41770", "yellow", -60, -48, 270, ALONG_Z2),
    ("93274", "black", 0, -32, 260, R180),
    ("3794b", "white", 0, -56, 300, ID3),
    ("3040b", "yellow", 0, -80, 300, ID3),
    ("3040b", "yellow", 0, -104, 320, ID3),
    ("54200", "trans red", 0, -104, 320, ID3),
]


def build():
    model = Assembly("super_soarer")
    for stem, color, x, y, z, rot in LAYOUT:
        model.add(stem, pose=Pose(rot=tuple(float(v) for v in rot), t=(x, y, z)), color=color)
    return model


if __name__ == "__main__":
    from brickagent import check, connections
    m = build()
    check(m)
    print("components:", len(connections(m).components))
