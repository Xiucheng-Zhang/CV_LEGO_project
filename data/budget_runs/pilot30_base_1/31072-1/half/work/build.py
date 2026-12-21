from brickagent import Assembly, Pose, ID


# Chassis, nose, steering, wheels, and rear wing retain original geometry.
CORE = """
1 191 0 -8 -130 1 0 0 0 1 0 0 0 1 3666.dat
1 71 0 0 0 0 0 1 0 1 0 -1 0 0 4282.dat
1 191 -30 -8 -160 0 0 1 0 1 0 -1 0 0 43723.dat
1 191 30 -8 -160 0 0 -1 0 1 0 1 0 0 43722.dat
1 15 0 -24 -110 1 0 0 0 1 0 0 0 1 3004.dat
1 72 10 -24 -80 0 0 -1 0 1 0 1 0 0 3700.dat
1 72 -10 -24 -80 0 0 -1 0 1 0 1 0 0 3700.dat
1 15 0 -32 -50 -1 0 0 0 1 0 0 0 -1 11215.dat
1 72 -10 -24 140 0 0 1 0 1 0 -1 0 0 3701.dat
1 72 10 -24 140 0 0 1 0 1 0 -1 0 0 3701.dat
1 15 0 -32 90 1 0 0 0 1 0 0 0 1 11215.dat
1 15 0 0 170 1 0 0 0 1 0 0 0 1 3023b.dat
1 71 0 -14 -80 1 0 0 0 1 0 0 0 1 44294.dat
1 71 0 -14 160 1 0 0 0 1 0 0 0 1 44294.dat
1 15 0 -40 -120 1 0 0 0 1 0 0 0 1 93589.dat
1 15 0 -40 -50 1 0 0 0 1 0 0 0 1 30350b.dat
1 71 0 -38 -10 0 0 -1 -0.965885549343202 -0.258969313954337 0 -0.258969313954337 0.965885549343202 0 4697b.dat
1 0 0 -41.881999999999998 4.489 1 0 0 0 0.258969313954337 0.965885549343203 0 -0.965885549343203 0.258969313954337 30663.dat
1 15 50 -16 -140 0 0 -1 0 1 0 1 0 0 99780.dat
1 321 64 -18 -140 0 -1 0 0 0 1 -1 0 0 85984.dat
1 15 -50 -16 -140 0 0 1 0 1 0 -1 0 0 99780.dat
1 321 -64 -18 -140 0 1 0 0 0 1 1 0 0 85984.dat
1 321 -40 -24 -140 0 0 -1 0 1 0 1 0 0 24299.dat
1 321 40 -24 -140 0 0 1 0 1 0 -1 0 0 24307.dat
1 15 60 -14 -80 0 0 -1 0 1 0 1 0 0 55982.dat
1 256 60 -14 -80 0 0 -1 0 1 0 1 0 0 89201.dat
1 15 -60 -14 -80 0 0 1 0 1 0 -1 0 0 55982.dat
1 256 -60 -14 -80 0 0 1 0 1 0 -1 0 0 89201.dat
1 15 -60 -14 160 0 0 1 0 -1 0 1 0 0 55982.dat
1 256 -60 -14 160 0 0 1 0 -1 0 1 0 0 89201.dat
1 15 60 -14 160 0 0 -1 0 1 0 1 0 0 55982.dat
1 256 60 -14 160 0 0 -1 0 1 0 1 0 0 89201.dat
1 15 0 -32 150 1 0 0 0 1 0 0 0 1 3023b.dat
1 15 0 -40 150 -1 0 0 0 1 0 0 0 -1 48336.dat
1 15 -30 -68 176 0 0 1 1 0 0 0 1 0 99206.dat
1 15 30 -68 176 0 0 -1 -1 0 0 0 1 0 99206.dat
1 15 -10 -48 176 0 0 1 1 0 0 0 1 0 92280.dat
1 15 10 -48 176 0 0 1 1 0 0 0 1 0 92280.dat
1 15 0 -78 168 -1 0 0 0 0 1 0 1 0 3710.dat
1 15 0 -68 176 1 0 0 0 0 -1 0 1 0 15068.dat
1 191 -30 -68 176 1 0 0 0 0 -1 0 1 0 11477.dat
1 191 30 -68 176 1 0 0 0 0 -1 0 1 0 11477.dat
1 321 -48 -68 172 0 1 0 0 0 -1 -1 0 0 24299.dat
1 321 48 -68 172 0 -1 0 0 0 -1 1 0 0 24307.dat
"""


def build():
    model = Assembly("Extreme Engines simplified")
    core = []
    for line in CORE.strip().splitlines():
        p = line.split()
        core.append(model.add(p[14][:-4], color=int(p[1]),
                  pose=Pose(tuple(map(float, p[5:14])), tuple(map(float, p[2:5])))))

    # Two brackets replace the original layered side-panel supports.
    rear = core[10]
    brackets = []
    for side in (-1, 1):
        r = Pose((0, 0, -side, 0, 1, 0, side, 0, 0))
        bracket = model.attach(
            "44728", color="black", orient=r, by=("hole", 0),
            to=rear.stud.near((side * 10, -32, 100 - side * 10)))
        brackets.append(bracket)
        panel_rotation = Pose((0, -side, 0, 0, 0, side, -1, 0, 0))
        panel = model.attach(
            "3795", color="bright light orange", orient=panel_rotation,
            by=("hole", 0),
            to=bracket.open.near((side * 24, -20 - side * 10, 110)))
        curve_rotation = Pose((0, -side, 0, -side, 0, 0, 0, 0, -1))
        for y in (-30, -10):
            model.attach("61678", color="dark azure", orient=curve_rotation,
                         by=("hole", 2), to=panel.stud.near((side * 32, y, 110)))

    # Silver scoop above the brackets; white cockpit backrest in front.
    engine_base = model.attach(
        "3022", color="black", orient=ID, by=("hole", 0),
        to=brackets[0].stud.near((-10, -40, 90)))
    model.attach("50943", color="pearl silver", orient=ID,
                 by=("hole", 0), to=engine_base.stud[0])
    model.attach("3004", color="white", orient=ID, by=("hole", 0),
                 to=rear.stud.near((-10, -8, 70)))
    return model


if __name__ == "__main__":
    from brickagent import check
    check(build())
