"""Reduced All-Terrain Vehicle: 41 pieces (original 163).

Layout (LDraw units, -Y up, front of the vehicle toward -Z):
- two black technic bricks 1x12 run along Z and carry six wheels;
- a blue cabin (window walls with yellow glass) under a trans-yellow 6x8 roof;
- two grey radar dishes on pedestals on the roof;
- a trans-dark-blue sloped canopy at the front;
- two black engine cones on white brackets at the back.
"""
from brickagent import Assembly, Pose, UP, check, move, spin

ALONG_Z = spin(UP, 90)  # turns X-running bricks to run along Z (LDraw "0 0 -1 0 1 0 1 0 0")


def R(*m):
    """Rotation-only pose from a row-major LDraw 3x3 matrix."""
    return Pose(rot=tuple(float(v) for v in m), t=(0.0, 0.0, 0.0))


def build():
    m = Assembly("all_terrain_vehicle")

    # --- chassis: two technic bricks (z = -20..220) carrying six wheels ---
    for sx in (-1, 1):
        rail = m.add("3895", pose=move(50 * sx, -24, 100) @ ALONG_Z, color="black")
        for wz in (0, 80, 160):
            sock = min(rail.socket, key=lambda s: abs(s.at[2] - wz))
            pin = m.attach("3749", to=sock, by=("pin", 0), align=((-1, 0, 0), (-sx, 0, 0)),
                           color="light grey")
            rim = m.attach("3482", to=pin.axle[0], by=("cross", 0), slide=-1.25,
                           color="light grey")
            m.attach("3483", to=rim.fixed[0], by=("fixed", 0), color="rubber black")

    # --- cabin lower course, standing on the rails ---
    m.add("3009", pose=move(0, -48, 90), color="white")                 # front, across
    sides = [m.add("3009", pose=move(50 * sx, -48, 160) @ ALONG_Z, color="blue")
             for sx in (-1, 1)]                                          # sides, z=100..220

    # --- cabin windows and glass ---
    wins = [m.add("4033", pose=move(50 * sx, -120, 140) @ ALONG_Z, color="blue")
            for sx in (-1, 1)]                                           # sides, z=100..180
    m.add("4033", pose=move(0, -120, 90), color="blue")                  # front
    for w in wins:
        m.attach("3855b", to=w.hinge[0], by=("hinge", 0), color="trans yellow")

    # --- roof ---
    m.add("3036", pose=move(0, -128, 160) @ ALONG_Z, color="trans yellow")

    # --- radar dishes on pedestals ---
    for z in (110, 210):
        ped = m.add("3940b", pose=move(-20, -176, z - 10 if z < 200 else z + 10), color="black")
        lamp = m.attach("4070", to=ped.open.near((-10, -176, z)), by=("hole", 1),
                        orient=spin(UP, 90), color="light grey")
        m.attach("3960", to=lamp.open[0], by=("tube", 0), color="light grey")

    # --- front canopy on the front studs of the rails ---
    m.add("4228", pose=move(0, -72, -10), color="trans dark blue")
    m.add("3939", pose=move(0, -96, -10), color="trans dark blue")

    # --- rear engines: brackets on the rear studs of the side courses ---
    for sx in (-1, 1):
        m.add("3956", pose=move(60 * sx, -28, 220) @ R(-1, 0, 0, 0, 0, 1, 0, 1, 0), color="white")
        m.add("3943b", pose=move(60 * sx, -28, 228) @ R(0, 0, 1, 1, 0, 0, 0, 1, 0), color="black")

    return m


if __name__ == "__main__":
    check(build())
