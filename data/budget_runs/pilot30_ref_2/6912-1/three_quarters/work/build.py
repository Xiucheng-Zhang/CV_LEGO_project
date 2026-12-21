"""96-piece Super Soarer: preserved airframe, simplified landing gear and intakes.

The nose, cockpit, wings, colored trim and tail retain their original proportions.
The retractable gear and small side decorations are omitted; the front intakes
use a single pinned plate each. Exhaust cones seat on real round-brick studs.
"""
from brickagent import Assembly, Pose


# LDraw placements: color, x/y/z in LDU, rotation matrix, part id.
# These are the redesigned airframe's parts, independent of the reference files.
AIRFRAME = """\
15 0 0 0 1 0 0 0 1 0 0 0 1 3710.dat
71 30 8 90 0 0 -1 0 1 0 1 0 0 4477.dat
71 -30 8 90 0 0 -1 0 1 0 1 0 0 4477.dat
14 -30 0 30 0 0 -1 0 1 0 1 0 0 3023b.dat
14 30 0 30 0 0 -1 0 1 0 1 0 0 3023b.dat
72 -50 0 70 -1 0 0 0 1 0 0 0 -1 3021.dat
72 50 0 70 -1 0 0 0 1 0 0 0 -1 3021.dat
14 -30 0 120 0 0 1 0 1 0 -1 0 0 3623.dat
14 30 0 120 0 0 1 0 1 0 -1 0 0 3623.dat
71 0 0 170 1 0 0 0 1 0 0 0 1 3020.dat
71 0 8 190 0 0 -1 0 1 0 1 0 0 3020.dat
72 0 8 -20 0 0 1 0 1 0 -1 0 0 3021.dat
71 0 0 230 0 0 -1 0 1 0 1 0 0 3020.dat
0 10 -24 230 0 0 -1 0 1 0 1 0 0 30414.dat
0 -10 -24 230 0 0 1 0 1 0 -1 0 0 30414.dat
72 -30 -24 170 0 0 -1 0 1 0 1 0 0 32000.dat
72 30 -24 170 0 0 -1 0 1 0 1 0 0 32000.dat
14 -30 -24 120 0 0 1 0 1 0 -1 0 0 3622.dat
14 30 -24 120 0 0 1 0 1 0 -1 0 0 3622.dat
14 -30 -24 50 0 0 1 0 1 0 -1 0 0 3010.dat
71 30 -24 70 0 0 -1 0 1 0 1 0 0 3700.dat
14 20 -24 30 -1 0 0 0 1 0 0 0 -1 3003.dat
15 -20 0 -40 1 0 0 0 1 0 0 0 1 43722.dat
15 20 0 -40 1 0 0 0 1 0 0 0 1 43723.dat
14 20 -24 -30 1 0 0 0 1 0 0 0 1 41768.dat
14 -20 -24 -30 1 0 0 0 1 0 0 0 1 41767.dat
71 60 -24 80 -1 0 0 0 1 0 0 0 -1 3660b.dat
71 -60 -24 80 -1 0 0 0 1 0 0 0 -1 3660b.dat
71 60 -24 60 1 0 0 0 1 0 0 0 1 3700.dat
71 -60 -24 60 1 0 0 0 1 0 0 0 1 3700.dat
15 0 -32 10 0 0 -1 0 1 0 1 0 0 3795.dat
0 40 -32 70 0 0 -1 0 1 0 1 0 0 3022.dat
0 -40 -32 70 0 0 -1 0 1 0 1 0 0 3022.dat
15 0 -32 -60 1 0 0 0 1 0 0 0 1 44728.dat
71 0 -32 110 1 0 0 0 1 0 0 0 1 3034.dat
71 0 -32 150 1 0 0 0 1 0 0 0 1 3034.dat
71 70 -32 70 0 0 -1 0 1 0 1 0 0 44728.dat
72 92 -22 70 0 -1 0 0 0 -1 1 0 0 2412b.dat
71 -70 -32 70 0 0 1 0 1 0 -1 0 0 44728.dat
72 -92 -22 70 0 1 0 0 0 -1 -1 0 0 2412b.dat
272 20 -32 210 -1 0 0 0 1 0 0 0 -1 41769.dat
272 -20 -32 210 -1 0 0 0 1 0 0 0 -1 41770.dat
14 30 -40 100 0 0 1 0 1 0 -1 0 0 3623.dat
14 -30 -40 100 0 0 1 0 1 0 -1 0 0 3623.dat
14 30 -48 40 1 0 0 0 1 0 0 0 1 50950.dat
14 -30 -48 40 1 0 0 0 1 0 0 0 1 50950.dat
0 0 -40 50 0 0 -1 0 1 0 1 0 0 3034.dat
0 -10 -31.27 -50 1 0 0 0 1 0 0 0 1 61409b.dat
0 10 -31.27 -50 1 0 0 0 1 0 0 0 1 61409b.dat
14 100 -40 150 1 0 0 0 1 0 0 0 1 3832.dat
14 -100 -40 150 1 0 0 0 1 0 0 0 1 3832.dat
0 0 -32 260 -1 0 0 0 1 0 0 0 -1 93274.dat
72 20 -12 298 0 0 1 -1 0 0 0 -1 0 3941.dat
72 -20 -12 298 0 0 1 -1 0 0 0 -1 0 3941.dat
14 0 -40 210 0 0 -1 0 1 0 1 0 0 3020.dat
14 0 -40 280 1 0 0 0 1 0 0 0 1 2419.dat
14 120 -40 100 0 0 -1 0 1 0 1 0 0 50304.dat
14 -120 -40 100 0 0 1 0 1 0 -1 0 0 50305.dat
14 60 -40 60 1 0 0 0 1 0 0 0 1 3023b.dat
14 -60 -40 60 1 0 0 0 1 0 0 0 1 3023b.dat
0 0 -12 -122 1 0 0 0 0 -1 0 1 0 3942b.dat
14 0 -48 210 0 0 -1 0 1 0 1 0 0 3832.dat
0 0 -48 10 0 0 -1 0 1 0 1 0 0 3020.dat
71 0 -48 100 1 0 0 0 1 0 0 0 1 3023b.dat
15 0 -48 70 1 0 0 0 1 0 0 0 1 3068b.dat
71 60 -14 42 -1 0 0 0 0 1 0 1 0 2476a.dat
71 -60 -14 42 1 0 0 0 0 -1 0 1 0 2476a.dat
272 -40 -48 110 1 0 0 0 1 0 0 0 1 41769.dat
272 40 -48 110 1 0 0 0 1 0 0 0 1 41770.dat
272 100 -48 160 1 0 0 0 1 0 0 0 1 4162.dat
272 -100 -48 160 1 0 0 0 1 0 0 0 1 4162.dat
15 200 -48 140 1 0 0 0 1 0 0 0 1 43723.dat
15 -200 -48 140 1 0 0 0 1 0 0 0 1 43722.dat
40 0 -48 -10 1 0 0 0 1 0 0 0 1 30602.dat
40 0 -48 30 -1 0 0 0 1 0 0 0 -1 30602.dat
272 60 -48 300 1 0 0 0 1 0 0 0 1 2431.dat
272 -60 -48 300 1 0 0 0 1 0 0 0 1 2431.dat
14 60 -48 270 0 0 -1 0 1 0 1 0 0 41769.dat
14 -60 -48 270 0 0 1 0 1 0 -1 0 0 41770.dat
14 0 -56 290 1 0 0 0 1 0 0 0 1 3020.dat
15 0 -56 260 1 0 0 0 1 0 0 0 1 3794b.dat
15 -10 -56 170 0 0 -1 0 1 0 1 0 0 4162.dat
15 10 -56 170 0 0 -1 0 1 0 1 0 0 4162.dat
72 30 -56 130 0 0 -1 0 1 0 1 0 0 2412b.dat
72 -30 -56 130 0 0 -1 0 1 0 1 0 0 2412b.dat
15 0 -64 280 1 0 0 0 1 0 0 0 1 3794b.dat
15 0 -64 300 1 0 0 0 1 0 0 0 1 3794b.dat
14 0 -64 260 1 0 0 0 1 0 0 0 1 3024.dat
14 0 -88 280 1 0 0 0 1 0 0 0 1 3040b.dat
14 0 -88 300 -1 0 0 0 1 0 0 0 -1 3665b.dat
14 0 -112 300 1 0 0 0 1 0 0 0 1 3040b.dat
14 0 -112 320 1 0 0 0 1 0 0 0 1 3005.dat
36 0 -112 300 1 0 0 0 1 0 0 0 1 54200.dat
36 0 -112 320 -1 0 0 0 1 0 0 0 -1 54200.dat
"""


def build():
    model = Assembly("Super Soarer — 96 pieces")
    placed = []
    for line in AIRFRAME.splitlines():
        row = line.split()
        pose = Pose(rot=tuple(map(float, row[4:13])),
                    t=tuple(map(float, row[1:4])))
        placed.append(model.add(row[13].removesuffix(".dat"),
                                color=int(row[0]), pose=pose))

    exhaust_orientation = Pose(rot=(0, 0, 1, -1, 0, 0, 0, -1, 0))
    for engine_index, x in ((52, 10), (53, -10)):
        model.attach("4589", to=placed[engine_index].stud.near((x, -22, 298)),
                     by=("tube", 0), orient=exhaust_orientation,
                     color="trans orange")
    return model


if __name__ == "__main__":
    from brickagent import check
    model = build()
    check(model)
    model.write("model.mpd")
