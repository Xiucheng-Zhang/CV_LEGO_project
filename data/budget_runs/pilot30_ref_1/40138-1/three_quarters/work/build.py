"""A 157-piece Christmas train made entirely from the supplied inventory.

Three articulated cars retain the original roofline, glazing, boiler and wheels.
Redundant trim layers are omitted and the loose sweets are rebuilt as attached
cargo. All local dimensions below are LDraw units (20 per stud, 8 per plate).
"""
from brickagent import Assembly, Pose, ID, UP, spin, check, connections, parts

# Signed axis permutations for the parts' native orientations.
_ORIENTATIONS = (
    (0, 0, 1, 0, 1, 0, -1, 0, 0),
    (-1, 0, 0, 0, 1, 0, 0, 0, -1),
    (1, 0, 0, 0, 1, 0, 0, 0, 1),
    (0, 0, -1, 0, 1, 0, 1, 0, 0),
    (0, 0, 1, 1, 0, 0, 0, 1, 0),
    (-1, 0, 0, 0, 0, 1, 0, 1, 0),
    (0, 0, 1, -1, 0, 0, 0, -1, 0),
    (1, 0, 0, 0, 0, -1, 0, 1, 0),
    (0, 0, -1, -1, 0, 0, 0, 1, 0),
)

# part, LDraw color, x, y, z, orientation index
_ENGINE = """\
3795 15 0 0 0 0
2431 288 -10 -24 -20 3
2431 288 10 -24 -20 3
3021 15 0 -16 -10 3
60212 4 0 0 -40 1
60212 4 0 0 20 1
60212 4 0 0 60 1
4600 0 0 16 -40 1
4600 0 0 16 20 1
4600 0 0 16 60 1
63082 0 0 -8 60 1
3023b 288 0 -8 30 2
48336 297 30 -8 40 3
48336 297 -30 -8 40 0
3031 4 0 -8 -20 0
3710 4 0 -16 30 1
3020 4 0 -16 60 1
15712 4 30 -16 -30 1
15712 4 -30 -16 -30 1
93274 4 0 -16 -50 2
98138 47 -30 -6 -72 4
98138 47 30 -6 -72 4
3022 0 0 4 -72 4
61409b 0 -10 4 -72 5
61409b 0 10 4 -72 5
3021 15 0 -24 50 3
6141 15 30 -24 70 3
6141 4 30 -32 70 3
6141 297 30 -40 70 2
3062b 15 30 -64 70 2
6141 15 -30 -24 70 3
6141 4 -30 -32 70 3
6141 297 -30 -40 70 2
3062b 15 -30 -64 70 2
60592c01 4 30 -64 40 3
60592c01 4 -30 -64 40 0
30374 297 30 -22 20 6
30374 297 -30 -22 20 6
99207 0 0 -32 30 2
6143 4 0 -44 -8 7
6143 4 0 -44 -32 7
99780 4 0 -54 -40 5
3023b 4 0 -34 -40 5
4032a 288 0 -44 -48 5
18674 15 0 -44 -56 5
4740 297 0 -44 -64 8
98138 47 0 -44 -72 4
3031 4 0 -72 40 0
88930 288 -20 -72 40 0
88930 288 20 -72 40 3
15573 4 0 -76 -42 2
3062b 4 0 -100 -42 2
93595 0 -37 21 60 0
93595 0 -37 21 20 0
93595 0 -37 21 -40 0
93595 0 37 21 60 3
93595 0 37 21 20 3
93595 0 37 21 -40 3
"""

# part, LDraw color, x, y, z, orientation index
_TENDER = """\
3795 15 0 0 0 0
3788 4 0 0 -40 2
3788 4 0 0 40 2
63082 0 0 -8 40 1
3710 4 -30 -8 0 3
3710 4 30 -8 0 3
3184 0 0 -8 -50 2
3666 4 -30 -16 0 3
3666 4 30 -16 0 3
3023b 4 0 -16 -50 1
3023b 4 0 -16 50 1
6141 15 30 -24 50 1
6141 15 30 -24 -50 1
6141 15 -30 -24 50 1
6141 15 -30 -24 -50 1
4865b 4 0 -40 -50 1
4865b 4 0 -40 50 2
6191 288 30 -48 0 3
6191 288 -30 -48 0 0
6141 297 30 -32 -50 1
6141 297 -30 -32 -50 1
6141 297 -30 -32 50 1
6141 297 30 -32 50 1
4600 0 0 16 40 1
4600 0 0 16 -40 1
93595 0 -37 21 40 0
93595 0 -37 21 -40 0
93595 0 37 21 40 3
93595 0 37 21 -40 3
"""

# part, LDraw color, x, y, z, orientation index
_COACH = """\
3034 15 0 0 0 0
60212 4 0 0 -40 2
60212 4 0 0 40 2
3023b 4 30 0 0 0
3023b 4 -30 0 0 0
3023b 4 0 -8 -50 1
3666 4 -30 -8 0 3
3666 4 30 -8 0 3
3184 0 0 -8 -70 2
3023b 4 0 -16 -70 1
3023b 4 0 -16 70 1
3460 4 -30 -16 0 3
3460 4 30 -16 0 3
3633 297 0 -40 70 1
3633 297 0 -40 -70 2
3004 288 0 -32 -50 2
3004 288 0 -32 50 2
6141 15 30 -24 -50 1
6141 4 30 -32 -50 1
6141 297 30 -40 -50 1
6141 15 30 -24 50 1
6141 4 30 -32 50 1
6141 297 30 -40 50 1
6141 15 -30 -24 50 1
6141 4 -30 -32 50 1
6141 297 -30 -40 50 1
6141 15 -30 -24 -50 1
6141 4 -30 -32 -50 1
6141 297 -30 -40 -50 1
3062b 15 -30 -64 -50 1
3062b 15 -30 -64 50 1
3062b 15 30 -64 50 1
3062b 15 30 -64 -50 1
3065 47 0 -56 -50 1
3065 47 0 -56 50 1
3023b 288 0 -64 -50 1
3023b 288 0 -64 50 1
60592c01 4 30 -64 -20 3
60592c01 4 30 -64 20 3
60592c01 4 -30 -64 20 0
60592c01 4 -30 -64 -20 0
3795 4 20 -72 0 0
3795 4 -20 -72 0 0
3020 4 0 -80 0 1
4600 0 0 16 40 1
4600 0 0 16 -40 1
93595 0 37 21 40 3
93595 0 37 21 -40 3
93595 0 -37 21 -40 0
93595 0 -37 21 40 0
15068 288 -20 -72 40 0
15068 288 -20 -72 -40 0
15068 288 20 -72 -40 3
15068 288 20 -72 40 3
3023b 47 -30 -88 0 3
3023b 47 30 -88 0 3
3003 4 0 -104 0 3
3023b 47 -30 -96 0 3
3023b 47 30 -96 0 3
15068 288 20 -96 0 3
15068 288 -20 -96 0 0
"""

def _car(name, layout):
    car = Assembly(name)
    placed = []
    for row in layout.splitlines():
        stem, color, x, y, z, orientation = row.split()
        pose = Pose(_ORIENTATIONS[int(orientation)], (float(x), float(y), float(z)))
        placed.append(car.add(stem, pose=pose, color=int(color)))
    return car, placed


def build():
    engine, e = _car("locomotive", _ENGINE)
    tender, t = _car("candy wagon", _TENDER)
    coach, c = _car("passenger coach", _COACH)

    # A striped candy cane seated on the wagon's floor.
    tip = t[0].stud.near((-10, 0, 10))
    for color in ("white", "red", "green", "white"):
        bead = tender.attach("6141", to=tip, by=("tube", 0), orient=ID, color=color)
        tip = bead.stud[0]
    tender.attach("6091", to=tip, by=("hole", 1), orient=ID, color="red")

    # The hollow lavender stud holds the lollipop's shaft upright.
    foot = tender.attach("33291", to=t[0].stud.near((10, 0, -10)),
                         by=("tube", 0), orient=spin(UP, 45), color="lavender")
    sign = tender.attach("3900", to=foot.open[0], by=("post", 0),
                         orient=spin(UP, 90) @ spin((1, 0, 0), 90), color="white")
    tender.attach("98138p0d", to=sign.open[0], by=("tube", 0), color="white")
    tender.attach("15470", to=t[22].stud[0], by=("tube", 0),
                  orient=ID, color="bright pink")

    # Exact ball-joint seating preserves the gentle bend between cars.
    train = Assembly("Christmas train - 157 pieces")
    locomotive = train.add(engine)
    wagon = train.attach(tender, to=locomotive.connector(e[10].ball[0]),
                         by=t[6].ball[0], orient=spin(UP, -15))
    train.attach(coach, to=wagon.connector(t[3].ball[0]),
                 by=c[8].ball[0], orient=spin(UP, -30))
    return train


if __name__ == "__main__":
    model = build()
    assert len(parts(model)) <= 157
    assert len(connections(model).components) == 1
    check(model)
    model.write("model.mpd")
