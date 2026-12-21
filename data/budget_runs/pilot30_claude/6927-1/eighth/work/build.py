"""All-terrain vehicle, reduced to 21 pieces.

Layout (LDU, -Y up, front of the vehicle toward -Z):
- two black Technic 1x12 bricks as chassis rails (x = +/-50), carrying four wheels;
- trans-dark-blue canopy at the front, bridging the rails;
- blue window walls on the rails under a trans-yellow 6x8 roof (the cabin);
- radar dish on a bracket, raised on a black support above the roof centre.
"""
from brickagent import Assembly, UP, move, spin, check

TURN = spin(UP, 90)


def build():
    m = Assembly("all-terrain vehicle")

    # Chassis rails, running front to back.
    rails = [m.add("3895", pose=move(x, -24, 80) @ TURN, color="black") for x in (-50, 50)]

    # Four wheels: axle pin + rim + tyre, front and rear on each rail.
    for rail, side in zip(rails, (-1, 1)):
        x = rail.socket[0].at[0]
        for z in (0, 160):
            pin = m.attach("3749", to=rail.socket.near((x, -14, z)), by=("pin", 0),
                           align=((-1, 0, 0), (-side, 0, 0)), color="light grey")
            rim = m.attach("3482", to=pin.axle[0], by=("cross", 0), slide=-1.25,
                           color="light grey")
            m.attach("3483", to=rim.fixed[0], by=("fixed", 0), color="rubber black")

    # Canopy at the front; its back row sits on the front studs of both rails.
    m.add("4228", pose=move(0, -72, -30), color="trans dark blue")

    # Cabin: blue window walls on the rails, trans-yellow roof on top.
    for x in (-50, 50):
        m.add("4033", pose=move(x, -96, 160) @ TURN, color="blue")
    m.add("3036", pose=move(0, -104, 160) @ TURN, color="trans yellow")

    # Radar dish, raised on a support and bracket so it faces sideways above the roof.
    m.add("3940b", pose=move(-40, -152, 160), color="black")
    bracket = m.add("3956", pose=move(-40, -160, 160) @ TURN, color="white")
    m.attach("3960", to=bracket.stud[0], by=("tube", 0), color="light grey")
    return m


if __name__ == "__main__":
    model = build()
    check(model)
