"""Canada Post mail truck, reduced to 17 pieces.

Frame: X across, -Y up, truck front toward -Z.
Wheel holders hang under the red mudguard (front) and the black 2x8 trailer base (rear),
both at y=0. A black 2x8 bridge plate sits on the trailer base, carries the red 4x6 cab floor,
and holds two headlight bricks whose side studs hold the 4x12 trailer walls on edge.
"""
from brickagent import Assembly, UP, spin, move, connectors, check

R = spin(UP, 90)  # long axis along Z

# Hole of the 4x12 wall plate that sits on the headlight stud (mirrored for the left side).
WALL_HOLE = (-70, 8, -30)  # wall spans z=60..300, y=-100..-20


def src(stem, kind, local):
    """(kind, index) of the source part's connector nearest a part-local point."""
    addr = connectors(stem, kind).near(local).address
    return (kind, int(addr.split("[")[1].rstrip("]")))


def axle(m, z, y=0):
    ax = m.add("4600", pose=move(0, y, z), color="light grey")
    for h in (0, 1):
        m.attach("4624", to=ax.hinge[h], by=("hinge", 0), color="light grey")
    return ax


def build():
    m = Assembly("mail_truck")

    # --- tractor ---
    m.add("3788", pose=move(0, -16, -60), color="red")           # wheel arches z=-80..-40
    axle(m, -60)
    m.add("3032", pose=move(0, -24, -20) @ R, color="red")        # cab floor z=-80..40
    m.add("3823", pose=move(0, -72, -10), color="trans clear")   # windscreen z=-40..0
    m.add("3031", pose=move(0, -80, 0), color="white")           # cab roof z=-40..40

    # --- trailer ---
    m.add("3034", pose=move(0, -8, 240) @ R, color="black")      # trailer base z=160..320
    axle(m, 300)
    m.add("3034", pose=move(0, -16, 100) @ R, color="black")     # bridge z=20..180
    for side in (1, -1):
        hl = m.add("4070", pose=move(10 * side, -40, 110) @ spin(UP, 90 * side),
                   color="black")
        m.attach("3029", to=hl.open[0],
                 by=src("3029", "hole", (WALL_HOLE[0] * side, 8, WALL_HOLE[2])),
                 color="white")
    m.add("3853", pose=move(0, -80, 310) @ spin(UP, 180), color="white")  # rear door frame
    return m


if __name__ == "__main__":
    from brickagent import view
    m = build()
    check(m)
    view(m, "preview.png")
