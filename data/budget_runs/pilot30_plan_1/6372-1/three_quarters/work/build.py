"""164-piece garden cottage with an open back and simplified garden.

All geometry is authored here; build() does not read the original model.
Coordinates are LDraw units, with negative Y pointing upward.
"""
from brickagent import Assembly, Pose

_ROTATIONS = (
    (1, 0, 0, 0, 1, 0, 0, 0, 1),
    (0, 0, -1, 0, 1, 0, 1, 0, 0),
    (-1, 0, 0, 0, 1, 0, 0, 0, -1),
    (0, 0, 1, 0, 1, 0, -1, 0, 0),
)


def build():
    model = Assembly("garden_cottage")

    def place(stem, color, x, y, z, turn=0):
        # Exact stud-grid placements preserve the exterior dimensions.
        return model.add(
            stem, color=color, pose=Pose(_ROTATIONS[turn], (x, y, z)),
        )


    # Ground
    place('3857', 2, -3, 24, -2)

    # Chimney and hearth
    place('3005', 4, 107, -224, 108)
    place('3004', 4, 107, -96, 98, turn=1)
    place('3622', 4, 87, -32, 68)
    place('3003', 4, 97, -248, 98)
    place('3002', 4, 97, -272, 108, turn=1)
    place('3023b', 0, 87, -40, 98, turn=1)
    place('3023b', 4, 107, -128, 98, turn=1)
    place('3623', 4, 87, -40, 68)
    place('3710', 4, 67, -48, 98, turn=1)
    place('3020', 4, 97, -48, 98, turn=1)
    place('3069b', 14, 107, -16, 98, turn=1)
    place('3031', 4, 97, -8, 98)
    place('3004', 0, 87, -32, 98, turn=1)
    place('3622', 4, 87, -32, 128)
    place('3623', 4, 87, -40, 128)
    place('3045', 4, 107, -72, 88)
    place('3045', 4, 107, -72, 108, turn=1)
    place('3004', 4, 107, -120, 98, turn=1)
    place('3004', 4, 107, -152, 98, turn=1)
    place('3004', 4, 107, -176, 98, turn=1)
    place('3004', 4, 107, -200, 98, turn=1)
    place('3005', 4, 67, -224, 68)
    place('3003', 4, 97, -296, 98)
    place('3062b', 0, 107, -320, 108)
    place('3062b', 0, 107, -320, 88)

    # Entrance wing and kitchen
    place('3062b', 46, -293, -88, 48)
    place('3004', 0, -163, 0, 68)
    place('3004', 1, -283, -24, 68)
    place('3010', 0, -313, 0, 118, turn=1)
    place('3861c', 14, -193, -96, 68, turn=1)
    place('3024', 0, -293, -96, 48)
    place('3623', 0, -293, -64, 68, turn=1)
    place('3033', 4, -243, -128, 98)
    place('3665a', 1, -313, -120, 148, turn=1)
    place('3068b', 15, -283, -32, 98)
    place('3622', 0, -293, 0, 68)
    place('3622', 1, -313, -24, 88, turn=1)
    place('3001', 15, -283, 0, 118, turn=1)
    place('3001', 15, -283, -24, 118, turn=1)
    place('3068bd01', 15, -283, -32, 138, turn=3)
    place('3004', 1, -313, -24, 138, turn=1)
    place('3004', 1, -163, -48, 68)
    place('3622', 1, -293, -48, 68, turn=2)
    place('3010', 1, -313, -48, 118, turn=1)
    place('3024', 1, -293, -56, 68)
    place('3005', 1, -273, -72, 68)
    place('3004', 1, -313, -72, 138, turn=1)
    place('3024', 1, -293, -72, 68)
    place('3622', 1, -313, -72, 88, turn=1)
    place('3004', 1, -163, -96, 68)
    place('3622', 1, -293, -96, 68, turn=2)
    place('3010', 1, -313, -96, 118, turn=1)
    place('3010', 1, -313, -120, 98, turn=1)
    place('3005', 1, -293, -120, 68)
    place('3008', 1, -203, -120, 68)

    # Garden wall
    place('3622', 1, 307, 0, 108, turn=1)
    place('3009', 1, 257, 0, 148)
    place('3009', 1, 137, 0, 148)

    # Main house and roof
    place('3008', 1, 87, -72, 78, turn=1)
    place('3710', 1, -103, -256, 148)
    place('3460', 1, 17, -256, 148)
    place('3795', 1, 37, -128, 18)
    place('3028', 1, -23, -128, 98)
    place('3300', 4, 97, -296, 138)
    place('3299', 4, -123, -296, 138)
    place('3298', 4, -103, -120, 8)
    place('3297', 4, -43, -120, 8)
    place('3039', 4, -143, -224, 88)
    place('3660b', 1, -133, -248, 138, turn=1)
    place('3038', 4, 87, -176, 48)
    place('3622', 0, -133, 0, 48, turn=1)
    place('3004', 0, -123, 0, 8)
    place('3009', 0, 87, 0, 78, turn=1)
    place('3004', 0, 77, 0, 8)
    place('3622', 1, -153, -24, 68, turn=2)
    place('3622', 1, -133, -24, 28, turn=1)
    place('3005', 1, -113, -24, 8)
    place('3005', 1, 67, -24, 8)
    place('3622', 1, 87, -24, 28, turn=1)
    place('3622', 1, -133, -48, 48, turn=1)
    place('3004', 1, -123, -48, 8)
    place('3004', 1, 77, -48, 8)
    place('3004', 1, 87, -48, 38, turn=1)
    place('3005', 1, 67, -72, 8)
    place('3005', 1, -113, -72, 8)
    place('3622', 1, -133, -72, 28, turn=1)
    place('3622', 1, -153, -72, 68, turn=2)
    place('3622', 1, -133, -96, 48, turn=1)
    place('3004', 1, -123, -96, 8)
    place('3004', 1, 77, -96, 8)
    place('3009', 1, 87, -96, 78, turn=1)
    place('3005', 1, 87, -96, 148)
    place('3622', 1, -133, -120, 28, turn=1)
    place('3297', 4, 37, -120, 8)
    place('3008', 1, 87, -120, 78, turn=1)
    place('3009', 1, 87, -152, 98, turn=1)
    place('3009', 1, -133, -152, 98, turn=1)
    place('3005', 1, -93, -152, 48)
    place('3005', 1, 47, -152, 48)
    place('3795', 1, -83, -128, 18)
    place('3298', 4, 97, -152, 28)
    place('3297', 4, 37, -152, 28)
    place('3297', 4, -43, -152, 28)
    place('3297', 4, -123, -152, 28)
    place('3004', 1, -93, -176, 38, turn=1)
    place('3004', 1, 47, -176, 38, turn=1)
    place('3038', 4, -133, -176, 48)
    place('3622', 1, -133, -176, 88, turn=3)
    place('3622', 1, 87, -176, 88, turn=3)
    place('3004', 1, -93, -200, 38, turn=1)
    place('3004', 1, 47, -200, 38, turn=1)
    place('3038', 4, -133, -200, 68)
    place('3038', 4, 87, -200, 68)
    place('3081bc01', 14, -63, -200, 28)
    place('3081bc01', 14, -23, -200, 28)
    place('3081bc01', 14, 17, -200, 28)
    place('4347c01', 14, 17, -96, 8)
    place('4347c01', 14, -63, -96, 8)
    place('3005', 4, -113, -224, 68)
    place('3298', 4, 57, -224, 48)
    place('3297', 4, -3, -224, 48)
    place('3039', 4, 97, -224, 88)
    place('3297', 4, -83, -224, 48)
    place('3622', 1, -133, -224, 128, turn=3)
    place('3622', 1, 87, -224, 128, turn=3)
    place('3039', 4, -143, -248, 108)
    place('3298', 4, -103, -248, 88)
    place('3297', 4, -43, -248, 88)
    place('3297', 4, 37, -248, 88)
    place('3660b', 1, 87, -248, 138, turn=3)
    place('3039', 4, -143, -272, 128)
    place('3297', 4, -83, -272, 128)
    place('3297', 4, -3, -272, 128)
    place('3298', 4, 57, -272, 128)
    place('3710', 1, 57, -264, 148)
    place('3460', 1, -63, -264, 148)
    place('3460', 1, 17, -272, 148)
    place('3710', 1, -103, -272, 148)
    place('3299', 4, -43, -296, 138)
    place('3299', 4, 37, -296, 138)

    # Garden planting (six green stems)
    place('3741a', 2, -293, 12, -32)
    place('3741a', 2, -73, 12, -112)
    place('3741a', 2, -13, 12, -112, turn=2)
    place('3741a', 2, 47, 12, -112)
    place('3741a', 2, 187, 12, -112)
    place('3741a', 2, 247, 12, -112, turn=2)

    # Mailbox
    place('3022', 0, -263, 16, -122)
    place('4345ap03', 14, -263, -32, -122, turn=2)
    place('4346p03', 14, -263, -32, -122, turn=2)

    # Patio furniture
    place('3960p04', 15, 307, -101, 108)
    place('3680c01', 15, 277, 16, -2)
    place('4079', 15, 277, 8, -2, turn=3)
    place('3003', 15, 197, 0, -2)
    place('3031', 15, 197, -8, -2)
    place('3899', 47, 167, -32, -32, turn=1)
    place('3069bp01', 15, 227, -16, -22, turn=1)
    place('3957a', 7, 307, -8, 108)

    # Restore the upper side-wall outlines and all four chimney pots.
    place('3004', 1, -133, -176, 138, turn=1)
    place('3004', 1, 87, -176, 138, turn=1)
    place('3010', 1, -133, -200, 118, turn=1)
    place('3010', 1, 87, -200, 118, turn=1)
    place('3062b', 0, 87, -320, 88)
    place('3062b', 0, 87, -320, 108)

    return model


if __name__ == "__main__":
    from brickagent import check
    model = build()
    check(model)
    model.write("model.mpd")
