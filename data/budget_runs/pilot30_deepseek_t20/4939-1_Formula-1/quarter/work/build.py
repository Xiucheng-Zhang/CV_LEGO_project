"""A minimal yellow formula-style racer, rebuilt from LEGO set 4939 (Cool Cars)
using at most 33 pieces."""

from brickagent import Assembly, UP, at, spin, check, view


def build():
    m = Assembly("formula")

    # --- chassis floor pan: plate 4x8, 8 studs long along Z -------------------
    deck = m.add("3035", color="dark bluish grey", pose=at(y=0) @ spin(UP, 90))

    # --- four wheels: 1x2 brick with pin + rim + tyre ------------------------
    for sx, orient, tubes in ((1, spin(UP, 90), (-60, 40)), (-1, spin(UP, -90), (-40, 60))):
        for zz in tubes:
            holder = m.attach("2458", to=deck.tube.near((sx * 20, 8, zz)),
                              by=("stud", 0), orient=orient, color="light bluish grey")
            rim = m.attach("55981", to=holder.pin[0], by=("socket", 0), slide=14,
                           color="light bluish grey")
            m.attach("30648", to=rim.fixed[0], by=("fixed", 0), color="rubber black")

    # --- main body: yellow plates one plate above the floor pan --------------
    top = m.add("3795", color="yellow", pose=at(x=0, y=-1, z=0) @ spin(UP, 90))    # 2x6 top deck
    nose = m.add("3020", color="yellow", pose=at(x=0, y=-1, z=-5) @ spin(UP, 90))  # 2x4 nose
    m.add("3666", color="yellow", pose=at(x=1.5, y=-1, z=0) @ spin(UP, 90))        # side pod R
    m.add("3666", color="yellow", pose=at(x=-1.5, y=-1, z=0) @ spin(UP, 90))       # side pod L

    # --- front wing: left/right wing plates forming a wide wing --------------
    m.add("43723", color="yellow", pose=at(x=-1, y=-2, z=-5.5))
    m.add("43722", color="yellow", pose=at(x=1, y=-2, z=-5.5))

    # --- nose fairings --------------------------------------------------------
    m.add("54200", color="yellow", pose=at(x=1.5, y=0, z=-3.5))
    m.add("54200", color="yellow", pose=at(x=-1.5, y=0, z=-3.5))

    # --- cockpit: dark-red opening tile + yellow slope brick -----------------
    m.add("3068b", color="dark red", pose=at(x=0, y=-2, z=-3))
    m.add("3298", color="yellow", pose=at(x=0, y=-4, z=0.5))

    # --- rear wing: wide wing plate raised on a 1x4 brick pylon --------------
    pylon = m.add("3010", color="yellow", pose=at(x=0, y=-3, z=3.5))
    m.attach("41770", to=pylon.stud[2], by=("hole", 4), color="yellow")

    return m


if __name__ == "__main__":
    model = build()
    check(model)
    view(model, "view.png", az=30, el=25)
    view(model, "view_back.png", az=210, el=25)
