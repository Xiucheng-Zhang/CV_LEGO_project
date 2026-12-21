"""Space-police monster buggy, reduced to 18 pieces.

Layout (native LDraw frame, -Y up, front of the vehicle toward -Z):
  * chassis: 2x6 nose plate and 2x8 tail cross plate on the bottom layer, joined by a
    4x6 deck plate on top of both
  * front wheels on an 8L axle through a technic brick under the nose
  * rear wheels on two bricks-with-pin under the ends of the tail cross plate
  * blue cab: 1x4x3 window, a backward-facing 2x4 slope, then the hinge plate that
    carries the trans-red canopy sloping down over the front wheels
  * rear box: the two POLICE panels standing on the deck under a blue 4x6 roof
"""
from brickagent import Assembly, ID, UP, at, check, parts, spin

R90 = spin(UP, 90)
CAB_ROW = -10      # z of the cab's stud row on the deck


def build():
    m = Assembly("police_buggy")

    # --- chassis (y=0 is the top of the bottom-layer plates)
    nose = m.add("3795", pose=at(z=-3) @ R90, color="black")         # 2x6 along Z, z -120..0
    tail = m.add("3034", pose=at(z=5), color="black")                 # 2x8 along X, z 80..120
    deck = m.add("3032", pose=at(y=-1, z=2) @ R90, color="black")     # 4x6 along Z, z -20..100

    # --- front axle: technic brick hangs off the nose's front stud row (axle at z=-120)
    hub = m.attach("3700", to=nose.hole.near((10, 8, -110)), by=("open", 1),
                   orient=R90, color="black")
    axle = m.attach("3707", to=hub.socket[0], by=("axle", 0), slide=-10, color="black")
    for s in (-83.5, 83.5):
        m.attach("2515a", to=axle.axle[0], by=("socket", 0), slide=s, flip=(s < 0),
                 color="black")

    # --- rear wheels: bricks with pin hang off the tail plate's back row (axle at z=+120)
    for sx in (-1, 1):
        b = m.attach("2458", to=tail.hole.near((70 * sx, 8, 110)), by=("stud", (1 - sx) // 2),
                     orient=spin(UP, 90 * sx), color="black")
        m.attach("2515a", to=b.pin[0], by=("socket", 0), flip=False, color="black")

    # --- blue cab with the red canopy hinged on top
    window = m.attach("4033", to=deck.stud.near((-30, -8, CAB_ROW)), by=("hole", 0),
                      orient=ID, color="blue")
    slope = m.attach("3037", to=window.open.near((-30, -80, CAB_ROW)), by=("hole", 7),
                     orient=spin(UP, 180), color="blue")
    hinge = m.attach("4315", to=slope.stud.near((-30, -104, CAB_ROW)), by=("hole", 0),
                     orient=ID, color="black")
    m.attach("2507", to=hinge.hinge[0], by=("hinge", 0), yaw=0, color="trans red")

    # --- rear box: POLICE side panels (pattern facing outward) with a blue roof
    for sx, stem in ((-1, "2362ap53"), (1, "2362ap54")):
        m.attach(stem, to=deck.stud.near((30 * sx, -8, 80 + 10 * sx)), by=("hole", 0),
                 orient=spin(UP, -90 * sx), color="black")
    m.add("3032", pose=at(y=-11, z=6) @ R90, color="blue")            # z 60..180 on the panels
    return m


if __name__ == "__main__":
    model = build()
    for p in parts(model):
        print(p.stem, p.pos)
    check(model)
