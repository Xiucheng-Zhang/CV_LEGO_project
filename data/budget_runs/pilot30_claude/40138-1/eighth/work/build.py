from brickagent import Assembly, ID, UP, Pose, check, connectors, move, spin, view

RED = "red"
GREEN = "dark green"
BLACK = "black"
WHITE = "white"

ALONG_Z = spin(UP, 90)          # turns a part's native X length to run along Z
BOILER = spin((1, 0, 0), 90)    # lays a round brick on its side, studs facing -Z (forward)
STACK = Pose(rot=(-1, 0, 0, 0, 0, 1, 0, 1, 0), t=(0, 0, 0))  # bracket face up, on a boiler front


def put(asm, stem, targets, origin, orient=ID, color=None, kind="stud"):
    """Attach `stem` so that its origin lands at `origin` (assembly frame) with rotation
    `orient`, joining through the first source connector of `kind` that meets a target."""
    pose = move(*origin) @ orient
    for i, src in enumerate(connectors(stem, kind)):
        p = pose(src.at)
        for t in targets:
            if all(abs(a - b) < 0.5 for a, b in zip(p, t.at)):
                occ = asm.attach(stem, to=t, by=(kind, i), orient=orient, color=color)
                got = occ.pose.t
                assert all(abs(a - b) < 0.5 for a, b in zip(got, origin)), (stem, got, origin)
                return occ
    raise ValueError(f"no seat for {stem} at {origin}")


def wheelset(asm, targets, z):
    """Black 2x2 wheel holder with two wheels, its top at y=8, centred on z."""
    holder = put(asm, "4600", targets, (0, 8, z), color=BLACK)
    for i in range(2):
        asm.attach("93595", to=holder.hinge[i], by=("hinge", 0), color=BLACK)
    return holder


# Every car is built along Z with its front towards -Z; chassis tops at y=0 and the
# undersides at y=8, where the coupling plates join neighbouring cars.

def locomotive():
    a = Assembly("locomotive")
    base = a.add("3795", pose=ALONG_Z, color=RED)                        # 2x6, z -60..60
    wheelset(a, base.hole, -40)
    floor = put(a, "3031", base.stud, (0, -8, 20), ID, RED, kind="hole")  # 4x4, z -20..60
    # cab: two windows under a curved green roof
    wins = [put(a, "60592c01", floor.stud, (x, -56, 40), ALONG_Z, RED, kind="hole")
            for x in (-30, 30)]
    tops = wins[0].open + wins[1].open
    for x, rot in ((-20, spin(UP, -90)), (20, spin(UP, 90))):
        put(a, "88930", tops, (x, -56, 40), rot, GREEN, kind="hole")
    # boiler: a bracket at the cab front holds a round brick on its side
    bracket = put(a, "99207", floor.stud, (0, -16, -10), ID, BLACK, kind="hole")
    b1 = put(a, "6143", bracket.open, (0, -28, -48), BOILER, RED, kind="hole")
    # smokestack: an upturned bracket on the boiler front carries a red round brick
    stack = put(a, "99780", b1.stud, (0, -38, -56), STACK, RED, kind="hole")
    put(a, "3062b", stack.open, (10, -76, -58), ID, RED, kind="tube")
    rear = base.hole.near((10, 8, 50))
    return a, rear


def tender():
    a = Assembly("tender")
    base = a.add("3795", pose=ALONG_Z, color=WHITE)                       # 2x6, z -60..60
    for x in (10, -10):
        put(a, "6191", base.stud, (x, -32, 0), ALONG_Z, GREEN, kind="hole")
    front = base.hole.near((10, 8, -50))
    rear = base.hole.near((10, 8, 50))
    return a, front, rear


def coach():
    a = Assembly("coach")
    base = a.add("3034", pose=ALONG_Z, color=WHITE)                       # 2x8, z -80..80
    wheelset(a, base.hole, 60)
    floor = put(a, "3031", base.stud, (0, -8, 0), ID, RED, kind="hole")
    wins = [put(a, "60592c01", floor.stud, (x, -56, 0), ALONG_Z, RED, kind="hole")
            for x in (-30, 30)]
    tops = wins[0].open + wins[1].open
    for x in (-20, 20):
        put(a, "3020", tops, (x, -64, 0), ALONG_Z, GREEN, kind="hole")
    front = base.hole.near((10, 8, -70))
    return a, front


def couple(model, rear, angle):
    """A red 1x4 plate under the gap: it pivots on the last stud of the car ahead and its
    far two studs sit under the first two rows of the car behind."""
    return model.attach("3710", to=rear, by=("stud", 0),
                        orient=spin(UP, angle) @ ALONG_Z, color=RED)


def build():
    model = Assembly("christmas train")
    loco, loco_rear = locomotive()
    lo = model.add(loco)
    link1 = couple(model, lo.connector(loco_rear), -15)
    tend, t_front, t_rear = tender()
    te = model.attach(tend, to=link1.stud[2], by=t_front, orient=spin(UP, -15))
    link2 = couple(model, te.connector(t_rear), -30)
    car, c_front = coach()
    model.attach(car, to=link2.stud[2], by=c_front, orient=spin(UP, -30))
    return model


if __name__ == "__main__":
    m = build()
    check(m)
    view(m, "preview.png")
