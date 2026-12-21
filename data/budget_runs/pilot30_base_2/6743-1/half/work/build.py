"""83-piece Street Speeder, with a lighter chassis and simplified trim."""
from brickagent import Assembly, Pose, move, spin, UP


# Exact rotations around the vertical axis in native LDraw coordinates.
R0 = (1, 0, 0, 0, 1, 0, 0, 0, 1)
R90 = (0, 0, -1, 0, 1, 0, 1, 0, 0)
R180 = (-1, 0, 0, 0, 1, 0, 0, 0, -1)
R270 = (0, 0, 1, 0, 1, 0, -1, 0, 0)


def build() -> Assembly:
    model = Assembly("Street Speeder - reduced")

    def add(stem, color, pos, rot=R0):
        return model.add(stem, color=color, pose=Pose(rot=tuple(rot), t=tuple(pos)))


    # Three overlapping plates form the chassis.
    add("3035", 71, (0, 0, 0), R90)
    add("3032", 71, (0, 0, -140), R90)
    add("3036", 71, (0, -8, -60), R180)

    # Four wheel pins, rims, and tyres retain the original wheelbase.
    add("2458", 71, (-30, -24, 40), R270)
    add("2458", 71, (30, -24, 40), R90)
    add("2458", 71, (30, -24, -160), R90)
    add("2458", 71, (-30, -24, -160), R270)
    add("55981", 71, (60, -14, -160), R270)
    add("30648", 256, (60, -14, -160), R270)
    add("55981", 71, (60, -14, 40), R270)
    add("30648", 256, (60, -14, 40), R270)
    add("55981", 71, (-60, -14, 40), R90)
    add("30648", 256, (-60, -14, 40), R90)
    add("55981", 71, (-60, -14, -160), R90)
    add("30648", 256, (-60, -14, -160), R90)

    # Hood support and the two bumper mounting bricks.
    add("3001", 4, (0, -48, -160))
    add("30414", 0, (0, -40, -190))
    add("30414", 0, (0, -40, 70), R180)
    add("3710", 0, (0, -8, 70), R180)
    add("3710", 71, (0, -16, 70), R180)
    add("3710", 0, (0, -8, -190), R180)
    add("3710", 71, (0, -16, -190), R180)

    # Rear deck.
    add("3034", 2, (0, -48, 80), R180)
    add("3034", 2, (0, -56, 60), R180)
    add("3034", 2, (0, -56, 20), R180)

    # White sills and green front side walls.
    add("3022", 15, (-60, -16, -100), R90)
    add("3022", 15, (60, -16, -100), R90)
    add("3034", 2, (0, -24, -100))
    add("3004", 2, (-60, -48, -90), R180)
    add("3004", 2, (60, -48, -90), R180)
    add("3660b", 2, (-60, -48, -110))
    add("3660b", 2, (60, -48, -110))
    add("3460", 2, (0, -56, -130), R180)

    # Bonnet platforms.
    add("3034", 2, (0, -56, -160), R180)
    add("3034", 2, (0, -48, -200), R180)

    # Tapered fenders.
    add("41770", 2, (-60, -64, 20), R180)
    add("41769", 2, (60, -64, 20), R180)
    add("41770", 2, (-60, -64, -120), R180)
    add("41769", 2, (60, -64, -120), R180)

    # Sloping windscreen, rear pillars, and striped roof.
    add("4286", 2, (-50, -88, -10), R180)
    add("4286", 2, (50, -88, -10), R180)
    add("58181", 47, (0, -88, -70))
    add("3032", 2, (0, -96, -40))
    add("2431", 15, (-30, -104, -40), R90)
    add("2431", 15, (30, -104, -40), R90)
    add("3068b", 71, (0, -104, -20), R90)
    add("3068b", 71, (0, -104, -60), R90)

    # Curved white and grey bonnet stripes.
    add("50950", 15, (-30, -72, -190))
    add("50950", 15, (30, -72, -190))
    add("50950", 71, (-10, -72, -190))
    add("50950", 71, (10, -72, -190))

    # Rear section of the bonnet and clear fender lights.
    add("3020", 0, (-20, -64, -120), R90)
    add("3020", 0, (20, -64, -120), R90)
    add("3023b", 47, (-70, -64, -180), R270)
    add("3023b", 47, (70, -64, -180), R270)
    add("3069b", 15, (-30, -72, -140), R270)
    add("3069b", 15, (30, -72, -140), R270)
    add("3068b", 71, (0, -72, -140), R270)

    # Full-width rear spoiler.
    add("3005", 2, (-50, -72, 90), R270)
    add("3005", 2, (50, -72, 90), R270)
    add("4162", 2, (0, -80, 90), R180)

    # The lower bumper spans the nose, with shaped silver corners.
    add("3460", 71, (0, -10, -208), (-1, 0, 0, 0, 0, 1, 0, 1, 0))
    add("3040b", 71, (-50, -10, -232), (0, 0, 1, 1, 0, 0, 0, 1, 0))
    add("3040b", 71, (50, -10, -232), (0, 0, -1, -1, 0, 0, 0, 1, 0))

    # Thin bumpers carry the lights and registration plates.
    add("3460", 2, (0,-30,-208), (-1,0,0,0,0,1,0,1,0))
    add("3020", 2, (0, -20, -216), (-1, 0, 0, 0, 0, 1, 0, 1, 0))
    add("3069b", 14, (0, -30, -224), (-1, 0, 0, 0, 0, 1, 0, 1, 0))
    for x in (-70,70):
        add("54200", 47, (x,-30,-208), (0,0,1 if x < 0 else -1,1 if x < 0 else -1,0,0,0,1,0))
    add("3460", 2, (0, -30, 88), (-1, 0, 0, 0, 0, -1, 0, -1, 0))
    add("3069b", 14, (0, -30, 96), (1, 0, 0, 0, 0, 1, 0, -1, 0))
    for x in (-50,50):
        add("6141", 57, (x,-30,96), (-1,0,0,0,0,-1,0,-1,0))

    # Restore the characteristic mirrors and white rear-deck stripes.
    add("4081b", 72, (-70, -56, -90), R270)
    add("4081b", 72, (70, -56, -90), R90)
    add("3623", 15, (-30, -64, 50), R270)
    add("3623", 15, (30, -64, 50), R270)
    for x in (-20,20):
        add("2412b", 0, (x,-10,-224), (-1,0,0,0,0,1,0,1,0))

    # Fixed side panels replace the multi-part hinged doors.
    for sign in (-1,1):
        holder = model.add("4070", color="reddish brown",
                           pose=move(sign*70,-32,-50) @ spin(UP,sign*90))
        model.attach("3068b", color="green", to=holder.open[0], by=("hole",3 if sign < 0 else 2),
                     orient=Pose(rot=(0,-sign,0,1,0,0,0,0,sign)))
    return model


if __name__ == "__main__":
    from brickagent import check
    check(build())
