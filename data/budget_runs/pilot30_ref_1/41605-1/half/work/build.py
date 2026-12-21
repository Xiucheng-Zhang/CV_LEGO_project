"""53-piece Thanos: hollow head, printed face and armor, hinged gauntlet."""
from math import sqrt

from brickagent import Assembly, ID, Pose, UP, move, spin


def build():
    model = Assembly("Thanos reduced")

    def put(stem, color, x, y, z, rotation=ID):
        return model.add(stem, color=color, pose=move(x, y, z) @ rotation)

    front = Pose((1, 0, 0, 0, 0, -1, 0, 1, 0))
    left = Pose((0, 1, 0, 0, 0, -1, -1, 0, 0))
    right = Pose((0, -1, 0, 0, 0, 1, -1, 0, 0))

    # The original display plate supports two black boots with gold cuffs.
    put("3958", 0, 0, -8, 0)
    for x in (-20, 20):
        put("3023b", 0, -30 if x < 0 else 30, -16, 0, spin(UP, 90))
        put("3022", 297, x, -24, 0)
    put("3020", 0, 0, -32, 0)
    put("3020", 0, 0, -40, -20)

    # Chest and rear armor are joined through the hollow head's wall frame.
    put("3010", 272, 0, -64, 30)
    put("3010", 272, 0, -88, 30)
    shoulders = []
    for x, rotation in ((-10, spin(UP, -90)), (10, spin(UP, 90))):
        shoulders.append(put("11211", 4, x, -88, 0, rotation))
    put("3010py0", 272, 0, -88, -30)

    # Diagonal neck plates tie each arm and torso wall to a head side wall.
    put("3022", 297, 20, -96, -20)
    put("3022", 272, -20, -96, 20)
    for x in (-30, 30):
        put("3024", 297, x, -48, -30)
    put("3069b", 272, 0, -48, -30)
    for y in (-56, -64):
        put("3710", 272, 0, y, -30)

    # Six wall bricks support the full-sized head without a filled core.
    for y in (-136, -176):
        if y == -176:
            put("22885", 71, 0, y, -30)
            put("22885", 71, 0, y, 30, spin(UP, 180))
        put("22885", 71, -30, y, 0, spin(UP, -90))
        put("22885", 71, 30, y, 0, spin(UP, 90))
    for z in (-20, 20):
        put("3020", 30, 0, -184, z)

    face_plate = Pose((0, 0, 1, 1, 0, 0, 0, 1, 0))
    back_plate = Pose((0, 0, -1, 1, 0, 0, 0, -1, 0))
    for x in (-20, 20):
        put("3020", 30, x, -136, -48, face_plate)
        put("3020", 30, x, -136, 48, back_plate)
    put("87079", 30, 0, -156, -56, front)
    put("92593", 30, 0, -126, -56, front)
    put("2431pzi", 30, 0, -106, -56, front)
    for x in (-30, 30):
        put("98138pz0", 0, x, -126, -64, front)
    for y in (-156, -116):
        put("87079", 30, -48, y, 0, left)
        put("87079", 30, 48, y, 0, right)

    # Retain the original tilted hands and the printed Infinity Stones.
    for index, side in enumerate((-1, 1)):
        hinge_orientation = (
            left if side == -1 else Pose((0, -1, 0, 0, 0, -1, 1, 0, 0))
        )
        shoulder_orientation = Pose((0, -side, 0, 0, 0, 1, -side, 0, 0))
        shoulder = model.attach(
            "99206", to=shoulders[index].open[0], by=("hole", 2),
            orient=shoulder_orientation, color=15,
        )
        hinge = model.attach(
            "3937", to=shoulder.stud[1], by=("hole", 0),
            orient=hinge_orientation, color=0,
        )
        c = sqrt(3) / 2
        hand_orientation = Pose((0, -side*c, -side*.5, 0, -.5, c, -side, 0, 0))
        hand = model.attach(
            "6134", to=hinge.hinge[0], by=("hinge", 0),
            orient=hand_orientation, color=30,
        )
        if side == -1:
            for stud in (0, 1):
                model.attach(
                    "85984", to=hand.open[stud], by=("hole", 0),
                    orient=hand_orientation, color=30,
                )
        else:
            gauntlet_orientation = hand_orientation @ spin(UP, 90)
            bracket = model.attach(
                "99780", to=hand.open[2], by=("hole", 0),
                orient=gauntlet_orientation, color=0,
            )
            glove = model.attach(
                "3022", to=bracket.stud[0], by=("hole", 0),
                orient=gauntlet_orientation, color=297,
            )
            model.attach(
                "3069bpzj", to=bracket.open[0], by=("hole", 0), color=297,
            )
            model.attach(
                "2412b", to=glove.stud[1], by=("hole", 0),
                orient=gauntlet_orientation, color=297,
            )
            model.attach(
                "15070", to=glove.stud[0], by=("hole", 0),
                orient=hand_orientation, color=297,
            )
    return model


if __name__ == "__main__":
    from brickagent import check

    check(build())
