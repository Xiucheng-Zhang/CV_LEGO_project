from brickagent import Assembly, UP, spin


def build():
    """Compact open-wheel race car, 14 pieces.

    A long 2x16 chassis plate runs front-to-back (long axis +Z).  Two Technic
    1x2 bricks are pinned on top, one near each end, and a 7L axle passes
    through each so that four big wheels (white rims, black tyres) sit at the
    corners.  A white curved cowl rides on the deck to give the car a body.
    """
    model = Assembly("race car")

    # Chassis / floor pan: plate 2x16, turned so its long axis is +Z.
    deck = model.add("4282", pose=spin(UP, 90), color="light bluish grey")

    def wheel_pair(stud_index):
        # Technic brick 1x2 pinned onto the deck; its axle hole faces sideways.
        carrier = model.attach(
            "3700", to=deck.stud[stud_index], by=("hole", 2), color="dark bluish grey"
        )
        # 7L axle through the brick, sticking out both sides.
        axle = model.attach(
            "44294", to=carrier.socket[0], by=("axle", 0), color="light bluish grey"
        )
        # White rim + black tyre on each end (slides put them out to the sides).
        for slide in (35, -75):
            wheel = model.attach(
                "55982", to=axle.axle[0], by=("cross", 0), slide=slide, color="white"
            )
            model.attach(
                "89201", to=wheel.fixed[0], by=("fixed", 0), color="rubber black"
            )

    wheel_pair(2)    # rear axle
    wheel_pair(26)   # front axle

    # White bodywork / cowl sitting on the deck behind the front wheels.
    model.attach("93589", to=deck.stud[18], by=("hole", 2), color="white")

    return model


if __name__ == "__main__":
    from brickagent import check, connections, parts, view

    m = build()
    print("pieces:", len(parts(m)))
    print("components:", len(connections(m).components))
    check(m)
    for az in (30, 120, 210, 300):
        view(m, f"view_{az}.png", az=az, el=25)
    m.write("model.mpd")
    print("ok")
