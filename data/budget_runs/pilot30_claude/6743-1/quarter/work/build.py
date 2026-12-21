from brickagent import Assembly, Pose, check

# Rotations (LDraw row-major), as used by the original model.
I = (1, 0, 0, 0, 1, 0, 0, 0, 1)
R180 = (-1, 0, 0, 0, 1, 0, 0, 0, -1)
RZ = (0, 0, 1, 0, 1, 0, -1, 0, 0)
RZM = (0, 0, -1, 0, 1, 0, 1, 0, 0)


def P(x, y, z, rot=I):
    return Pose(rot=tuple(float(v) for v in rot), t=(float(x), float(y), float(z)))


def build():
    m = Assembly("street speeder")
    add = lambda part, color, *pose: m.add(part, pose=P(*pose), color=color)

    # --- chassis: front base plate and the 6x8 floor / side sills ---
    add("3035", "light bluish grey", 0, 0, -120, RZM)
    add("3036", "light bluish grey", 0, -8, -60, R180)

    # --- wheels: bricks with pins carrying rims and tyres ---
    for x, z, rot in ((-30, 40, RZ), (30, 40, RZM), (30, -160, RZM), (-30, -160, RZ)):
        add("2458", "light bluish grey", x, -24, z, rot)
    for x, z in ((60, -160), (60, 40), (-60, 40), (-60, -160)):
        rot = RZ if x > 0 else RZM
        add("55981", "light bluish grey", x, -14, z, rot)
        add("30648", "rubber black", x, -14, z, rot)

    # --- rear section ---
    add("3001", "red", 0, -48, 40)
    add("3034", "green", 0, -56, 20, R180)
    rear = add("3034", "green", 0, -56, 60, R180)
    add("3034", "green", 0, -48, 80, R180)
    bumper = add("30414", "black", 0, -40, 70, R180)
    m.attach("3069b", to=bumper.open[1], by=("hole", 2), color="yellow",
             orient=P(0, 0, 0, (1, 0, 0, 0, 0, 1, 0, -1, 0)))
    add("3005", "green", -50, -72, 90)
    add("3005", "green", 50, -72, 90)
    add("4162", "green", 0, -80, 90, R180)

    # --- side wings, rear pillars, windscreen and roof ---
    add("41770", "green", -60, -64, 20, R180)
    add("41769", "green", 60, -64, 20, R180)
    add("41770", "green", -60, -64, -120, R180)
    add("41769", "green", 60, -64, -120, R180)
    add("4286", "green", -50, -88, -10, R180)
    add("4286", "green", 50, -88, -10, R180)
    add("58181", "trans clear", 0, -88, -70)
    add("3032", "light bluish grey", 0, -96, -40)

    # --- side panels behind the front wheels ---
    for x in (-50, 50):
        add("3004", "green", x, -56, -100, RZ)

    # --- front section ---
    add("3010", "light bluish grey", 0, -48, -170)
    add("3034", "green", 0, -56, -160, R180)
    add("3034", "green", 0, -48, -200, R180)
    front = add("30414", "black", 0, -40, -190)
    m.attach("3069b", to=front.open[1], by=("hole", 0), color="yellow",
             orient=P(0, 0, 0, (1, 0, 0, 0, 0, -1, 0, 1, 0)))
    for x, c in ((-30, "white"), (30, "white"), (-10, "light bluish grey"), (10, "light bluish grey")):
        add("50950", c, x, -72, -190)

    return m


if __name__ == "__main__":
    model = build()
    check(model)
    model.write("model.mpd")
