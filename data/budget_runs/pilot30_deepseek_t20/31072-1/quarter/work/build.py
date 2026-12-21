"""Reduced-piece rebuild of the original "Extreme Engines" race car (109 -> 26 pieces).

The original is an open-wheel single-seater: a long 2x16 plate chassis spine,
four big wheels on Technic axles carried by 1x4 Technic bricks, a wide orange
front wing with azure endplates, a white nose/hood, a white cockpit wedge with a
steering wheel, a dark-azure side panel and a pearl-silver engine block at the
rear.  Every authored join is a real stud/socket fit.
"""

from brickagent import Assembly, UP, at, move, spin, check, view


def build():
    car = Assembly("race car")

    # chassis spine: 2x16 plate turned to run along Z (front = -Z)
    plate = car.add("4282", pose=move(-10, 0, 0) @ spin(UP, 90),
                    color="light bluish grey")

    # axle carriers (Technic bricks) and their axles + wheels
    front = car.attach("3701", to=plate.stud[4], by=("hole", 6), color="dark bluish grey")
    rear = car.attach("3701", to=plate.stud[24], by=("hole", 6), color="dark bluish grey")
    for carrier in (front, rear):
        axle = car.attach("44294", to=carrier.socket[1], by=("axle", 0),
                          color="light bluish grey")
        for slide in (50, -70):
            rim = car.attach("55982", to=axle.axle[0], by=("cross", 0),
                             color="white", slide=slide)
            car.attach("89201", to=rim.fixed[0], by=("fixed", 0), color="rubber black")

    # ---- bodywork ----
    # wide orange front wing with white nose cap and azure wing-tip endplates
    car.add("3666", pose=move(-10, -8, -150), color="bright light orange")
    nose = car.add("3023b", pose=move(-10, -16, -150), color="white")
    tips = [car.add("3023b", pose=move(x, -16, -150), color="dark azure")
            for x in (30, -50)]
    deck = car.add("3023b", pose=move(-10, -8, -130), color="white")
    for tip in tips:                                   # raise the wing endplates
        car.attach("3023b", to=tip.stud[0], by=("hole", 0), color="white")
    car.attach("15068", to=nose.stud[0], by=("hole", 0), color="white")
    car.attach("85984", to=deck.stud[0], by=("hole", 0), color="dark azure")

    # slim dark-azure accent running along the mid-body
    car.attach("3069b", to=plate.stud[12], by=("hole", 0), color="dark azure")

    # white cockpit wedge with the driver's steering wheel
    cockpit = car.add("47759", pose=move(-10, -24, 10), color="white")
    car.attach("30663", to=cockpit.stud[0], color="black")

    # pearl-silver engine block at the rear
    car.add("50943", pose=move(-10, -32, 60), color="pearl silver")

    return car


if __name__ == "__main__":
    m = build()
    check(m)
    view(m, "render.png")
