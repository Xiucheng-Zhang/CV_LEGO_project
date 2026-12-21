"""95-piece flight configuration of the Super Soarer jet."""
from brickagent import Assembly, Pose

# Authored LDraw placements, grouped by aircraft feature. No runtime source files.

# Pointed nose and tapered yellow forebody with white lower edge
_GROUP_0 = """
1 15 -20 0 -40 1 0 0 0 1 0 0 0 1 43722.dat
1 15 20 0 -40 1 0 0 0 1 0 0 0 1 43723.dat
1 14 20 -24 -30 1 0 0 0 1 0 0 0 1 41768.dat
1 14 -20 -24 -30 1 0 0 0 1 0 0 0 1 41767.dat
1 15 0 -32 -60 1 0 0 0 1 0 0 0 1 44728.dat
1 0 -10 -31.27 -50 1 0 0 0 1 0 0 0 1 61409b.dat
1 0 10 -31.27 -50 1 0 0 0 1 0 0 0 1 61409b.dat
1 0 0 -12 -122 1 0 0 0 0 -1 0 1 0 3942b.dat
"""

# Smoky bubble cockpit, black surround, yellow shoulders
_GROUP_1 = """
1 14 30 -48 40 1 0 0 0 1 0 0 0 1 50950.dat
1 14 -30 -48 40 1 0 0 0 1 0 0 0 1 50950.dat
1 0 0 -48 10 0 0 -1 0 1 0 1 0 0 3020.dat
1 40 0 -48 -10 1 0 0 0 1 0 0 0 1 30602.dat
1 40 0 -48 30 -1 0 0 0 1 0 0 0 -1 30602.dat
"""

# Two broad yellow main wings, blue trailing stripes, white tips
_GROUP_2 = """
1 71 0 -32 110 1 0 0 0 1 0 0 0 1 3034.dat
1 71 0 -32 150 1 0 0 0 1 0 0 0 1 3034.dat
1 14 100 -40 150 1 0 0 0 1 0 0 0 1 3832.dat
1 14 -100 -40 150 1 0 0 0 1 0 0 0 1 3832.dat
1 14 120 -40 100 0 0 -1 0 1 0 1 0 0 50304.dat
1 14 -120 -40 100 0 0 1 0 1 0 -1 0 0 50305.dat
1 272 -40 -48 110 1 0 0 0 1 0 0 0 1 41769.dat
1 272 40 -48 110 1 0 0 0 1 0 0 0 1 41770.dat
1 272 100 -48 160 1 0 0 0 1 0 0 0 1 4162.dat
1 272 -100 -48 160 1 0 0 0 1 0 0 0 1 4162.dat
1 15 200 -48 140 1 0 0 0 1 0 0 0 1 43723.dat
1 15 -200 -48 140 1 0 0 0 1 0 0 0 1 43722.dat
"""

# Two simplified gray side intake pods with grille faces
_GROUP_3 = """
1 71 60 -24 80 -1 0 0 0 1 0 0 0 -1 3660b.dat
1 71 -60 -24 80 -1 0 0 0 1 0 0 0 -1 3660b.dat
1 71 60 -24 60 1 0 0 0 1 0 0 0 1 3700.dat
1 71 -60 -24 60 1 0 0 0 1 0 0 0 1 3700.dat
1 0 40 -32 70 0 0 -1 0 1 0 1 0 0 3022.dat
1 0 -40 -32 70 0 0 -1 0 1 0 1 0 0 3022.dat
1 71 70 -32 70 0 0 -1 0 1 0 1 0 0 44728.dat
1 72 92 -22 70 0 -1 0 0 0 -1 1 0 0 2412b.dat
1 71 -70 -32 70 0 0 1 0 1 0 -1 0 0 44728.dat
1 72 -92 -22 70 0 1 0 0 0 -1 -1 0 0 2412b.dat
1 14 60 -40 60 1 0 0 0 1 0 0 0 1 3023b.dat
1 14 -60 -40 60 1 0 0 0 1 0 0 0 1 3023b.dat
"""

# Two small yellow and blue horizontal tailplanes
_GROUP_4 = """
1 14 0 -40 280 1 0 0 0 1 0 0 0 1 2419.dat
1 272 60 -48 300 1 0 0 0 1 0 0 0 1 2431.dat
1 272 -60 -48 300 1 0 0 0 1 0 0 0 1 2431.dat
1 14 60 -48 270 0 0 -1 0 1 0 1 0 0 41769.dat
1 14 -60 -48 270 0 0 1 0 1 0 -1 0 0 41770.dat
"""

# One tall swept yellow fin with a white foot and red cap
_GROUP_5 = """
1 14 0 -56 290 1 0 0 0 1 0 0 0 1 3020.dat
1 15 0 -56 260 1 0 0 0 1 0 0 0 1 3794b.dat
1 15 0 -64 280 1 0 0 0 1 0 0 0 1 3794b.dat
1 15 0 -64 300 1 0 0 0 1 0 0 0 1 3794b.dat
1 14 0 -64 260 1 0 0 0 1 0 0 0 1 3024.dat
1 14 0 -88 280 1 0 0 0 1 0 0 0 1 3040b.dat
1 14 0 -88 300 -1 0 0 0 1 0 0 0 -1 3665b.dat
1 14 0 -112 300 1 0 0 0 1 0 0 0 1 3040b.dat
1 14 0 -112 320 1 0 0 0 1 0 0 0 1 3005.dat
1 36 0 -112 300 1 0 0 0 1 0 0 0 1 54200.dat
1 36 0 -112 320 -1 0 0 0 1 0 0 0 -1 54200.dat
"""

# Two gray circular jet exhausts and orange flames
_GROUP_6 = """
1 0 0 -32 260 -1 0 0 0 1 0 0 0 -1 93274.dat
1 72 20 -12 298 0 0 1 -1 0 0 0 -1 0 3941.dat
1 72 -20 -12 298 0 0 1 -1 0 0 0 -1 0 3941.dat
1 57 20 -12 322 0 0 1 -1 0 0 0 -1 0 4589.dat
1 57 -20 -12 322 0 0 1 -1 0 0 0 -1 0 4589.dat
"""

# Two upper gray vents
_GROUP_7 = """
1 72 30 -56 130 0 0 -1 0 1 0 1 0 0 2412b.dat
1 72 -30 -56 130 0 0 -1 0 1 0 1 0 0 2412b.dat
"""

# Long yellow fuselage, white dorsal stripe, blue lower rear body and internal structure
_GROUP_8 = """
1 15 0 0 0 1 0 0 0 1 0 0 0 1 3710.dat
1 71 30 8 90 0 0 -1 0 1 0 1 0 0 4477.dat
1 71 -30 8 90 0 0 -1 0 1 0 1 0 0 4477.dat
1 14 -30 0 30 0 0 -1 0 1 0 1 0 0 3023b.dat
1 14 30 0 30 0 0 -1 0 1 0 1 0 0 3023b.dat
1 72 -50 0 70 -1 0 0 0 1 0 0 0 -1 3021.dat
1 72 50 0 70 -1 0 0 0 1 0 0 0 -1 3021.dat
1 14 -30 0 120 0 0 1 0 1 0 -1 0 0 3623.dat
1 14 30 0 120 0 0 1 0 1 0 -1 0 0 3623.dat
1 71 0 0 170 1 0 0 0 1 0 0 0 1 3020.dat
1 71 0 8 190 0 0 -1 0 1 0 1 0 0 3020.dat
1 72 0 8 -20 0 0 1 0 1 0 -1 0 0 3021.dat
1 71 0 0 230 0 0 -1 0 1 0 1 0 0 3020.dat
1 0 10 -24 230 0 0 -1 0 1 0 1 0 0 30414.dat
1 0 -10 -24 230 0 0 1 0 1 0 -1 0 0 30414.dat
1 72 -30 -24 170 0 0 -1 0 1 0 1 0 0 32000.dat
1 72 30 -24 170 0 0 -1 0 1 0 1 0 0 32000.dat
1 14 0 -24 170 -1 0 0 0 1 0 0 0 -1 3003.dat
1 14 -30 -24 120 0 0 1 0 1 0 -1 0 0 3622.dat
1 14 30 -24 120 0 0 1 0 1 0 -1 0 0 3622.dat
1 14 -30 -24 50 0 0 1 0 1 0 -1 0 0 3010.dat
1 71 30 -24 70 0 0 -1 0 1 0 1 0 0 3700.dat
1 14 20 -24 30 -1 0 0 0 1 0 0 0 -1 3003.dat
1 15 0 -32 10 0 0 -1 0 1 0 1 0 0 3795.dat
1 272 20 -32 210 -1 0 0 0 1 0 0 0 -1 41769.dat
1 272 -20 -32 210 -1 0 0 0 1 0 0 0 -1 41770.dat
1 14 30 -40 100 0 0 1 0 1 0 -1 0 0 3623.dat
1 14 -30 -40 100 0 0 1 0 1 0 -1 0 0 3623.dat
1 0 0 -40 50 0 0 -1 0 1 0 1 0 0 3034.dat
1 14 0 -40 210 0 0 -1 0 1 0 1 0 0 3020.dat
1 14 0 -48 210 0 0 -1 0 1 0 1 0 0 3832.dat
1 71 0 -48 100 1 0 0 0 1 0 0 0 1 3023b.dat
1 15 0 -48 70 1 0 0 0 1 0 0 0 1 3068b.dat
1 15 -10 -56 170 0 0 -1 0 1 0 1 0 0 4162.dat
1 15 10 -56 170 0 0 -1 0 1 0 1 0 0 4162.dat
"""


def build():
    model = Assembly("Super Soarer in flight")
    exhausts = []
    for block in (_GROUP_0, _GROUP_1, _GROUP_2, _GROUP_3, _GROUP_4, _GROUP_5, _GROUP_6, _GROUP_7, _GROUP_8,):
        for line in block.strip().splitlines():
            fields = line.split()
            stem = fields[14].removesuffix(".dat")
            if stem == "4589":
                continue
            piece = model.add(stem, color=int(fields[1]),
                      pose=Pose(tuple(map(float, fields[5:14])),
                                tuple(map(float, fields[2:5]))))
            if stem == "3941":
                exhausts.append(piece)
    for exhaust in exhausts:
        x, y, z = exhaust.pose.t
        model.attach("4589", to=exhaust.stud.near((x + (10 if x > 0 else -10), y - 10, z)),
                     by=("tube", 0), orient=Pose(exhaust.pose.rot), color=57)
    return model


if __name__ == "__main__":
    from brickagent import check
    model = build()
    check(model)
    model.write("model.mpd")
