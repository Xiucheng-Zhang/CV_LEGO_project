"""A 76-piece Shell tanker using only the original inventory.

Preserves the complete tank shell, coloured stripe, cab and three axles.
Small accessories and redundant plates are omitted to save 25 pieces.
All coordinates are native LDraw units; -Y points upward.
"""
from brickagent import Assembly, Pose, UP, move, spin

I = (1, 0, 0, 0, 1, 0, 0, 0, 1)
R = (0, 0, 1, 0, 1, 0, -1, 0, 0)
B = (-1, 0, 0, 0, 1, 0, 0, 0, -1)
L = (0, 0, -1, 0, 1, 0, 1, 0, 0)
F = (0, 0, 1, 1, 0, 0, 0, 1, 0)

# Part, LDraw colour, position, orientation.
_LAYOUT = (
    # Tractor chassis and cab.
    ("3020", 0, (0, -40, -60), R),
    ("3020", 0, (0, -40, 40), R),
    ("3034", 0, (0, -48, -20), R),
    ("4211", 4, (0, -64, -60), I),
    ("3787", 0, (0, -64, 60), I),
    ("3710", 4, (0, -64, -90), I),
    ("3023b", 4, (0, -64, -10), I),
    ("3023b", 4, (-30, -64, -20), R),
    ("3023b", 4, (30, -64, -20), R),
    ("3680c01", 0, (0, -64, 60), I),
    ("3023b", 0, (0, -72, -90), B),
    ("4070", 15, (-30, -88, -90), I),
    ("4070", 15, (30, -88, -90), I),
    ("3010", 15, (0, -88, -10), I),
    ("3024", 46, (-30, -78, -104), F),
    ("3024", 46, (30, -78, -104), F),
    ("3822p60", 15, (30, -88, -70), I),
    ("3821p60", 15, (-30, -88, -70), I),
    ("4175", 0, (0, -80, -90), I),
    ("3823", 47, (0, -136, -70), I),
    ("4213", 15, (0, -144, -40), I),
    ("4214", 15, (0, -136, -10), I),
    ("122c01", 0, (0, -32, -60), B),
    ("122c01", 0, (0, -32, 60), B),
    # Trailer chassis, lower tank and hose housing.
    ("3832", 0, (0, -48, 240), R),
    ("3787", 0, (0, -64, 280), I),
    ("3022", 0, (0, -64, 280), I),
    ("3022", 0, (0, -40, 280), I),
    ("4209a", 14, (-20, -96, 200), R),
    ("3795", 14, (0, -72, 100), R),
    ("3020", 14, (0, -72, 280), R),
    ("3010", 14, (10, -72, 200), R),
    ("3660b", 14, (10, -96, 160), L),
    ("3660b", 14, (-10, -96, 320), R),
    ("3660b", 14, (-10, -96, 280), R),
    ("3665a", 14, (-10, -96, 250), R),
    ("3665a", 14, (-10, -96, 50), R),
    ("3660b", 14, (-10, -96, 80), R),
    ("3660b", 14, (-10, -96, 120), R),
    ("3665a", 14, (10, -96, 50), L),
    ("3660b", 14, (10, -96, 80), L),
    ("3660b", 14, (10, -96, 120), L),
    ("3660b", 14, (10, -96, 280), L),
    ("3660b", 14, (10, -96, 320), L),
    ("3660b", 14, (10, -96, 200), L),
    ("3660b", 14, (10, -96, 240), L),
    # Continuous red belt and white tank shell.
    ("3460", 4, (30, -104, 120), L),
    ("3460", 4, (-30, -104, 120), L),
    ("3666", 4, (30, -104, 260), L),
    ("3666", 4, (-30, -104, 260), L),
    ("3710", 4, (0, -104, 330), I),
    ("3023b", 4, (0, -104, 50), B),
    ("3010", 15, (0, -128, 50), B),
    ("3001", 15, (0, -128, 200), I),
    ("3009", 15, (30, -128, 120), L),
    ("3009", 15, (-30, -128, 120), L),
    ("3009", 15, (30, -128, 280), L),
    ("3009", 15, (-30, -128, 280), L),
    ("3004", 15, (0, -128, 330), I),
    ("3037", 15, (10, -152, 80), L),
    ("3037", 15, (-10, -152, 80), R),
    ("3037", 15, (10, -152, 160), L),
    ("3037", 15, (-10, -152, 160), R),
    ("3037", 15, (10, -152, 300), L),
    ("3037", 15, (-10, -152, 300), R),
    ("3038", 15, (10, -152, 230), L),
    ("3038", 15, (-10, -152, 230), R),
    # Rear axle and filler caps.
    ("122c01", 0, (0, -32, 280), B),
    ("4032a", 0, (0, -160, 260), R),
    ("4032a", 0, (0, -160, 120), R),
)


def build():
    model = Assembly("Shell tanker - 76 pieces")
    axles = []
    for stem, colour, position, rotation in _LAYOUT:
        part = model.add(stem, color=colour, pose=Pose(rotation, position))
        if stem == "122c01":
            axles.append(part)

    # Opposed tyre orientations put the offset treads symmetrically on
    # the wheel units, clearing the cab floor and rear mudguards.
    for axle in axles:
        for side in (-1, 1):
            model.add(
                "4084",
                color="black",
                pose=axle.pose @ move(side * 30, 6, 0) @ spin(UP, side * 90),
            )
    return model


if __name__ == "__main__":
    from brickagent import check, connections

    model = build()
    check(model)
    assert len(connections(model).components) == 1
    model.write("model.mpd")
