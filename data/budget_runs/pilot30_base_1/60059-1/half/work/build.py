"""91-piece logging truck, using only the original model's inventory.

The two long chassis bricks connect the three axles directly. Broad plates
replace the layered underframe, and the four log stakes seat directly on
studs. The cab, roof rack, retaining chains and three-finger crane remain.
All dimensions below are native LDraw units (negative Y is up).
"""
from brickagent import Assembly, Pose

R0 = (1, 0, 0, 0, 1, 0, 0, 0, 1)
R1 = (-1, 0, 0, 0, 1, 0, 0, 0, -1)
R2 = (0, 0, -1, 0, 1, 0, 1, 0, 0)
R3 = (0, 0, 1, 0, 1, 0, -1, 0, 0)
R4 = (-1, 0, 0, 0, 0, 1, 0, 1, 0)
R5 = (0, 0, 1, 1, 0, 0, 0, 1, 0)
R6 = (1, 0, 4.487e-07, 0, 1, 0, -4.487e-07, 0, 1)
R7 = (4.487e-07, 0, -1, 0, 1, 0, 1, 0, 4.487e-07)
R8 = (0, -4.487e-07, -1, 1, 0, 0, 0, -1, 4.487e-07)
R9 = (-1, 4.487e-07, 0, 0, 0, 1, 4.487e-07, 1, 0)
R10 = (1.4415e-06, 1.4415e-06, 1, -0.7071067812, 0.7071067812, 0, -0.7071067812, -0.7071067812, 2.0386e-06)
R11 = (-4.487e-07, 0, 1, 0, 1, 0, -1, 0, -4.487e-07)
R12 = (-4.487e-07, 1, 0, 0, 0, -1, -1, -4.487e-07, 0)
R13 = (0, 1, -4.487e-07, 1, 0, 0, 0, -4.487e-07, -1)
R14 = (-1, 2.2387e-06, -2.4109e-06, 3.1607e-06, 0.8571666827, -0.5150391035, 9.135e-07, -0.5150391035, -0.8571666827)
R15 = (1, -2.2387e-06, 2.4109e-06, 3.1607e-06, 0.8571666827, -0.5150391035, -9.135e-07, 0.5150391035, 0.8571666827)
R16 = (0, 1, 0, 0.241919107755592, 0, -0.970296421359338, -0.970296421359338, 0, -0.241919107755592)

# Chassis beams, bridging plates, green load bed, and crane platform.
DECK = (
    ('2465', 0, (-120, -28, -80), R3),
    ('2465', 0, (-100, -28, -80), R3),
    ('3020', 72, (-110, -36, -160), R3),
    ('3020', 72, (-110, -36, -80), R3),
    ('3832', 72, (-110, -36, 60), R2),
    ('32001', 0, (-110, -36, -260), R0),
    ('32001', 0, (-110, -36, -220), R0),
    ('3021', 2, (-90, -44, -150), R3),
    ('3021', 2, (-130, -44, -150), R3),
    ('3666', 2, (-110, -44, -110), R0),
    ('3666', 2, (-110, -44, 30), R0),
    ('3032', 2, (-110, -44, -40), R2),
    ('3021', 2, (-90, -44, 70), R3),
    ('3021', 2, (-130, -44, 70), R3),
    ('32001', 0, (-110, -44, 140), R0),
)

# Cab floor front, doors, windshield, stripe, walls, roof and grille.
CAB = (
    ('87609', 2, (-110, -52, -290), R0),
    ('3822', 2, (-60, -76, -290), R0),
    ('3821', 2, (-160, -76, -290), R0),
    ('4176', 47, (-110, -124, -290), R0),
    ('3710', 14, (-160, -52, -260), R3),
    ('3710', 14, (-60, -52, -260), R3),
    ('3666', 14, (-110, -52, -210), R1),
    ('87544', 2, (-130, -124, -210), R0),
    ('87544', 2, (-90, -124, -210), R0),
    ('87544', 2, (-160, -124, -220), R2),
    ('87544', 2, (-60, -124, -220), R3),
    ('3666', 2, (-110, -44, -210), R0),
    ('3666', 2, (-110, -132, -210), R0),
    ('52031', 2, (-110, -140, -230), R0),
    ('87609', 2, (-110, -66, -316), R4),
    ('6141', 57, (-60, -46, -316), R5),
    ('6141', 57, (-160, -46, -316), R5),
    ('2412b', 0, (-90, -46, -316), R4),
    ('2412b', 0, (-130, -46, -316), R4),
)

# Four log stakes, seated directly on the transverse green plates.
STAKES = (
    ('87617', 0, (-160, -58, 30), R2),
    ('87617', 0, (-60, -58, 30), R3),
    ('87617', 0, (-160, -58, -110), R2),
    ('87617', 0, (-60, -58, -110), R3),
)

# Straightened crane pedestal, operator seat, articulated boom and grapple.
CRANE = (
    ('3941', 14, (-110, -68, 140), R6),
    ('4032b', 71, (-110, -76, 140), R6),
    ('3941', 14, (-110, -100, 140), R6),
    ('6232', 14, (-110, -124, 140), R6),
    ('11212', 72, (-120.00092, -132, 150.00047), R6),
    ('3623', 1, (-99.99953, -140, 150.00092), R7),
    ('2458', 72, (-100.00323, -164, 139.99946), R7),
    ('63869', 71, (-79.99994, -134, 159.99973), R8),
    ('32062', 4, (-79.99994, -144, 159.99973), R8),
    ('30552', 0, (-79.99994, -164, 159.99973), R9),
    ('4079', 1, (-130.00008, -140, 160.0023), R6),
    ('30387', 14, (-79.99918, -216.426, 131.71623), R10),
    ('30387', 14, (-80.00042, -254.711, 39.28986), R11),
    ('30396', 14, (-80.00005, -224.713, -10.7097), R9),
    ('3700', 14, (-90.00005, -194.712, -10.7097), R12),
    ('6628', 0, (-80.00005, -204.712, -10.7097), R13),
    ('3022', 71, (-66.00005, -184.712, -10.70971), R13),
    ('4085c', 0, (-74.00005, -174.712, -20.7097), R12),
    ('4085c', 0, (-90.00005, -174.712, -20.7097), R12),
    ('30374', 14, (-118.00005, -154.712, -20.7097), R13),
    ('92220', 14, (-62.00005, -154.712, -20.7097), R14),
    ('92220', 14, (-78.00005, -154.712, -20.7097), R15),
    ('92220', 14, (-94.00005, -154.712, -20.7097), R14),
)

# Roof rack, two retaining chains, and front trim.
DETAILS = (
    ('2555', 72, (-140, -148, -230), R2),
    ('2555', 72, (-80, -148, -230), R2),
    ('92589', 148, (-180, -154.485, -228.06), R16),
    ('92338-f2', 72, (-60, -156, -110), R2),
    ('92338-f2', 72, (-60, -156, 30), R2),
    ('3069b', 2, (-110, -66, -324), R4),
)


def build():
    """Return the complete, connected 91-piece truck without side effects."""
    model = Assembly("Logging truck - 91 pieces")

    # Six complete wheels, with each arch seated on its wheel mounting plate.
    for z in (80, 0, -240):
        for x, mount_rotation, wheel_rotation in ((-90, R0, R2), (-130, R1, R3)):
            mount = model.add(
                "4488", color=0, pose=Pose(mount_rotation, (x, -4, z))
            )
            rim = model.attach(
                "6014a", color=71, to=mount.hinge[0], by=("hinge", 0),
                orient=Pose(wheel_rotation),
            )
            model.attach("87697", color=256, to=rim.fixed[0], by=("fixed", 0))
            model.attach(
                "50745", color=0, to=mount.stud[2], by=("hole", 0),
                orient=Pose(wheel_rotation),
            )

    # These grid placements bridge several wheel mounts and plates. Their
    # contacts are detected and checked across the complete connected model.
    for group in (DECK, CAB, STAKES, CRANE, DETAILS):
        for stem, color, position, rotation in group:
            model.add(stem, color=color, pose=Pose(rotation, position))
    return model


if __name__ == "__main__":
    from brickagent import check, connections, parts

    truck = build()
    assert len(parts(truck)) == 91
    assert len(connections(truck).components) == 1
    check(truck)
    truck.write("model.mpd")
