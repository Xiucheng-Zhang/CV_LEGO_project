"""A 100-piece version of the Canada Post tractor and box trailer.

The full cab, trailer walls, roof, rear shutters and striped rear panel retain
their original dimensions. A single drive axle replaces the tractor tandem;
the trailer keeps its tandem wheels. The simplified chassis omits the fuel
tanks, folding landing leg and redundant hidden plates.

Coordinates are LDraw units. All placements seat on the original stud grid.
"""

from brickagent import Assembly, Pose


# Color, position, orientation matrix, part.
# Two reclaimed round bricks replace the trailer's stacked plate supports.
# Each joins a wheel holder to the floor, spanning exactly three plates.
_PARTS = """
0 -50 0 70 0 0 -1 0 1 0 1 0 0 3034.dat
7 -50 -8 130 1 0 0 0 1 0 0 0 1 4600.dat
7 -50 -8 -70 1 0 0 0 1 0 0 0 1 4600.dat
0 -50 -8 -20 0 0 -1 0 1 0 1 0 0 3021.dat
0 -50 -16 130 0 0 -1 0 1 0 1 0 0 3020.dat
0 -50 -24 150 0 0 1 0 1 0 -1 0 0 3022.dat
0 -50 -16 -10 0 0 1 0 1 0 -1 0 0 3034.dat
0 -50 -24 -10 0 0 1 0 1 0 -1 0 0 3034.dat
7 -50 -32 150 0 0 1 0 1 0 -1 0 0 3680c01.dat
7 -80 -3 130 0 0 1 1 0 0 0 1 0 4624.dat
0 -80 -3 130 0 0 1 1 0 0 0 1 0 4084.dat
7 -80 -3 -70 0 0 1 1 0 0 0 1 0 4624.dat
0 -80 -3 -70 0 0 1 1 0 0 0 1 0 4084.dat
7 -20 -3 -70 0 0 -1 1 0 0 0 -1 0 4624.dat
0 -20 -3 -70 0 0 -1 1 0 0 0 -1 0 4084.dat
7 -20 -3 130 0 0 -1 1 0 0 0 -1 0 4624.dat
0 -20 -3 130 0 0 -1 1 0 0 0 -1 0 4084.dat
4 -50 -40 -70 -1 0 0 0 1 0 0 0 -1 3788.dat
4 -50 -32 10 0 0 -1 0 1 0 1 0 0 3032.dat
4 -50 -56 40 1 0 0 0 1 0 0 0 1 3010.dat
4 -50 -56 -40 1 0 0 0 1 0 0 0 1 3010.dat
4 -50 -56 -80 0 0 -1 0 1 0 1 0 0 3002.dat
4 -40 -32 -100 0 0 -1 0 1 0 1 0 0 4081a.dat
4 -60 -32 -100 0 0 1 0 1 0 -1 0 0 4081a.dat
0 -50 -24 -100 -1 0 0 0 1 0 0 0 -1 3023b.dat
4 -20 -56 -20 1 0 0 0 1 0 0 0 1 3822.dat
4 -80 -56 -20 1 0 0 0 1 0 0 0 1 3821.dat
1 -50 -64 40 1 0 0 0 1 0 0 0 1 3023b.dat
1 -80 -64 40 -1 0 0 0 1 0 0 0 -1 4085a.dat
1 -20 -64 40 -1 0 0 0 1 0 0 0 -1 4085a.dat
1 -80 -64 -30 0 0 1 0 1 0 -1 0 0 3023b.dat
1 -20 -64 -30 0 0 1 0 1 0 -1 0 0 3023b.dat
1 -50 -64 -60 0 0 1 0 1 0 -1 0 0 3021.dat
7 -50 -64 -100 1 0 0 0 1 0 0 0 1 4175.dat
0 -40 -16 -100 1 0 0 0 1 0 0 0 1 4070.dat
0 -80 -40 60 1 0 0 0 1 0 0 0 1 3957a.dat
0 -20 -40 60 1 0 0 0 1 0 0 0 1 3957a.dat
46 -20 -30 -110 1 0 0 0 0 -1 0 1 0 6141.dat
46 -80 -30 -110 1 0 0 0 0 -1 0 1 0 6141.dat
15 -50 -72 -90 1 0 0 0 1 0 0 0 1 3068b.dat
15 -50 -72 -60 1 0 0 0 1 0 0 0 1 3069b.dat
0 -50 -6 -114 1 0 0 0 0 -1 0 1 0 3710.dat
15 -50 -112 40 1 0 0 0 1 0 0 0 1 4214.dat
47 -50 -112 -20 1 0 0 0 1 0 0 0 1 3823.dat
15 -50 -120 10 1 0 0 0 1 0 0 0 1 4213.dat
46 -80 -128 -20 1 0 0 0 1 0 0 0 1 3024.dat
46 -20 -128 -20 1 0 0 0 1 0 0 0 1 3024.dat
15 -50 -40 250 0 0 -1 0 1 0 1 0 0 3029.dat
15 -80 -64 390 0 0 -1 0 1 0 1 0 0 3009.dat
15 -20 -64 390 0 0 -1 0 1 0 1 0 0 3009.dat
15 -20 -64 210 0 0 -1 0 1 0 1 0 0 3009.dat
15 -80 -64 210 0 0 -1 0 1 0 1 0 0 3009.dat
15 -20 -64 300 0 0 -1 0 1 0 1 0 0 3622.dat
15 -80 -64 300 0 0 -1 0 1 0 1 0 0 3622.dat
15 -50 -64 140 1 0 0 0 1 0 0 0 1 3010.dat
15 -50 -88 140 1 0 0 0 1 0 0 0 1 3004.dat
15 -80 -88 190 0 0 -1 0 1 0 1 0 0 3009.dat
15 -20 -88 190 0 0 -1 0 1 0 1 0 0 3009.dat
15 -20 -88 330 0 0 -1 0 1 0 1 0 0 3008.dat
15 -80 -88 330 0 0 -1 0 1 0 1 0 0 3008.dat
15 -20 -88 440 0 0 -1 0 1 0 1 0 0 3622.dat
15 -80 -88 440 0 0 -1 0 1 0 1 0 0 3622.dat
15 -20 -64 460 0 0 -1 0 1 0 1 0 0 3024.dat
15 -80 -64 460 0 0 -1 0 1 0 1 0 0 3024.dat
15 -50 -56 470 -1 0 0 0 1 0 0 0 -1 3001p0d.dat
15 -80 -112 390 0 0 -1 0 1 0 1 0 0 3008.dat
15 -20 -112 390 0 0 -1 0 1 0 1 0 0 3008.dat
15 -20 -112 230 0 0 -1 0 1 0 1 0 0 3008.dat
15 -80 -112 230 0 0 -1 0 1 0 1 0 0 3008.dat
15 -50 -112 140 -1 0 0 0 1 0 0 0 -1 3010.dat
15 -50 -128 480 -1 0 0 0 1 0 0 0 -1 3853.dat
15 -10 -128 492 0 0 1 0 1 0 -1 0 0 3856.dat
15 -90 -128 492 0 0 -1 0 1 0 1 0 0 3856.dat
36 -80 -136 480 0 0 -1 0 1 0 1 0 0 3024.dat
36 -20 -136 480 0 0 -1 0 1 0 1 0 0 3024.dat
15 -50 -136 480 1 0 0 0 1 0 0 0 1 3023b.dat
15 -80 -136 440 0 0 1 0 1 0 -1 0 0 3622.dat
15 -20 -136 440 0 0 1 0 1 0 -1 0 0 3622.dat
15 -20 -136 330 0 0 1 0 1 0 -1 0 0 3008.dat
15 -80 -136 330 0 0 1 0 1 0 -1 0 0 3008.dat
15 -20 -136 190 0 0 1 0 1 0 -1 0 0 3009.dat
15 -80 -136 190 0 0 1 0 1 0 -1 0 0 3009.dat
15 -50 -136 140 1 0 0 0 1 0 0 0 1 3004.dat
15 -50 -144 190 0 0 -1 0 1 0 1 0 0 3032.dat
15 -50 -144 370 0 0 -1 0 1 0 1 0 0 3029.dat
7 -50 -8 410 1 0 0 0 1 0 0 0 1 4600.dat
7 -50 -8 350 1 0 0 0 1 0 0 0 1 4600.dat
7 -20 -3 350 0 0 -1 0 1 0 1 0 0 4624.dat
0 -20 -3 350 0 0 -1 0 1 0 1 0 0 4084.dat
7 -20 -3 410 0 0 -1 0 1 0 1 0 0 4624.dat
0 -20 -3 410 0 0 -1 0 1 0 1 0 0 4084.dat
7 -80 -3 410 0 0 1 0 1 0 -1 0 0 4624.dat
0 -80 -3 410 0 0 1 0 1 0 -1 0 0 4084.dat
7 -80 -3 350 0 0 1 0 1 0 -1 0 0 4624.dat
0 -80 -3 350 0 0 1 0 1 0 -1 0 0 4084.dat
4 -20 -48 -70 0 0 -1 0 1 0 1 0 0 3069b.dat
4 -80 -48 -70 0 0 -1 0 1 0 1 0 0 3069b.dat
15 -50 -40 410 -1 0 0 0 1 0 0 0 -1 3031.dat
0 -40 -32 340 1 0 0 0 1 0 0 0 1 3062b.dat
0 -40 -32 400 1 0 0 0 1 0 0 0 1 3062b.dat
"""


def build():
    """Return one connected truck, using 100 parts from the original stock."""
    model = Assembly("Canada Post truck - 100 pieces")
    for row in _PARTS.splitlines():
        if not row.strip():
            continue
        fields = row.split()
        position = tuple(float(v) for v in fields[1:4])
        rotation = tuple(float(v) for v in fields[4:13])
        model.add(fields[13], color=int(fields[0]),
                  pose=Pose(rotation, position))
    return model


if __name__ == "__main__":
    from brickagent import check

    model = build()
    check(model)
    model.write("model.mpd")
