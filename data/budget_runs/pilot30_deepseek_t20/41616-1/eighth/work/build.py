"""Hermione Granger bust, redesigned to 16 pieces.

The original (127 pieces) is a bust: a 4x4 base, a short torso with the Gryffindor
tie print and a striped skirt, and a big brown-haired head whose face carries two
round eye tiles.  This rebuild keeps the reading of that model -- base, tie, tan
face with the two big round eyes, and a brown hair mass -- with a quarter of the
pieces:

  * 3031  4x4 plate                  base
  * 3001  2x4 brick                  torso
  * 3004pz3 1x2 brick, tie print     collar
  * 3010  1x4 brick                  back of the collar (gives the head two rows)
  * 22885 1x2x1.667 w/ side studs x2 the head wall; its front studs hold the face
  * 3020  2x4 plate, tan             the face (SNOT, eyes on its studs)
  * 98138pz1 round tile w/ eye x2    the eyes
  * 3020  2x4 plate, reddish brown x3 + 15068 curved slopes x4   the hair
"""

from brickagent import Assembly, at, check, parts


def build():
    m = Assembly("hermione")

    base = m.add("3031", color="light bluish grey")
    m.add("3001", pose=at(y=-3), color="dark bluish grey")           # torso
    tie = m.add("3004pz3", pose=at(y=-6, z=-0.5), color="light bluish grey")
    back = m.add("3010", pose=at(y=-6, z=0.5), color="light bluish grey")

    # Head: two side-stud bricks form the 4-wide front wall of the head.
    w1 = m.attach("22885", to=tie.stud[0], by=("hole", 2), color="light bluish grey")
    w2 = m.attach("22885", to=tie.stud[1], by=("hole", 0), color="light bluish grey")

    # The face is a plate turned on edge onto the wall's forward studs.
    face = m.attach("3020", to=w1.open[2], by=("hole", 0), color="tan")
    m.attach("98138pz1", to=face.stud.near((-30, -78, -28)), by=("tube", 0), color="black")
    m.attach("98138pz1", to=face.stud.near((30, -78, -28)), by=("tube", 0), color="black")

    # Hair: a brown slab behind the wall, topped with curved slopes.
    b0 = m.attach("3020", to=back.stud.near((-30, -48, 10)), by=("hole", 0), color="reddish brown")
    b1 = m.attach("3020", to=b0.stud.near((-30, -56, 10)), by=("hole", 0), color="reddish brown")
    b2 = m.attach("3020", to=b1.stud.near((-30, -64, 10)), by=("hole", 0), color="reddish brown")
    m.attach("15068", to=b2.stud.near((-30, -72, 10)), by=("hole", 2), color="reddish brown")
    m.attach("15068", to=b2.stud.near((10, -72, 10)), by=("hole", 2), color="reddish brown")
    m.attach("15068", to=w1.stud[0], by=("hole", 2), color="reddish brown")
    m.attach("15068", to=w2.stud[0], by=("hole", 2), color="reddish brown")
    return m


if __name__ == "__main__":
    model = build()
    for p in parts(model):
        print(p.stem, p.color, p.pos)
    check(model)
