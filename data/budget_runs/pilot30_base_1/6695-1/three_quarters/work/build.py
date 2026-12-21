"""76-piece Shell tanker: original tank silhouette and cab, simpler undercarriage.

The tank sides, red stripe, sloped roof, filler caps, printed doors, glazing,
headlamps and all six tyres are retained. Small accessories, the landing leg,
and redundant concealed supports are omitted. All parts use original stock.
"""

from brickagent import Assembly, ID, Pose, UP, move, spin

FLAT = ID
LENGTHWISE = Pose((0, 0, 1, 0, 1, 0, -1, 0, 0))
LENGTHWISE_BACK = Pose((0, 0, -1, 0, 1, 0, 1, 0, 0))
REVERSED = Pose((-1, 0, 0, 0, 1, 0, 0, 0, -1))
HEADLIGHT = Pose((0, 0, 1, 1, 0, 0, 0, 1, 0))

# Part, original LDraw colour, position in LDU, orientation.
# Trailer heights seat its coupling plate exactly on the tractor turntable.
_LAYOUT = (
    # Tractor chassis and cab.
    ('3020', 0, (70, -40, -60), LENGTHWISE),
    ('3020', 0, (70, -40, 40), LENGTHWISE),
    ('3034', 0, (70, -48, -20), LENGTHWISE),
    ('4211', 4, (70, -64, -60), FLAT),
    ('3787', 0, (70, -64, 60), FLAT),
    ('3710', 4, (70, -64, -90), FLAT),
    ('3829c01', 15, (70, -64, -70), FLAT),
    ('3023b', 4, (70, -64, -10), FLAT),
    ('3023b', 4, (40, -64, -20), LENGTHWISE),
    ('3023b', 4, (100, -64, -20), LENGTHWISE),
    ('3680c01', 0, (70, -64, 60), FLAT),
    ('3023b', 0, (70, -80, -90), REVERSED),
    ('3023b', 0, (70, -72, -90), REVERSED),
    ('4070', 15, (40, -88, -90), FLAT),
    ('4070', 15, (100, -88, -90), FLAT),
    ('3010', 15, (70, -88, -10), FLAT),
    ('3024', 46, (40, -78, -104), HEADLIGHT),
    ('3024', 46, (100, -78, -104), HEADLIGHT),
    ('3822p60', 15, (100, -88, -70), FLAT),
    ('3821p60', 15, (40, -88, -70), FLAT),
    ('4175', 0, (70, -88, -90), FLAT),
    ('3823', 47, (70, -136, -70), FLAT),
    ('4213', 15, (70, -144, -40), FLAT),
    ('4214', 15, (70, -136, -10), FLAT),
    ('122c01', 0, (70, -32, -60), REVERSED),
    ('122c01', 0, (70, -32, 60), REVERSED),
    # Trailer frame and yellow lower tank.
    ('3832', 0, (70, -48, 240), LENGTHWISE),
    ('3787', 0, (70, -64, 280), FLAT),
    ('3022', 0, (70, -40, 280), FLAT),
    ('4209a', 14, (50, -96, 200), LENGTHWISE),
    ('3795', 14, (70, -72, 100), LENGTHWISE),
    ('3010', 14, (80, -72, 200), LENGTHWISE),
    ('3660b', 14, (80, -96, 160), LENGTHWISE_BACK),
    ('3660b', 14, (60, -96, 320), LENGTHWISE),
    ('3660b', 14, (60, -96, 280), LENGTHWISE),
    ('3665a', 14, (60, -96, 250), LENGTHWISE),
    ('3665a', 14, (60, -96, 50), LENGTHWISE),
    ('3660b', 14, (60, -96, 80), LENGTHWISE),
    ('3660b', 14, (60, -96, 120), LENGTHWISE),
    ('3665a', 14, (80, -96, 50), LENGTHWISE_BACK),
    ('3660b', 14, (80, -96, 80), LENGTHWISE_BACK),
    ('3660b', 14, (80, -96, 120), LENGTHWISE_BACK),
    ('3660b', 14, (80, -96, 280), LENGTHWISE_BACK),
    ('3660b', 14, (80, -96, 320), LENGTHWISE_BACK),
    ('3660b', 14, (80, -96, 200), LENGTHWISE_BACK),
    ('3660b', 14, (80, -96, 240), LENGTHWISE_BACK),
    # Continuous red stripe and white tank shell.
    ('3460', 4, (100, -104, 120), LENGTHWISE_BACK),
    ('3460', 4, (40, -104, 120), LENGTHWISE_BACK),
    ('3666', 4, (100, -104, 260), LENGTHWISE_BACK),
    ('3666', 4, (40, -104, 260), LENGTHWISE_BACK),
    ('3710', 4, (70, -104, 330), FLAT),
    ('3023b', 4, (70, -104, 50), REVERSED),
    ('3010', 15, (70, -128, 50), REVERSED),
    ('3001', 15, (70, -128, 200), FLAT),
    ('3009', 15, (100, -128, 120), LENGTHWISE_BACK),
    ('3009', 15, (40, -128, 120), LENGTHWISE_BACK),
    ('3009', 15, (100, -128, 280), LENGTHWISE_BACK),
    ('3009', 15, (40, -128, 280), LENGTHWISE_BACK),
    ('3004', 15, (70, -128, 330), FLAT),
    ('3037', 15, (80, -152, 80), LENGTHWISE_BACK),
    ('3037', 15, (60, -152, 80), LENGTHWISE),
    ('3037', 15, (80, -152, 160), LENGTHWISE_BACK),
    ('3037', 15, (60, -152, 160), LENGTHWISE),
    ('3037', 15, (80, -152, 300), LENGTHWISE_BACK),
    ('3037', 15, (60, -152, 300), LENGTHWISE),
    ('3038', 15, (80, -152, 230), LENGTHWISE_BACK),
    ('3038', 15, (60, -152, 230), LENGTHWISE),
    # Trailer axle and two filler caps.
    ('122c01', 0, (70, -32, 280), REVERSED),
    ('4032a', 0, (70, -160, 260), LENGTHWISE),
    ('4032a', 0, (70, -160, 120), LENGTHWISE),
)


def build():
    """Return one connected tanker, using 76 pieces from the supplied inventory."""
    model = Assembly("Shell tanker - 76 pieces")
    axles = []
    for stem, colour, position, orientation in _LAYOUT:
        occurrence = model.add(stem, color=colour,
                               pose=move(*position) @ orientation)
        if stem == "122c01":
            axles.append(occurrence)

    for axle in axles:
        # The wheel's groove and tyre's inner ridge are both at their local
        # centres. Seat those surfaces together; the tyre's fixed connector
        # label is displaced 3 LDU from its actual geometric seating plane.
        for side in (-1, 1):
            model.add("4084", color="black",
                      pose=axle.pose @ move(side * 31, 6, 0)
                      @ spin(UP, side * 90))
    return model


if __name__ == "__main__":
    from brickagent import check

    tanker = build()
    check(tanker)
    tanker.write("model.mpd")
