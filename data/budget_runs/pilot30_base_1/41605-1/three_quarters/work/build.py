"""79-piece Thanos redesign using only the original inventory.

The exterior head panels and all printed details retain their original poses.
The head is hollow, the fist uses one fewer plate layer, and a single long
plate replaces the small lower belt supports. The feet use front stud columns.
All coordinates are native LDraw units; -Y is up.
"""
from brickagent import Assembly, Pose


# Shared, proper rotation matrices for the body panels and hinged hands.
R0 = (1, 0, 0, 0, 1, 0, 0, 0, 1)
R1 = (0, 0, 1, 0, 1, 0, -1, 0, 0)
R2 = (-1, 0, 0, 0, 1, 0, 0, 0, -1)
R3 = (0, 0, -1, 0, 1, 0, 1, 0, 0)
R4 = (0, 1, 0, 0, 0, 1, 1, 0, 0)
R5 = (0, -1, 0, 0, 0, 1, -1, 0, 0)
R6 = (0, 0, 1, 1, 0, 0, 0, 1, 0)
R7 = (1, 0, 0, 0, 0, -1, 0, 1, 0)
R8 = (0, 1, 0, 0, 0, -1, -1, 0, 0)
R9 = (0, 1, 0, -1, 0, 0, 0, 0, 1)
R10 = (0, 1, 0, 1, 0, 0, 0, 0, -1)
R11 = (0, 0.866026552831468, 0.499998009786883, 0, -0.499998009786883, 0.866026552831468, 1, 0, 0)
R12 = (0.499998009786883, 0.866026552831468, 0, 0.866026552831468, -0.499998009786883, 0, 0, 0, -1)
R13 = (0, -1, 0, 1, 0, 0, 0, 0, 1)
R14 = (0, -1, 0, -1, 0, 0, 0, 0, -1)
R15 = (0, -1, 0, 0, 0, -1, 1, 0, 0)
R16 = (0, -0.866026552831468, -0.499998009786883, 0, -0.499998009786883, 0.866026552831468, -1, 0, 0)
R17 = (-0.499998009786883, -0.866026552831468, 0, 0.866026552831468, -0.499998009786883, 0, 0, 0, 1)
R18 = (-0.499998009786883, 0, 0.866026552831468, 0.866026552831468, 0, 0.499998009786883, 0, 1, 0)
R19 = (0, 0, -1, 1, 0, 0, 0, -1, 0)
R20 = (1, 0, 0, 0, 0, 1, 0, -1, 0)


# Part, LDraw color, position, rotation.
_PARTS = (
    ('3022', 272, (-20, -56, 20), R0),  # plate 2x2
    ('3022', 272, (20, -56, 20), R0),  # plate 2x2
    ('3010', 272, (0, -80, 30), R0),  # brick 1x4
    ('3020', 0, (0, -56, -20), R0),  # plate 2x4
    ('3069b', 272, (-30, -64, 0), R1),  # tile 1x2 with groove
    ('3069b', 272, (30, -64, 0), R1),  # tile 1x2 with groove
    ('3024', 297, (-30, -72, -30), R0),  # plate 1x1
    ('3024', 297, (30, -72, -30), R0),  # plate 1x1
    ('3069b', 272, (0, -72, -30), R2),  # tile 1x2 with groove
    ('3010', 272, (0, -104, 30), R0),  # brick 1x4
    ('11211', 4, (-10, -104, 0), R1),  # brick 1x2 with two studs on one side
    ('11211', 4, (10, -104, 0), R3),  # brick 1x2 with two studs on one side
    ('99206', 15, (-36, -94, 0), R4),  # plate 2x2x0.667 with two studs on side and two raised with closed understud
    ('99206', 15, (36, -94, 0), R5),  # plate 2x2x0.667 with two studs on side and two raised with closed understud
    ('3710', 272, (0, -80, -30), R0),  # plate 1x4
    ('3010py0', 272, (0, -104, -30), R0),  # brick 1x4 with metallic gold v-neck collar and curved dark purple line pattern
    ('3022', 297, (-20, -112, 20), R0),  # plate 2x2
    ('3022', 297, (20, -112, 20), R0),  # plate 2x2
    ('3022', 297, (20, -112, -20), R0),  # plate 2x2
    ('3022', 297, (-20, -112, -20), R0),  # plate 2x2
    ('22885', 71, (-30, -152, 20), R1),  # brick 1x2x1.667 with studs on 1 side
    ('22885', 71, (-30, -152, -20), R1),  # brick 1x2x1.667 with studs on 1 side
    ('22885', 71, (30, -152, -20), R3),  # brick 1x2x1.667 with studs on 1 side
    ('22885', 71, (30, -152, 20), R3),  # brick 1x2x1.667 with studs on 1 side
    ('22885', 71, (-20, -192, -30), R0),  # brick 1x2x1.667 with studs on 1 side
    ('22885', 71, (-30, -192, 0), R1),  # brick 1x2x1.667 with studs on 1 side
    ('22885', 71, (-20, -192, 30), R2),  # brick 1x2x1.667 with studs on 1 side
    ('22885', 71, (30, -192, 0), R3),  # brick 1x2x1.667 with studs on 1 side
    ('3020', 30, (0, -200, 20), R0),  # plate 2x4
    ('3020', 30, (0, -200, -20), R0),  # plate 2x4
    ('3020', 30, (-20, -152, -48), R6),  # plate 2x4
    ('3020', 30, (20, -152, -48), R6),  # plate 2x4
    ('87079', 30, (0, -172, -56), R7),  # tile 2x4
    ('92593', 30, (0, -142, -56), R7),  # plate 1x4 with two studs
    ('2431pzi', 30, (0, -122, -56), R7),  # tile 1x4 with 7 medium lilac pointed lines pattern
    ('98138pz0', 0, (-30, -142, -64), R7),  # tile 1x1 round with two white squares pattern
    ('98138pz0', 0, (30, -142, -64), R7),  # tile 1x1 round with two white squares pattern
    ('87079', 30, (-48, -172, 0), R8),  # tile 2x4
    ('3069b', 30, (-48, -132, 30), R9),  # tile 1x2 with groove
    ('3068b', 30, (-48, -132, -20), R9),  # tile 2x2 with groove
    ('3023b', 30, (-48, -132, 10), R9),  # plate 1x2
    ('85984', 30, (-48, -132, 10), R10),  # slope brick 31 1x2x0.667
    ('85984', 30, (-28, -74, 0), R8),  # slope brick 31 1x2x0.667
    ('3937', 0, (-60, -94, 0), R8),  # hinge 1x2 base
    ('6134', 30, (-58.66039, -89, 0), R11),  # hinge 2x2 top
    ('3023b', 30, (-65.58865757734826, -84.99998407829506, 0), R11),  # plate 1x2
    ('3023b', 30, (-55.58865757734825, -67.67938407829507, 0), R11),  # plate 1x2
    ('85984', 30, (-60.58865757734825, -76.33968407829505, 10), R12),  # slope brick 31 1x2x0.667
    ('54200', 30, (-65.58865757734826, -84.99998407829506, -10), R11),  # slope brick 31 1x1x0.667
    ('87079', 30, (48, -172, 0), R5),  # tile 2x4
    ('3068b', 30, (48, -132, -20), R13),  # tile 2x2 with groove
    ('3069b', 30, (48, -132, 30), R13),  # tile 1x2 with groove
    ('3023b', 30, (48, -132, 10), R13),  # plate 1x2
    ('85984', 30, (48, -132, 10), R14),  # slope brick 31 1x2x0.667
    ('85984', 30, (28, -74, 0), R15),  # slope brick 31 1x2x0.667
    ('3937', 0, (60, -94, 0), R15),  # hinge 1x2 base
    ('6134', 30, (58.66034, -89, 0), R16),  # hinge 2x2 top
    ('3023b', 30, (60.58858, -76.3397, -10), R17),  # plate 1x2
    ('3023b', 30, (60.58858, -76.3397, 10), R17),  # plate 1x2
    ('99780', 0, (67.51682, -72.3397, -10), R17),  # bracket 1x2 - 1x2 up
    ('3022', 297, (74.44506, -68.3397, 0), R17),  # plate 2x2
    ('3024', 297, (76.3733, -55.6794, -10), R17),  # plate 1x1
    ('15070', 297, (86.3733, -73, -10), R16),  # plate 1x1 with tooth perpendicular
    ('2412b', 297, (81.3733, -64.3397, 10), R17),  # tile 1x2 grille with groove
    ('3069bpzj', 297, (69.24888, -71.3397, -32), R18),  # tile 1x2 with 6 coloured ovals with black outlines pattern
    ('3020', 30, (20, -152, 48), R19),  # plate 2x4
    ('3020', 30, (-20, -152, 48), R19),  # plate 2x4
    ('87079', 30, (0, -172, 56), R20),  # tile 2x4
    ('87079', 30, (0, -132, 56), R20),  # tile 2x4
    ('3020', 0, (0, -48, 0), R0),  # plate 2x4
    ('3710', 272, (0, -64, -30), R0),  # plate 1x4
    ('3023b', 0, (-30, -24, 0), R1),  # plate 1x2
    ('3024', 297, (-30, -32, -10), R0),  # plate 1x1
    ('3024', 297, (-30, -40, -10), R0),  # plate 1x1
    ('3023b', 0, (30, -24, 0), R1),  # plate 1x2
    ('3024', 297, (30, -32, -10), R0),  # plate 1x1
    ('3024', 297, (30, -40, -10), R0),  # plate 1x1
    ('3958', 0, (0, -8, 0), R0),  # plate 6x6
    ('92593', 0, (0, -16, -10), R0),  # plate 1x4 with two studs
)


def build():
    """Return the complete connected model without running checks or exports."""
    model = Assembly("Thanos simplified")
    for stem, color, position, rotation in _PARTS:
        model.add(stem, color=color, pose=Pose(rotation, position))
    return model


if __name__ == "__main__":
    from brickagent import check

    model = build()
    check(model)
    model.write("model.mpd")
