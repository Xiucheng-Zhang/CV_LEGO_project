"""55-piece redesign of the white, azure, and orange open-wheel racer.

Keeps the wheelbase, nose, side pods, steering wheel, engine scoop, and
rear wing. The side curves mount directly to the orange panels; the
engine uses a single sloped fairing in place of the detailed exhaust bank.
All placements are in native LDraw units.
"""
from brickagent import Assembly, Pose


R0 = (0, 0, 1, 0, 1, 0, -1, 0, 0)
R1 = (0, 0, -1, 0, 1, 0, 1, 0, 0)
R2 = (1, 0, 0, 0, 1, 0, 0, 0, 1)
R3 = (0, 0, 1, 0, -1, 0, 1, 0, 0)
R4 = (-1, 0, 0, 0, 1, 0, 0, 0, -1)
R5 = (0, 0, -1, -0.965885549343202, -0.258969313954337, 0, -0.258969313954337, 0.965885549343202, 0)
R6 = (1, 0, 0, 0, 0.258969313954337, 0.965885549343203, 0, -0.965885549343203, 0.258969313954337)
R7 = (0, -1, 0, 0, 0, 1, -1, 0, 0)
R8 = (0, 1, 0, 0, 0, -1, -1, 0, 0)
R9 = (0, -1, 0, -1, 0, 0, 0, 0, -1)
R10 = (0, 1, 0, 1, 0, 0, 0, 0, -1)
R11 = (0, -1, 0, 1, 0, 0, 0, 0, 1)
R12 = (0, 1, 0, -1, 0, 0, 0, 0, 1)
R13 = (0, 0, 1, 1, 0, 0, 0, 1, 0)
R14 = (0, 0, -1, -1, 0, 0, 0, 1, 0)
R15 = (-1, 0, 0, 0, 0, 1, 0, 1, 0)
R16 = (1, 0, 0, 0, 0, -1, 0, 1, 0)
R17 = (0, -1, 0, 0, 0, -1, 1, 0, 0)


def build():
    """Return one connected model, using only the original inventory."""
    model = Assembly("reduced racer")
    # Part, LDraw color, position, orientation.
    placements = [
        # Chassis, axle bearings, axles, and four wheel/tyre pairs.
        ('4282', 71, (0, 0, 0), R0),
        ('3700', 72, (10, -24, -80), R1),
        ('3700', 72, (-10, -24, -80), R1),
        ('3701', 72, (-10, -24, 140), R0),
        ('3701', 72, (10, -24, 140), R0),
        ('44294', 71, (0, -14, -80), R2),
        ('44294', 71, (0, -14, 160), R2),
        ('55982', 15, (60, -14, -80), R1),
        ('89201', 256, (60, -14, -80), R1),
        ('55982', 15, (-60, -14, -80), R0),
        ('89201', 256, (-60, -14, -80), R0),
        ('55982', 15, (-60, -14, 160), R3),
        ('89201', 256, (-60, -14, 160), R3),
        ('55982', 15, (60, -14, 160), R1),
        ('89201', 256, (60, -14, 160), R1),
        # Wide orange front wing and tapered white nose.
        ('3666', 191, (0, -8, -130), R2),
        ('43723', 191, (-30, -8, -160), R0),
        ('43722', 191, (30, -8, -160), R1),
        ('3004', 15, (0, -24, -110), R2),
        ('11215', 15, (0, -32, -50), R4),
        ('93589', 15, (0, -40, -120), R2),
        ('30350b', 15, (0, -40, -50), R2),
        ('24299', 321, (-40, -24, -140), R1),
        ('24307', 321, (40, -24, -140), R0),
        # Angled steering column and steering wheel.
        ('4697b', 71, (0, -38, -10), R5),
        ('30663', 0, (0, -41.882, 4.489), R6),
        # Side-pod brackets, orange panels, blue curves, and air intakes.
        ('99780', 15, (-10, -8, 20), R0),
        ('99780', 15, (10, -8, 20), R1),
        ('3795', 191, (32, -20, 60), R7),
        ('3795', 191, (-32, -20, 60), R8),
        ('61678', 321, (56, -10, 80), R9),
        ('61678', 321, (56, -30, 80), R9),
        ('61678', 321, (-56, -30, 80), R10),
        ('61678', 321, (-56, -10, 80), R10),
        ('2877', 15, (56, -20, 30), R9),
        ('2877', 15, (-56, -20, 30), R10),
        ('2432', 321, (64, -20, 10), R11),
        ('2432', 321, (-64, -20, 10), R12),
        # Rear chassis step, sloped engine fairing, and silver scoop.
        ('11215', 15, (0, -32, 90), R2),
        ('47759', 15, (0, -64, 90), R2),
        ('50943', 179, (0, -96, 100), R2),
        # Clip-supported rear wing, colored end plates, and round rear detail.
        ('3023b', 15, (0, -32, 150), R2),
        ('48336', 15, (0, -40, 150), R4),
        ('92280', 15, (-10, -48, 176), R13),
        ('99206', 15, (-30, -68, 176), R13),
        ('99206', 15, (30, -68, 176), R14),
        ('3710', 15, (0, -78, 168), R15),
        ('15068', 15, (0, -68, 176), R16),
        ('11477', 191, (-30, -68, 176), R16),
        ('11477', 191, (30, -68, 176), R16),
        ('24299', 321, (-48, -68, 172), R8),
        ('24307', 321, (48, -68, 172), R17),
        ('2654a', 15, (0, -68, 192), R13),
        # Cockpit floor and engine support plate.
        ('3020', 0, (0, -16, 20), R0),
        ('3022', 0, (0, -40, 100), R2),
    ]
    for stem, color, position, rotation in placements:
        model.add(stem, color=color, pose=Pose(t=position, rot=rotation))
    return model


if __name__ == "__main__":
    from brickagent import check

    model = build()
    check(model)
    model.write("model.mpd")
