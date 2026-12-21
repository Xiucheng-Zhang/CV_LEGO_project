"""A 14-piece reduction of the original white-and-blue racer."""

import math

from brickagent import Assembly, ID, UP, move, spin


def build():
    body = Assembly("Compact racer body")

    # The stepped underside of the nose bridges the two axle supports,
    # doing the work of both the bodywork and a separate chassis plate.
    front = body.add(
        "3700", pose=move(-10, 0, -20) @ spin(UP, 90),
        color="dark bluish grey",
    )
    nose = body.attach(
        "93589", to=front.open[0], by=("hole", 7),
        orient=ID, color="white",
    )
    rear = body.attach(
        "3701", to=nose.hole[0], by=("open", 0),
        orient=spin(UP, 90), color="dark bluish grey",
    )

    for bearing, socket in ((front, 0), (rear, 2)):
        axle = body.attach(
            "44294", to=bearing.socket[socket], by=("axle", 0),
            orient=ID, slide=10, color="light bluish grey",
        )
        for side in (-1, 1):
            rim = body.attach(
                "55982", to=axle.axle[0], by=("cross", 0),
                orient=spin(UP, 90 * side), slide=-50 * side,
                color="white",
            )
            body.attach(
                "89201", to=rim.fixed[0], by=("fixed", 0),
                color="rubber black",
            )

    body.attach(
        "61678", to=rear.open[3], by=("hole", 2),
        orient=spin(UP, 180), color="dark azure",
    )

    # Level both axles despite the nose's 24-LDU underside step.
    model = Assembly("Fourteen-piece racer")
    pitch = -math.degrees(math.atan2(24, 100))
    model.add(body, pose=spin((1, 0, 0), pitch))
    return model


if __name__ == "__main__":
    from brickagent import check

    model = build()
    check(model)
    model.write("model.mpd")
