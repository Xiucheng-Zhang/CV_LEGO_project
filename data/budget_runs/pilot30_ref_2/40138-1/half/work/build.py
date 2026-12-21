"""A reduced Christmas train: locomotive, sweets wagon and clerestory coach."""
from brickagent import Assembly, ID, UP, move, spin

TURN = spin(UP, 90)
RTURN = spin(UP, -90)
BACK = spin(UP, 180)
SIDE = spin((1, 0, 0), 90)


def put(a, stem, color, x=0, y=0, z=0, rotation=ID):
    return a.add(stem, color=color, pose=move(x, y, z) @ rotation)


def running_gear(a, z, mudguard="60212"):
    f = put(a, mudguard, "red", z=z)
    axle = a.attach("4600", to=f.hole[0], by=("stud", 0), orient=ID, color="black")
    for i in (0, 1):
        a.attach("93595", to=axle.bar[i], by=("clip", 0),
                 flip=bool(i), color="black")


def locomotive():
    a = Assembly("locomotive")
    put(a, "3795", "white", rotation=TURN)
    for z in (-40, 20, 60):
        running_gear(a, z)
    put(a, "3023b", "white", z=70)
    put(a, "3031", "red", y=-8, z=-20)
    put(a, "3710", "red", y=-8, z=30)
    for x in (-30, 30):
        put(a, "3023b", "red", x, -16, 40, TURN)
        put(a, "60592c01", "red", x, -64, 40, TURN)
    put(a, "3031", "red", y=-72, z=40)
    put(a, "88930", "dark green", -20, -72, 40, RTURN)
    put(a, "88930", "dark green", 20, -72, 40, TURN)

    # Sideways cylinders and the up-facing bracket carry the chimney.
    put(a, "3023b", "red", y=-16, z=30)
    put(a, "3023b", "red", y=-24, z=30)
    put(a, "99207", "black", y=-32, z=30)
    for z in (-8, -32):
        put(a, "6143", "red", y=-44, z=z, rotation=SIDE)
    # This matrix maps the native stud direction toward the front.
    from brickagent import Pose
    face = Pose((-1, 0, 0, 0, 0, 1, 0, 1, 0))
    put(a, "99780", "red", y=-54, z=-40, rotation=face)
    put(a, "3023b", "red", y=-34, z=-40, rotation=face)
    put(a, "4032a", "dark green", y=-44, z=-48, rotation=face)
    white = put(a, "18674", "white", y=-44, z=-56, rotation=face)
    dish = a.attach("4740", to=white.open[0], by=("tube", 0), color="pearl gold")
    a.attach("98138", to=dish.open[0], by=("tube", 0), color="trans clear")
    chimney = put(a, "15573", "red", y=-76, z=-42)
    a.attach("3062b", to=chimney.open[0], by=("tube", 0), color="red")

    front = put(a, "93274", "red", y=-16, z=-50)
    for x in (-10, 10):
        a.attach("61409b", to=front.open.near((x, -6, -64)), by=("hole", 0),
                 orient=face, color="black")
    for x in (-30, 30):
        a.attach("98138", to=front.open.near((x, -6, -64)), by=("tube", 0), color="trans clear")
    coupler = put(a, "63082", "black", y=-8, z=60, rotation=BACK)
    return a, coupler.ball[0]


def sweets_wagon():
    a = Assembly("sweets_wagon")
    put(a, "3795", "white", rotation=TURN)
    for z in (-40, 40):
        running_gear(a, z, "3788")
    for x in (-30, 30):
        put(a, "3710", "red", x, -8, 0, TURN)
        put(a, "6191", "dark green", x, -40, 0, TURN)
        put(a, "6141", "pearl gold", x, -8, 50)
    front = put(a, "3184", "black", y=-8, z=-50)
    back = put(a, "63082", "black", y=-8, z=40, rotation=BACK)
    put(a, "4865b", "red", y=-32, z=-50, rotation=BACK)
    put(a, "4865b", "red", y=-32, z=50)

    # Fixed sweets replace the original loose cargo.
    base = put(a, "3062b", "white", -10, -24, 10)
    r = a.attach("6141", to=base.open[0], by=("tube", 0), color="red")
    a.attach("6091", to=r.stud[0], by=("hole", 0), color="red", orient=ID)
    cup = put(a, "3062b", "white", 10, -24, -10)
    a.attach("15470", to=cup.open[0], by=("tube", 0), color="bright pink")
    return a, front.ball[0], back.ball[0]


def passenger_coach():
    a = Assembly("passenger_coach")
    put(a, "3034", "white", rotation=TURN)
    for z in (-40, 40):
        running_gear(a, z)
    for x in (-30, 30):
        put(a, "3666", "red", x, -8, 0, TURN)
        for z in (-20, 20):
            put(a, "60592c01", "red", x, -56, z, TURN)
    for x in (-20, 20):
        put(a, "3795", "red", x, -64, 0, TURN)
        for z in (-40, 40):
            put(a, "15068", "dark green", x, -64, z, TURN if x > 0 else RTURN)
    put(a, "3020", "red", y=-72)
    put(a, "3003", "red", y=-96)
    for x in (-30, 30):
        for y in (-80, -88):
            put(a, "3023b", "trans clear", x, y, 0, TURN)
    for x in (-20, 20):
        put(a, "15068", "dark green", x, -88, 0, TURN if x > 0 else RTURN)
    front = put(a, "3184", "black", y=-8, z=-70)
    put(a, "3710", "red", y=-8, z=70)
    for z in (-70, 70):
        put(a, "3633", "pearl gold", y=-32, z=z)
    for z in (-50, 50):
        put(a, "3023b", "dark green", y=-8, z=z)
        put(a, "3004", "dark green", y=-32, z=z)
        put(a, "3065", "trans clear", y=-56, z=z)
    return a, front.ball[0]


def build():
    model = Assembly("Christmas_train_105")
    engine, engine_back = locomotive()
    e = model.add(engine)
    wagon, wagon_front, wagon_back = sweets_wagon()
    w = model.attach(wagon, to=e.connector(engine_back), by=wagon_front,
                     orient=spin(UP, -15))
    coach, coach_front = passenger_coach()
    model.attach(coach, to=w.connector(wagon_back), by=coach_front,
                 orient=spin(UP, -30))
    return model


if __name__ == "__main__":
    from brickagent import check
    model = build()
    check(model)
    model.write("model.mpd")
