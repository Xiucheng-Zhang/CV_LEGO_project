"""87-piece helicopter, using only the original model's inventory.

The hollow fuselage retains the original glazing and sloped shell. Two long
bricks replace layered roof rails. Both full-length skids and the main rotor
span are retained. Stud bearings replace the unconnected vintage rotor mounts;
the small tail rotor is mounted horizontally.
"""
from brickagent import Assembly, ID, UP, move, spin

# Airframe placements in LDU: part, LDraw color, x, y, z, yaw about UP.
_AIRFRAME = """
3036      4    0    0    0    0
3004      4   20  -24   50    0
3004     47  -40  -24   50    0
3040a     7  -10  -24   50  180
3040a     7   50  -24   50  180
3660b     4   70  -24   40   90
3660b     4   70  -24  -40   90
3660b     4  -70  -24   40  -90
3660b     4  -70  -24    0  -90
3660b     4  -70  -24  -40  -90
3040a     7  -10  -24  -50    0
3040a     7   50  -24  -50    0
3004     47  -40  -24  -50    0
3004      4   20  -24  -50    0
3004     47  -90  -48   40  -90
3010     47  -90  -48  -20  -90
3004      7    0  -48   50    0
3004      7    0  -48  -50    0
3010      7   90  -48    0  -90
3010p04   7   60  -48  -50    0
3010p04   7   60  -48   50  180
3822      7  -70  -48  -50  -90
3821      7  -70  -48   50  -90
3010      4   20  -72   50    0
3039      4   70  -72   40   90
3039      4   70  -72  -40   90
3747a     4   90  -72    0   90
3010      4   20  -72  -50    0
3004      4  110  -96    0  -90
3010      4   60  -96   10    0
3010      4   60  -96  -10    0
3008      4  200  -96   10    0
3008      4  200  -96  -10    0
3039      4   50  -96   40   90
3039      4   50  -96  -40   90
3678a    47  -70  -96   40  -90
3678a    47  -70  -96    0  -90
3678a    47  -70  -96  -40  -90
3939     47  -30 -120    0  -90
3939     47  -10 -120    0   90
3023b     4  270  -72    0  -90
3666      4   50 -104    0  -90
3020      4  180 -104    0    0
3020      7  100 -104    0    0
3004      4   70 -128    0  -90
3298      4   90 -128    0   90
3747a     4   50 -128    0  -90
3023b     4  300  -72   10    0
3020      4  300  -72  -40  -90
3747a     4  310  -96    0   90
3004      4  290  -96    0  -90
3021      4  290 -104    0    0
3481      4  340 -104    0   90
3298      4  330 -128    0  -90
3003      4   20 -152    0    0
3298      4   50 -152    0   90
3665a     4  290  -64  -10  -90
"""


def build():
    model = Assembly("87-piece helicopter")
    for line in _AIRFRAME.strip().splitlines():
        stem, color, x, y, z, yaw = line.split()
        model.add(stem, color=int(color),
                  pose=move(float(x), float(y), float(z)) @ spin(UP, float(yaw)))

    # One full-height brick replaces four small pieces along each roof edge.
    for z in (-50, 50):
        model.add("3010", color="red", pose=move(0, -96, z))

    # Continuous skids need their rear plates to support the long tail's weight.
    for z in (-70, 70):
        for x in (-10, 50):
            model.add("3005", color="red", pose=move(x, 0, z))
        model.add("3008", color="red", pose=move(0, 24, z))
        model.add("3665a", color="red", pose=move(-90, 24, z) @ spin(UP, -90))
        model.add("3666", color="light grey", pose=move(-40, 48, z))
        model.add("3710", color="light grey", pose=move(60, 48, z))

    # Seat the rotor's central underside hole on a single conventional stud.
    cap = model.add("3024", color="red", pose=move(30, -160, 10))
    rotor = model.attach("3461", color="yellow", to=cap.stud[0],
                         by=("hole", 9), orient=spin(UP, 30))
    for sign in (-1, 1):
        for stem, color, x, y, z in (
            ("3666", "red", 70, -28, 0),
            ("3460", "red", 210, -28, 0),
            ("3023b", "light grey", 310, -28, 0),
            ("3020", "red", 290, -20, 10),
            ("3020", "red", 210, -20, 10),
            ("3795", "red", 110, -20, 10),
        ):
            model.add(stem, color=color,
                      pose=rotor.pose @ move(sign * x, y, sign * z))

    tail_top = model.add("3004", color="red",
                         pose=move(350, -128, 0) @ spin(UP, -90))
    model.attach("3461", color="yellow", to=tail_top.stud[0],
                 by=("hole", 9), orient=ID)
    return model


if __name__ == "__main__":
    from brickagent import check
    model = build()
    check(model)
    model.write("model.mpd")
