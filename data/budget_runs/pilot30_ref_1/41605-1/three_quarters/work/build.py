"""A 79-piece Thanos with a hollow head and consolidated foot supports.

All parts and colors come from the original inventory. The face, head envelope,
chest print and Infinity Gauntlet are retained. Coordinates are in LDraw units.
"""
from brickagent import Assembly, Pose


def build():
    model = Assembly("Thanos - 79 pieces")
    rotations = (
        (1, 0, 0, 0, 1, 0, 0, 0, 1),
        (0, 0, 1, 0, 1, 0, -1, 0, 0),
        (-1, 0, 0, 0, 1, 0, 0, 0, -1),
        (0, 0, -1, 0, 1, 0, 1, 0, 0),
        (0, 1, 0, 0, 0, 1, 1, 0, 0),
        (0, -1, 0, 0, 0, 1, -1, 0, 0),
        (0, 0, 1, 1, 0, 0, 0, 1, 0),
        (1, 0, 0, 0, 0, -1, 0, 1, 0),
        (0, 1, 0, 0, 0, -1, -1, 0, 0),
        (0, 1, 0, -1, 0, 0, 0, 0, 1),
        (0, 1, 0, 1, 0, 0, 0, 0, -1),
        (0, 0.866026552831468, 0.499998009786883, 0, -0.499998009786883, 0.866026552831468, 1, 0, 0),
        (0.499998009786883, 0.866026552831468, 0, 0.866026552831468, -0.499998009786883, 0, 0, 0, -1),
        (0, -1, 0, 1, 0, 0, 0, 0, 1),
        (0, -1, 0, -1, 0, 0, 0, 0, -1),
        (0, -1, 0, 0, 0, -1, 1, 0, 0),
        (0, -0.866026552831468, -0.499998009786883, 0, -0.499998009786883, 0.866026552831468, -1, 0, 0),
        (-0.499998009786883, -0.866026552831468, 0, 0.866026552831468, -0.499998009786883, 0, 0, 0, 1),
        (-0.499998009786883, 0, 0.866026552831468, 0.866026552831468, 0, 0.499998009786883, 0, 1, 0),
        (0, 0, -1, 1, 0, 0, 0, -1, 0),
        (1, 0, 0, 0, 0, 1, 0, -1, 0),
    )

    # Part, color, position, rotation index.
    placements = (
        ("3010", 272, (0, -80, 30), 0),  # brick 1x4
        ("3020", 0, (0, -56, -20), 0),  # plate 2x4
        ("3069b", 272, (-30, -64, 0), 1),  # tile 1x2 with groove
        ("3069b", 272, (30, -64, 0), 1),  # tile 1x2 with groove
        ("3024", 0, (-30, -64, -30), 0),  # plate 1x1
        ("3024", 0, (30, -64, -30), 0),  # plate 1x1
        ("3024", 297, (-10, -64, -30), 0),  # plate 1x1
        ("3024", 297, (10, -64, -30), 0),  # plate 1x1
        ("3024", 297, (-30, -72, -30), 0),  # plate 1x1
        ("3024", 297, (30, -72, -30), 0),  # plate 1x1
        ("3069b", 272, (0, -72, -30), 2),  # tile 1x2 with groove
        ("3010", 272, (0, -104, 30), 0),  # brick 1x4
        ("11211", 4, (-10, -104, 0), 1),  # brick 1x2 with two studs on one side
        ("11211", 4, (10, -104, 0), 3),  # brick 1x2 with two studs on one side
        ("99206", 15, (-36, -94, 0), 4),  # plate 2x2x0.667 with two studs on side and two raised with closed understud
        ("3023b", 30, (-36, -74, 0), 4),  # plate 1x2
        ("99206", 15, (36, -94, 0), 5),  # plate 2x2x0.667 with two studs on side and two raised with closed understud
        ("3023b", 30, (36, -74, 0), 5),  # plate 1x2
        ("3710", 272, (0, -80, -30), 0),  # plate 1x4
        ("3010py0", 272, (0, -104, -30), 0),  # brick 1x4 with metallic gold v-neck collar and curved dark purple line pattern
        ("3022", 297, (20, -112, -20), 0),  # plate 2x2
        ("3022", 297, (-20, -112, -20), 0),  # plate 2x2
        ("22885", 71, (0, -152, -30), 0),  # brick 1x2x1.667 with studs on 1 side
        ("22885", 71, (-30, -152, 20), 1),  # brick 1x2x1.667 with studs on 1 side
        ("22885", 71, (-30, -152, -20), 1),  # brick 1x2x1.667 with studs on 1 side
        ("22885", 71, (30, -152, -20), 3),  # brick 1x2x1.667 with studs on 1 side
        ("22885", 71, (30, -152, 20), 3),  # brick 1x2x1.667 with studs on 1 side
        ("22885", 71, (-30, -192, 0), 1),  # brick 1x2x1.667 with studs on 1 side
        ("22885", 71, (-20, -192, 30), 2),  # brick 1x2x1.667 with studs on 1 side
        ("22885", 71, (30, -192, 0), 3),  # brick 1x2x1.667 with studs on 1 side
        ("3020", 30, (0, -200, 20), 0),  # plate 2x4
        ("3020", 30, (0, -200, -20), 0),  # plate 2x4
        ("3020", 30, (-20, -152, -48), 6),  # plate 2x4
        ("3020", 30, (20, -152, -48), 6),  # plate 2x4
        ("87079", 30, (0, -172, -56), 7),  # tile 2x4
        ("92593", 30, (0, -142, -56), 7),  # plate 1x4 with two studs
        ("2431pzi", 30, (0, -122, -56), 7),  # tile 1x4 with 7 medium lilac pointed lines pattern
        ("98138pz0", 0, (-30, -142, -64), 7),  # tile 1x1 round with two white squares pattern
        ("98138pz0", 0, (30, -142, -64), 7),  # tile 1x1 round with two white squares pattern
        ("87079", 30, (-48, -172, 0), 8),  # tile 2x4
        ("3069b", 30, (-48, -132, 30), 9),  # tile 1x2 with groove
        ("3068b", 30, (-48, -132, -20), 9),  # tile 2x2 with groove
        ("3023b", 30, (-48, -132, 10), 9),  # plate 1x2
        ("85984", 30, (-48, -132, 10), 10),  # slope brick 31 1x2x0.667
        ("85984", 30, (-36, -74, 0), 8),  # slope brick 31 1x2x0.667
        ("3937", 0, (-60, -94, 0), 8),  # hinge 1x2 base
        ("6134", 30, (-58.66039, -89, 0), 11),  # hinge 2x2 top
        ("3023b", 30, (-65.58865757734826, -84.99998407829506, 0), 11),  # plate 1x2
        ("3023b", 30, (-55.58865757734825, -67.67938407829507, 0), 11),  # plate 1x2
        ("85984", 30, (-60.58865757734825, -76.33968407829505, 10), 12),  # slope brick 31 1x2x0.667
        ("54200", 30, (-65.58865757734826, -84.99998407829506, -10), 11),  # slope brick 31 1x1x0.667
        ("87079", 30, (48, -172, 0), 5),  # tile 2x4
        ("3068b", 30, (48, -132, -20), 13),  # tile 2x2 with groove
        ("3069b", 30, (48, -132, 30), 13),  # tile 1x2 with groove
        ("3023b", 30, (48, -132, 10), 13),  # plate 1x2
        ("85984", 30, (48, -132, 10), 14),  # slope brick 31 1x2x0.667
        ("85984", 30, (36, -74, 0), 15),  # slope brick 31 1x2x0.667
        ("3937", 0, (60, -94, 0), 15),  # hinge 1x2 base
        ("6134", 30, (58.66034, -89, 0), 16),  # hinge 2x2 top
        ("3024", 297, (65.58860757734826, -84.99998407829506, 10), 17),  # plate 1x1
        ("3024", 297, (55.588607577348256, -67.67938407829507, 10), 17),  # plate 1x1
        ("99780", 0, (60.58860757734825, -76.33968407829505, -10), 17),  # bracket 1x2 - 1x2 up
        ("3022", 297, (67.51684757734826, -72.33968407829505, 0), 17),  # plate 2x2
        ("3024", 297, (69.44508757734826, -59.679384078295065, -10), 17),  # plate 1x1
        ("15070", 297, (79.44508757734826, -76.99998407829506, -10), 16),  # plate 1x1 with tooth perpendicular
        ("2412b", 297, (74.44508757734826, -68.33968407829505, 10), 17),  # tile 1x2 grille with groove
        ("3069bpzj", 297, (62.32066757734825, -75.33968407829505, -32), 18),  # tile 1x2 with 6 coloured ovals with black outlines pattern
        ("3020", 30, (20, -152, 48), 19),  # plate 2x4
        ("3020", 30, (-20, -152, 48), 19),  # plate 2x4
        ("87079", 30, (0, -172, 56), 20),  # tile 2x4
        ("87079", 30, (0, -132, 56), 20),  # tile 2x4
        ("3020", 0, (0, -48, 0), 1),  # plate 2x4
        ("3710", 272, (0, -56, 30), 0),  # plate 1x4
        ("3958", 0, (0, -16, 0), 0),  # plate 6x6
        ("92593", 0, (0, -24, -10), 0),  # plate 1x4 with two studs
        ("3022", 272, (-20, -32, 0), 0),  # plate 2x2
        ("3022", 297, (-20, -40, 0), 0),  # plate 2x2
        ("3022", 272, (20, -32, 0), 0),  # plate 2x2
        ("3022", 297, (20, -40, 0), 0),  # plate 2x2
    )
    for stem, color, position, orientation in placements:
        model.add(stem, color=color,
                  pose=Pose(rotations[orientation], position))
    return model


if __name__ == "__main__":
    from brickagent import check, connections

    model = build()
    assert len(connections(model).components) == 1
    check(model)
    model.write("model.mpd")
