"""Christmas train, reduced to 53 pieces.

Three cars, as in the original: a steam locomotive (red boiler, gold smokebox
door, chimney, cab with windows and a curved green roof), a tender with green
curved sides, and a passenger coach with four windows and a green roof. The tender
hangs on the locomotive's tow ball; a red drawbar plate pulls the coach. The cars
follow the original's gentle curve (15 degrees per car).

Every car rides on 2x2 wheel holders under car mudguards. A plate below the
mudguards spaces the holders one plate lower so the wheels clear the arches.
"""
import math

from brickagent import Assembly, Pose, check

ID = (1, 0, 0, 0, 1, 0, 0, 0, 1)
TURN = (-1, 0, 0, 0, 1, 0, 0, 0, -1)          # half turn about the vertical
QL = (0, 0, 1, 0, 1, 0, -1, 0, 0)             # quarter turns about the vertical
QR = (0, 0, -1, 0, 1, 0, 1, 0, 0)
NOSE = (1, 0, 0, 0, 0, -1, 0, 1, 0)           # studs facing forward (-Z)
FACE = (-1, 0, 0, 0, 0, 1, 0, 1, 0)           # forward-facing plates on the boiler
DISH = (0, 0, -1, -1, 0, 0, 0, 1, 0)


def yaw(degrees):
    c, s = math.cos(math.radians(degrees)), math.sin(math.radians(degrees))
    return Pose(rot=(c, 0, s, 0, 1, 0, -s, 0, c))


def _place(asm, records):
    placed = []
    for stem, colour, t, rot in records:
        part = asm.add(stem, pose=Pose(rot=rot, t=t), color=colour)
        if stem == "4600":  # a spoked wheel on each pin of the holder
            for side in (0, 1):
                asm.attach("93595", to=part.hinge[side], by=("hinge", 0), color="black")
        placed.append(part)
    return placed


def locomotive():
    loco = Assembly("locomotive")
    parts = _place(loco, [
        # chassis: spacer plate under two mudguards, wheel holders below
        ("3795", "red", (0, 16, 0), QL),
        ("60212", "red", (0, 0, -40), TURN),
        ("60212", "red", (0, 0, 40), TURN),
        ("4600", "black", (0, 24, -40), TURN),
        ("4600", "black", (0, 24, 40), TURN),
        ("3184", "black", (0, -8, 50), TURN),         # rear tow ball, carries the cab
        ("3710", "red", (0, -8, 30), ID),             # cross plate: cab front, boiler mount
        # cab
        ("60592c01", "red", (30, -56, 40), QR),
        ("60592c01", "red", (-30, -56, 40), QL),
        ("88930", "dark green", (-20, -56, 40), QL),
        ("88930", "dark green", (20, -56, 40), QR),
        # boiler on a bracket at the cab front, reaching over the front mudguard
        ("99207", "black", (0, -16, 30), ID),
        ("6143", "red", (0, -28, -8), NOSE),
        ("6143", "red", (0, -28, -32), NOSE),
        ("99780", "red", (0, -38, -40), FACE),        # chimney bracket
        ("15573", "red", (0, -60, -42), ID),
        ("3062b", "red", (0, -84, -42), ID),          # chimney
        ("4032a", "dark green", (0, -28, -48), FACE),
        ("18674", "white", (0, -28, -56), FACE),
        ("4740", "pearl gold", (0, -28, -64), DISH),  # smokebox door
    ])
    return loco, parts[5].ball[0]


DRAW_X = 10
COACH_STUD = 2


def tender():
    car = Assembly("tender")
    parts = _place(car, [
        ("3795", "white", (0, 0, 0), QL),
        ("3795", "white", (0, 16, 0), QL),            # spacer for the wheel holders
        ("3788", "red", (0, 0, -40), ID),
        ("3788", "red", (0, 0, 40), ID),
        ("4600", "black", (0, 24, -40), TURN),
        ("4600", "black", (0, 24, 40), TURN),
        ("63082", "black", (0, -8, -40), ID),         # front coupling socket
        ("6191", "dark green", (30, -32, 0), QR),
        ("6191", "dark green", (-30, -32, 0), QL),
    ])
    # drawbar to the coach, on one rear stud and already swung 15 degrees in line with the coach
    stud = parts[0].stud.near((DRAW_X, 0, 50))
    bar = car.attach("3710", to=stud, by=("hole", 3), orient=yaw(15) @ Pose(rot=QL), color="red")
    return car, parts[6].ball[0], bar.hole[0]


def coach():
    car = Assembly("coach")
    parts = _place(car, [
        ("3795", "red", (0, 16, 0), QL),              # floor, below the mudguards
        ("60212", "red", (0, 0, -40), ID),
        ("60212", "red", (0, 0, 40), ID),
        ("4600", "black", (0, 24, -40), TURN),
        ("4600", "black", (0, 24, 40), TURN),
        ("60592c01", "red", (30, -48, -20), QR),
        ("60592c01", "red", (30, -48, 20), QR),
        ("60592c01", "red", (-30, -48, 20), QL),
        ("60592c01", "red", (-30, -48, -20), QL),
        ("3020", "dark green", (20, -56, 0), QL),     # roof
        ("3020", "dark green", (-20, -56, 0), QL),
    ])
    return car, parts[1].stud[COACH_STUD]  # a front mudguard stud takes the drawbar


def build():
    model = Assembly("christmas_train")
    loco_def, loco_hitch = locomotive()
    loco = model.add(loco_def)
    tender_def, tender_front, tender_rear = tender()
    tend = model.attach(tender_def, to=loco.connector(loco_hitch), by=tender_front, orient=yaw(15))
    coach_def, coach_front = coach()
    model.attach(coach_def, to=tend.connector(tender_rear), by=coach_front, orient=yaw(30))
    return model


if __name__ == "__main__":
    m = build()
    check(m)
    m.write("model.mpd")
