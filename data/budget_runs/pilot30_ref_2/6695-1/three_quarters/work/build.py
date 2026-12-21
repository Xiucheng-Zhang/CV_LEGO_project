"""76-piece Shell tanker using only parts and colours from the original set.

The full tank shell, stripe, cab, mudguards and six tyres are retained.
Small fittings and redundant backing plates are omitted. The trailer is
seated one LDU lower than the source to align its hitch and all three axles.
"""
from brickagent import Assembly, Pose, UP, move, spin

IDENTITY = (1, 0, 0, 0, 1, 0, 0, 0, 1)
ACROSS = (0, 0, 1, 0, 1, 0, -1, 0, 0)
BACK_ACROSS = (0, 0, -1, 0, 1, 0, 1, 0, 0)
REVERSED = (-1, 0, 0, 0, 1, 0, 0, 0, -1)
HEADLIGHT = (0, 0, 1, 1, 0, 0, 0, 1, 0)

# Part, LDraw colour, position in LDU, orientation.
LAYOUT = (
    # Tractor chassis and cab.
    ('3020', 0, (70, -40, -60), ACROSS),
    ('3020', 0, (70, -40, 40), ACROSS),
    ('3034', 0, (70, -48, -20), ACROSS),
    ('4211', 4, (70, -64, -60), IDENTITY),
    ('3787', 0, (70, -64, 60), IDENTITY),
    ('3710', 4, (70, -64, -90), IDENTITY),
    ('3023b', 4, (40, -64, -20), ACROSS),
    ('3023b', 4, (100, -64, -20), ACROSS),
    ('3680c01', 0, (70, -64, 60), IDENTITY),
    ('3023b', 0, (70, -80, -90), REVERSED),
    ('3023b', 0, (70, -72, -90), REVERSED),
    ('4070', 15, (40, -88, -90), IDENTITY),
    ('4070', 15, (100, -88, -90), IDENTITY),
    ('3010', 15, (70, -88, -10), IDENTITY),
    ('3024', 46, (40, -78, -104), HEADLIGHT),
    ('3024', 46, (100, -78, -104), HEADLIGHT),
    ('3822p60', 15, (100, -88, -70), IDENTITY),
    ('3821p60', 15, (40, -88, -70), IDENTITY),
    ('4175', 0, (70, -88, -90), IDENTITY),
    ('3823', 47, (70, -136, -70), IDENTITY),
    ('4213', 15, (70, -144, -40), IDENTITY),
    ('4214', 15, (70, -136, -10), IDENTITY),
    ('122c01', 0, (70, -32, -60), REVERSED),
    ('122c01', 0, (70, -32, 60), REVERSED),
    # Trailer chassis and yellow lower tank.
    ('3832', 0, (70, -48, 240), ACROSS),
    ('3787', 0, (70, -64, 280), IDENTITY),
    ('3022', 0, (70, -40, 280), IDENTITY),
    ('4209a', 14, (50, -96, 200), ACROSS),
    ('3795', 14, (70, -72, 100), ACROSS),
    ('3020', 14, (70, -72, 280), ACROSS),
    ('3023b', 14, (70, -72, 330), REVERSED),
    ('3010', 14, (80, -72, 200), ACROSS),
    ('3660b', 14, (80, -96, 160), BACK_ACROSS),
    ('3660b', 14, (60, -96, 320), ACROSS),
    ('3660b', 14, (60, -96, 280), ACROSS),
    ('3665a', 14, (60, -96, 250), ACROSS),
    ('3665a', 14, (60, -96, 50), ACROSS),
    ('3660b', 14, (60, -96, 80), ACROSS),
    ('3660b', 14, (60, -96, 120), ACROSS),
    ('3665a', 14, (80, -96, 50), BACK_ACROSS),
    ('3660b', 14, (80, -96, 80), BACK_ACROSS),
    ('3660b', 14, (80, -96, 120), BACK_ACROSS),
    ('3660b', 14, (80, -96, 280), BACK_ACROSS),
    ('3660b', 14, (80, -96, 320), BACK_ACROSS),
    ('3660b', 14, (80, -96, 200), BACK_ACROSS),
    ('3660b', 14, (80, -96, 240), BACK_ACROSS),
    # Continuous red belt, white tank walls and sloping roof.
    ('3460', 4, (100, -104, 120), BACK_ACROSS),
    ('3460', 4, (40, -104, 120), BACK_ACROSS),
    ('3666', 4, (100, -104, 260), BACK_ACROSS),
    ('3666', 4, (40, -104, 260), BACK_ACROSS),
    ('3710', 4, (70, -104, 330), IDENTITY),
    ('3023b', 4, (70, -104, 50), REVERSED),
    ('3010', 15, (70, -128, 50), REVERSED),
    ('3001', 15, (70, -128, 200), IDENTITY),
    ('3009', 15, (100, -128, 120), BACK_ACROSS),
    ('3009', 15, (40, -128, 120), BACK_ACROSS),
    ('3009', 15, (100, -128, 280), BACK_ACROSS),
    ('3009', 15, (40, -128, 280), BACK_ACROSS),
    ('3004', 15, (70, -128, 330), IDENTITY),
    ('3037', 15, (80, -152, 80), BACK_ACROSS),
    ('3037', 15, (60, -152, 80), ACROSS),
    ('3037', 15, (80, -152, 160), BACK_ACROSS),
    ('3037', 15, (60, -152, 160), ACROSS),
    ('3037', 15, (80, -152, 300), BACK_ACROSS),
    ('3037', 15, (60, -152, 300), ACROSS),
    ('3038', 15, (80, -152, 230), BACK_ACROSS),
    ('3038', 15, (60, -152, 230), ACROSS),
    # Rear axle and tank access caps.
    ('122c01', 0, (70, -32, 280), REVERSED),
    ('4032a', 0, (70, -160, 260), ACROSS),
    ('4032a', 0, (70, -160, 120), ACROSS),
)


def build():
    """Return one connected tanker assembly containing exactly 76 pieces."""
    model = Assembly("simplified_shell_tanker")
    for stem, color, xyz, rotation in LAYOUT:
        model.add(stem, color=color, pose=Pose(rotation, xyz))
        if stem == "122c01":
            # Mirror the offset treads, with equal seating on both wheel rims.
            for side in (-1, 1):
                model.add(
                    "4084",
                    color="black",
                    pose=move(xyz[0] + side * 30, xyz[1] + 6, xyz[2])
                    @ spin(UP, side * 90),
                )
    return model


if __name__ == "__main__":
    from brickagent import check, connections

    model = build()
    assert len(connections(model).components) == 1
    check(model)
    model.write("model.mpd")
