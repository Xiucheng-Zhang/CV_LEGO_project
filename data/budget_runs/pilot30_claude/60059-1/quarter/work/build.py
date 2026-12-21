"""Logging truck, reduced to <= 46 pieces.

Most pieces keep the poses they have in the original model (taken verbatim from
original/model.mpd, shifted vertically where a supporting layer was removed);
the crane boom is attached through its hinge/clip connectors.
"""
from brickagent import UP, Assembly, Pose, check, spin

# (stem, color, x, y, z, rotation) from original/model.mpd
R0 = (1, 0, 0, 0, 1, 0, 0, 0, 1)
R180 = (-1, 0, 0, 0, 1, 0, 0, 0, -1)
RZ = (0, 0, -1, 0, 1, 0, 1, 0, 0)    # long axis along Z
RZ2 = (0, 0, 1, 0, 1, 0, -1, 0, 0)

COLORS = {0: "black", 2: "green", 14: "yellow", 47: "trans clear", 71: "light bluish grey",
          72: "dark bluish grey", 256: "rubber black", 148: "pearl dark grey", 1: "blue"}


def put(model, stem, color, x, y, z, rot=R0):
    return model.add(stem, pose=Pose(tuple(float(v) for v in rot), (float(x), float(y), float(z))),
                     color=COLORS.get(color, color))


BOOM1 = 70
BOOM2 = 290
HANDLE_AT = (-110, -190, -60)
HANDLE_ORIENT = spin(UP, -90)
CLAW_YAW = 270


def build():
    m = Assembly("logging_truck")

    # --- chassis -----------------------------------------------------------
    for z in (80, 0, -240):
        put(m, "4488", 0, -90, -4, z, R0)
        put(m, "4488", 0, -130, -4, z, R180)
    # wheels
    for z in (80, 0, -240):
        put(m, "6014a", 71, -60, 1, z, RZ)
        put(m, "87697", 256, -54, 1, z, RZ)
        put(m, "6014a", 71, -160, 1, z, RZ2)
        put(m, "87697", 256, -166, 1, z, RZ2)
    # spine: two 1x16 bricks
    put(m, "2465", 0, -120, -28, -80, RZ2)
    put(m, "2465", 0, -100, -28, -80, RZ2)

    # --- bed -----------------------------------------------------------------
    put(m, "3666", 2, -110, -36, 30)
    put(m, "3666", 2, -110, -36, -110)
    for x in (-160, -60):
        for z in (30, -110):
            put(m, "87617", 0, x, -50, z, RZ if x == -160 else RZ2)

    # --- cab -----------------------------------------------------------------
    put(m, "3032", 2, -110, -36, -260)
    put(m, "3822", 2, -60, -60, -290)
    put(m, "3821", 2, -160, -60, -290)
    put(m, "87544", 2, -160, -108, -220, RZ)
    put(m, "87544", 2, -60, -108, -220, RZ2)
    put(m, "87544", 2, -130, -108, -230)
    put(m, "87544", 2, -90, -108, -230)
    put(m, "4176", 47, -110, -108, -290)
    put(m, "3666", 0, -110, -116, -290)
    roof = put(m, "52031", 2, -110, -132, -230)
    # roof rack: lattice clipped flat onto a clip tile on the roof
    rack_clip = m.attach("2555", to=roof.stud.near((-80, -132, -230)), by=("hole", 0),
                         orient=spin(UP, -90), color="dark bluish grey")
    m.attach("92589", to=rack_clip.clip[0], by=("bar", 4), yaw=0, flip=False,
             color="pearl dark grey")

    # --- crane ---------------------------------------------------------------
    c1 = put(m, "3941", 14, -110, -52, 60)
    c2 = m.attach("3941", to=c1.stud[0], by=("hole", 0), color="yellow")
    ax = m.attach("32062", to=c2.cross[0], by=("axle", 0), align=((1, 0, 0), (0, 1, 0)),
                  slide=10, color="red")
    arm = m.attach("30552", to=ax.axle[0], by=("cross", 0), slide=13.5, flip=False, color="black")
    boom1 = m.attach("30387", to=arm.hinge[0], by=("hinge", 1), yaw=BOOM1, color="yellow")
    boom2 = m.attach("30387", to=boom1.hinge[0], by=("hinge", 1), yaw=BOOM2, color="yellow")
    tip = boom2.hole.near(HANDLE_AT)
    handle = m.attach("48336", to=tip, by=("stud", 0), orient=HANDLE_ORIENT, color="black")
    m.attach("92220", to=handle.bar[0], by=("clip", 0), yaw=CLAW_YAW, color="yellow")
    return m


if __name__ == "__main__":
    model = build()
    check(model)
