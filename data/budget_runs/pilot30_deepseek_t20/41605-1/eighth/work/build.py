"""Thanos, in fourteen pieces.

A grey-toned base plate carries the figure: gold boots, a dark blue outfit with
the printed gold collar, a small purple hand and a gold gauntlet with the six
coloured stones, and on top a big square purple head with two round black eyes
and a chin that juts forward.
"""

from brickagent import Assembly, move


def build():
    model = Assembly("thanos")

    base = model.add("3958", color="black", pose=move(0, -8, 0))
    boots = model.attach("3022", color="pearl gold", to=base.stud.near((-10, -8, -10)), by=("hole", 0))
    legs = model.attach("3022", color="dark blue", to=boots.stud[0], by=("hole", 0))
    hips = model.attach("3022", color="dark blue", to=legs.stud[0], by=("hole", 0))
    torso = model.attach("3010py0", color="dark blue", to=hips.stud[0], by=("hole", 1))

    jaw = model.attach("3020", color="medium lavender", to=torso.stud[0], by=("hole", 1))
    model.attach("98138pz0", color="black", to=jaw.stud[2], by=("tube", 0))
    model.attach("98138pz0", color="black", to=jaw.stud[4], by=("tube", 0))
    mid = model.attach("3020", color="medium lavender", to=jaw.stud[1], by=("hole", 0))
    top = model.attach("3020", color="medium lavender", to=mid.stud[0], by=("hole", 0))
    model.attach("3020", color="medium lavender", to=top.stud[0], by=("hole", 0))

    glove = model.attach("3022", color="pearl gold", to=base.stud.near((30, -8, -30)), by=("hole", 0))
    model.attach("3069bpzj", color="pearl gold", to=glove.stud[0], by=("hole", 0))
    model.attach("3023b", color="medium lavender", to=base.stud.near((-50, -8, -10)), by=("hole", 0))
    return model


if __name__ == "__main__":
    import brickagent as b

    m = build()
    print("bbox", b.measure(m))
    print(b.check(m))
    b.write(m, "model.mpd")
