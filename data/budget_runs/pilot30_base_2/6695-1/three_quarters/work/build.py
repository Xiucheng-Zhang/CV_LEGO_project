"""A 76-piece Shell tanker retaining the original cab and tank silhouette."""
from brickagent import Assembly, Pose, move, spin, UP

# LDraw placements for the retained bodywork. Coordinates are in LDU.
BODY = """
1 0 70 -40 -60 0 0 1 0 1 0 -1 0 0 3020.dat
1 0 70 -40 40 0 0 1 0 1 0 -1 0 0 3020.dat
1 0 70 -48 -20 0 0 1 0 1 0 -1 0 0 3034.dat
1 4 70 -64 -60 1 0 0 0 1 0 0 0 1 4211.dat
1 0 70 -64 60 1 0 0 0 1 0 0 0 1 3787.dat
1 4 70 -64 -90 1 0 0 0 1 0 0 0 1 3710.dat
1 15 70 -64 -70 1 0 0 0 1 0 0 0 1 3829c01.dat
1 4 40 -64 -20 0 0 1 0 1 0 -1 0 0 3023b.dat
1 4 100 -64 -20 0 0 1 0 1 0 -1 0 0 3023b.dat
1 0 70 -64 60 1 0 0 0 1 0 0 0 1 3680c01.dat
1 15 40 -88 -90 1 0 0 0 1 0 0 0 1 4070.dat
1 15 100 -88 -90 1 0 0 0 1 0 0 0 1 4070.dat
1 15 70 -88 -10 1 0 0 0 1 0 0 0 1 3010.dat
1 46 40 -78 -104 0 0 1 1 0 0 0 1 0 3024.dat
1 46 100 -78 -104 0 0 1 1 0 0 0 1 0 3024.dat
1 15 100 -88 -70 1 0 0 0 1 0 0 0 1 3822p60.dat
1 15 40 -88 -70 1 0 0 0 1 0 0 0 1 3821p60.dat
1 0 70 -88 -90 1 0 0 0 1 0 0 0 1 4175.dat
1 47 70 -136 -70 1 0 0 0 1 0 0 0 1 3823.dat
1 15 70 -144 -40 1 0 0 0 1 0 0 0 1 4213.dat
1 15 70 -136 -10 1 0 0 0 1 0 0 0 1 4214.dat
1 0 70 -32 -60 -1 0 0 0 1 0 0 0 -1 122c01.dat
1 0 70 -32 60 -1 0 0 0 1 0 0 0 -1 122c01.dat
1 0 70 -47 240 0 0 1 0 1 0 -1 0 0 3832.dat
1 0 60 -55 330 0 0 1 0 1 0 -1 0 0 4081a.dat
1 0 80 -55 330 0 0 -1 0 1 0 1 0 0 4081a.dat
1 36 100 -53 340 1 0 0 0 0 1 0 -1 0 3024.dat
1 36 40 -53 340 1 0 0 0 0 1 0 -1 0 3024.dat
1 0 70 -63 280 1 0 0 0 1 0 0 0 1 3787.dat
1 0 70 -39 280 1 0 0 0 1 0 0 0 1 3022.dat
1 14 50 -95 200 0 0 1 0 1 0 -1 0 0 4209a.dat
1 14 70 -71 100 0 0 1 0 1 0 -1 0 0 3795.dat
1 14 80 -95 160 0 0 -1 0 1 0 1 0 0 3660b.dat
1 14 60 -95 320 0 0 1 0 1 0 -1 0 0 3660b.dat
1 14 60 -95 280 0 0 1 0 1 0 -1 0 0 3660b.dat
1 14 60 -95 250 0 0 1 0 1 0 -1 0 0 3665a.dat
1 14 60 -95 50 0 0 1 0 1 0 -1 0 0 3665a.dat
1 14 60 -95 80 0 0 1 0 1 0 -1 0 0 3660b.dat
1 14 60 -95 120 0 0 1 0 1 0 -1 0 0 3660b.dat
1 14 80 -95 50 0 0 -1 0 1 0 1 0 0 3665a.dat
1 14 80 -95 80 0 0 -1 0 1 0 1 0 0 3660b.dat
1 14 80 -95 120 0 0 -1 0 1 0 1 0 0 3660b.dat
1 14 80 -95 280 0 0 -1 0 1 0 1 0 0 3660b.dat
1 14 80 -95 320 0 0 -1 0 1 0 1 0 0 3660b.dat
1 14 80 -95 200 0 0 -1 0 1 0 1 0 0 3660b.dat
1 14 80 -95 240 0 0 -1 0 1 0 1 0 0 3660b.dat
1 4 100 -103 120 0 0 -1 0 1 0 1 0 0 3460.dat
1 4 40 -103 120 0 0 -1 0 1 0 1 0 0 3460.dat
1 4 100 -103 260 0 0 -1 0 1 0 1 0 0 3666.dat
1 4 40 -103 260 0 0 -1 0 1 0 1 0 0 3666.dat
1 4 70 -103 330 1 0 0 0 1 0 0 0 1 3710.dat
1 4 70 -103 50 -1 0 0 0 1 0 0 0 -1 3023b.dat
1 15 70 -127 50 -1 0 0 0 1 0 0 0 -1 3010.dat
1 15 70 -127 200 1 0 0 0 1 0 0 0 1 3001.dat
1 15 100 -127 120 0 0 -1 0 1 0 1 0 0 3009.dat
1 15 40 -127 120 0 0 -1 0 1 0 1 0 0 3009.dat
1 15 100 -127 280 0 0 -1 0 1 0 1 0 0 3009.dat
1 15 40 -127 280 0 0 -1 0 1 0 1 0 0 3009.dat
1 15 70 -127 330 1 0 0 0 1 0 0 0 1 3004.dat
1 15 80 -151 80 0 0 -1 0 1 0 1 0 0 3037.dat
1 15 60 -151 80 0 0 1 0 1 0 -1 0 0 3037.dat
1 15 80 -151 160 0 0 -1 0 1 0 1 0 0 3037.dat
1 15 60 -151 160 0 0 1 0 1 0 -1 0 0 3037.dat
1 15 80 -151 300 0 0 -1 0 1 0 1 0 0 3037.dat
1 15 60 -151 300 0 0 1 0 1 0 -1 0 0 3037.dat
1 15 80 -151 230 0 0 -1 0 1 0 1 0 0 3038.dat
1 15 60 -151 230 0 0 1 0 1 0 -1 0 0 3038.dat
1 0 70 -31 280 -1 0 0 0 1 0 0 0 -1 122c01.dat
1 0 70 -159 260 0 0 1 0 1 0 -1 0 0 4032a.dat
1 0 70 -159 120 0 0 1 0 1 0 -1 0 0 4032a.dat
"""


def build():
    model = Assembly("Shell tanker - 76 pieces")
    axles = []
    for line in BODY.strip().splitlines():
        fields = line.split()
        part = fields[14].removesuffix(".dat")
        placed = model.add(
            part,
            color=int(fields[1]),
            pose=Pose(tuple(map(float, fields[5:14])), tuple(map(float, fields[2:5]))),
        )
        if part == "122c01":
            axles.append(placed)
    # Centre each tyre on the actual rim geometry of the complete wheel unit.
    # The legacy tyre's labelled fixed connector is axially offset by 3 LDU.
    for axle in axles:
        for side in (-1, 1):
            model.add("4084", pose=axle.pose @ move(side * 31, 6, 0) @ spin(UP, side * 90), color="black")
    return model


if __name__ == "__main__":
    from brickagent import check
    model = build()
    check(model)
    model.write("model.mpd")
