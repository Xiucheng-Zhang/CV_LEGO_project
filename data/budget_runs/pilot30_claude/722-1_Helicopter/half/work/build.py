"""Reduced helicopter: the original's visible shell kept at its original placements,
interior bracing dropped, and both rotors actually attached."""

from brickagent import Assembly, Pose, UP, check, move, spin

# Rotations used by the original (row-major 3x3).
I = (1, 0, 0, 0, 1, 0, 0, 0, 1)
RY180 = (-1, 0, 0, 0, 1, 0, 0, 0, -1)
RA = (0, 0, 1, 0, 1, 0, -1, 0, 0)    # quarter turn one way
RB = (0, 0, -1, 0, 1, 0, 1, 0, 0)    # quarter turn the other way

GREY, RED, CLEAR = "light grey", "red", "trans clear"

# (stem, color, position, rotation) taken from the original model.
BODY = [
    # base plate
    ("3036", RED, (0, 0, 0), I),
    # lower walls (on the base plate)
    ("3660b", RED, (-70, -24, 40), RA),
    ("3660b", RED, (-70, -24, 0), RA),
    ("3660b", RED, (-70, -24, -40), RA),
    ("3004", CLEAR, (-40, -24, 50), I),
    ("3004", CLEAR, (-40, -24, -50), I),
    ("3040a", GREY, (-10, -24, 50), RY180),
    ("3040a", GREY, (50, -24, 50), RY180),
    ("3040a", GREY, (-10, -24, -50), I),
    ("3040a", GREY, (50, -24, -50), I),
    ("3660b", RED, (70, -24, 40), RB),
    ("3660b", RED, (70, -24, -40), RB),
    # second course
    ("3004", CLEAR, (-90, -48, 40), RA),
    ("3010", CLEAR, (-90, -48, -20), RA),
    ("3821", GREY, (-70, -48, 50), RA),
    ("3004", GREY, (0, -48, 50), I),
    ("3822", GREY, (-70, -48, -50), RA),
    ("3004", GREY, (0, -48, -50), I),
    ("3010p04", GREY, (60, -48, -50), I),
    ("3010p04", GREY, (60, -48, 50), RY180),
    ("3010", GREY, (90, -48, 0), RA),
    # third course
    ("3010", RED, (20, -72, 50), I),
    ("3010", RED, (20, -72, -50), I),
    ("3039", RED, (70, -72, 40), RB),
    ("3039", RED, (70, -72, -40), RB),
    ("3747a", RED, (90, -72, 0), RB),
    # nose glass and upper sides
    ("3678a", CLEAR, (-70, -96, 40), RA),
    ("3678a", CLEAR, (-70, -96, 0), RA),
    ("3678a", CLEAR, (-70, -96, -40), RA),
    ("3004", RED, (20, -96, 50), I),
    ("3004", RED, (20, -96, -50), I),
    ("3039", RED, (50, -96, 40), RB),
    ("3039", RED, (50, -96, -40), RB),
    # canopy
    ("3939", CLEAR, (-30, -120, 0), RA),
    ("3939", CLEAR, (-10, -120, 0), RB),
    # roof plate joining the rotor housing to the tail boom
    ("3020", GREY, (80, -104, 0), I),
    # rotor housing
    ("3747a", RED, (50, -128, 0), RA),
    ("3003", RED, (20, -152, 0), I),
    # tail boom (one stud shorter than the original), resting on the rear inverted slope
    ("3008", RED, (180, -96, 10), I),
    ("3008", RED, (180, -96, -10), I),
    # tail end
    ("3747a", RED, (270, -96, 0), RB),
    ("3298", RED, (290, -120, 0), RA),
    # skids
    ("3005", RED, (-10, 0, 70), I),
    ("3005", RED, (50, 0, 70), I),
    ("3008", RED, (0, 24, 70), I),
    ("3005", RED, (-10, 0, -70), I),
    ("3005", RED, (50, 0, -70), I),
    ("3008", RED, (0, 24, -70), I),
]

# Main rotor, in the original's coordinates (rotated 30 degrees about the mast).
MAIN_PROP = (30, -160, 0)
BLADES = [
    ("3666", RED, (-30.62175, -188, -35)),
    ("3666", RED, (90.62175, -188, 35)),
    ("3460", RED, (-151.86525, -188, -105)),
    ("3460", RED, (211.86525, -188, 105)),
    ("3795", RED, (-60.26275, -180, -63.66025)),
    ("3795", RED, (120.26275, -180, 63.66025)),
    ("3020", RED, (-216.14725, -180, -153.66025)),
    ("3020", RED, (276.14725, -180, 153.66025)),
]


def build():
    model = Assembly("helicopter")
    placed = {}
    for k, (stem, col, pos, rot) in enumerate(BODY):
        placed[k] = model.add(stem, pose=Pose(rot, pos), color=col)

    # Main rotor: propeller hub seated on a stud of the 2x2 mast brick.
    mast = next(p for k, p in placed.items() if BODY[k][0] == "3003")
    stud = mast.stud.near((30, -152, 10))
    prop = model.attach("3461", to=stud, by=("hole", 9), orient=spin(UP, 30), color="yellow")
    hub = prop.hole[9].at
    orig_hub = (MAIN_PROP[0], MAIN_PROP[1] - 4, MAIN_PROP[2])
    d = tuple(h - o for h, o in zip(hub, orig_hub))
    for stem, col, (x, y, z) in BLADES:
        model.add(stem, pose=move(x + d[0], y + d[1], z + d[2]) @ spin(UP, 30), color=col)

    # Tail rotor: propeller hub seated on the top stud of the tail fin.
    fin = next(p for k, p in placed.items() if BODY[k][0] == "3298")
    model.attach("3461", to=fin.stud.near((290, -120, 10)), by=("hole", 9), orient=spin(UP, 45), color="yellow")
    return model


if __name__ == "__main__":
    m = build()
    check(m)
