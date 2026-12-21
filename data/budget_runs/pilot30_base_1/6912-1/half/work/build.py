"""64-piece Super Soarer: broad wings, glazed cockpit, intakes and twin jets.

The outer wing and tail geometry is retained at the original scale. A thin,
interlocked plate structure replaces the landing gear and boxed underside.
All parts and colours come from the original inventory.
"""
from brickagent import Assembly, ID, Pose

# LDraw colour, position, orientation, and part for the structural shell.
# Keeping the poses explicit makes the asymmetric wedge orientations clear.
_SHELL = """
14 -30 -24 50 0 0 1 0 1 0 -1 0 0 3010.dat
14 20 -24 30 -1 0 0 0 1 0 0 0 -1 3003.dat
14 20 -24 -30 1 0 0 0 1 0 0 0 1 41768.dat
14 -20 -24 -30 1 0 0 0 1 0 0 0 1 41767.dat
71 60 -24 60 1 0 0 0 1 0 0 0 1 3700.dat
71 -60 -24 60 1 0 0 0 1 0 0 0 1 3700.dat
15 0 -32 10 0 0 -1 0 1 0 1 0 0 3795.dat
0 40 -32 70 0 0 -1 0 1 0 1 0 0 3022.dat
0 -40 -32 70 0 0 -1 0 1 0 1 0 0 3022.dat
15 0 -32 -60 1 0 0 0 1 0 0 0 1 44728.dat
71 0 -32 110 1 0 0 0 1 0 0 0 1 3034.dat
71 0 -32 150 1 0 0 0 1 0 0 0 1 3034.dat
14 30 -40 100 0 0 1 0 1 0 -1 0 0 3623.dat
14 -30 -40 100 0 0 1 0 1 0 -1 0 0 3623.dat
14 30 -48 40 1 0 0 0 1 0 0 0 1 50950.dat
14 -30 -48 40 1 0 0 0 1 0 0 0 1 50950.dat
0 0 -40 50 0 0 -1 0 1 0 1 0 0 3034.dat
14 100 -40 150 1 0 0 0 1 0 0 0 1 3832.dat
14 -100 -40 150 1 0 0 0 1 0 0 0 1 3832.dat
0 0 -32 260 -1 0 0 0 1 0 0 0 -1 93274.dat
72 20 -12 298 0 0 1 -1 0 0 0 -1 0 3941.dat
72 -20 -12 298 0 0 1 -1 0 0 0 -1 0 3941.dat
14 0 -40 210 0 0 -1 0 1 0 1 0 0 3020.dat
14 0 -40 280 1 0 0 0 1 0 0 0 1 2419.dat
14 120 -40 100 0 0 -1 0 1 0 1 0 0 50304.dat
14 -120 -40 100 0 0 1 0 1 0 -1 0 0 50305.dat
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
    model = Assembly("Super Soarer - 64 pieces")
    exhausts = []
    nose_bracket = None
    for row in _SHELL.splitlines():
        if not row.strip():
            continue
        fields = row.split()
        stem = fields[13].removesuffix(".dat")
        pos = tuple(map(float, fields[1:4]))
        rot = tuple(map(float, fields[4:13]))
        piece = model.add(stem, color=int(fields[0]), pose=Pose(rot, pos))
        if stem == "3941":
            exhausts.append(piece)
        if stem == "44728":
            nose_bracket = piece

    # Seat the nose grilles exactly on the bracket's two horizontal studs.
    for x in (-10, 10):
        model.attach("61409b", to=nose_bracket.stud.near((x, -32, -60)),
                     by=("hole", 0), orient=ID, color="black")

    # Each round exhaust has four studs, so flames use the outer lower stud.
    rearward = Pose((0, 0, 1, -1, 0, 0, 0, -1, 0))
    for exhaust in exhausts:
        x = 30 if exhaust.stud[0].at[0] > 0 else -30
        model.attach("4589", to=exhaust.stud.near((x, -2, 298)),
                     by=("tube", 0), orient=rearward, color="trans orange")
    return model


if __name__ == "__main__":
    from brickagent import check, connections, parts
    model = build()
    assert len(parts(model)) == 64
    assert len(connections(model).components) == 1
    check(model)
    model.write("model.mpd")
