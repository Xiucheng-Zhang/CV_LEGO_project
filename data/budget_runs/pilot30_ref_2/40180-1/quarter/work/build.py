"""A 34-piece interpretation of the Bricktober Theater."""
import math

from brickagent import Assembly, ID, UP, move, spin, connectors


def build():
    model = Assembly("Bricktober Theater - compact")
    placed = []

    def seat(stem, color, x, y, z, turn=0):
        """Seat a grid-aligned part on an already built supporting stud."""
        rotation = spin(UP, turn) if turn else ID
        # Find an exact stud/hole match in the intended placement.
        for hole in connectors(stem, "hole"):
            a = math.radians(turn)
            hx, hy, hz = hole.at
            target = (x + hx * math.cos(a) - hz * math.sin(a),
                      y + hy,
                      z + hx * math.sin(a) + hz * math.cos(a))
            for support in placed:
                for stud in (*support.stud, *support.open):
                    if sum((u-v)**2 for u,v in zip(target, stud.at)) < 1e-6:
                        item = model.attach(stem, to=stud, by=("hole", hole.index),
                                            orient=rotation, color=color)
                        placed.append(item)
                        return item
        raise ValueError(f"No supporting stud for {stem} at {(x,y,z)}")

    base = model.add("3036", pose=move(-10, 0, -10) @ spin(UP, 90), color="black")
    placed.append(base)

    # Grey ground floor and glazed entrance.
    seat("3622", "dark bluish grey", -40, -24, 60)
    seat("3622", "dark bluish grey", 20, -24, 60)
    seat("32000", "dark bluish grey", -60, -24, 30, 90)
    seat("32000", "dark bluish grey", 40, -24, 30, 90)
    seat("3065", "trans clear", -10, -24, 0)

    # Projecting entrance canopy.
    seat("3020", "light bluish grey", -10, -32, -10)
    seat("3710", "white", -10, -40, -20)

    # Brickwork: staggered corners make a tall, hollow building envelope.
    for x in (-60, 40):
        seat("98283", "dark tan", x, -48, 10, 90)
    for x in (-50, 30):
        seat("98283", "dark tan", x, -48, 60)
    for x in (-60, 40):
        seat("98283", "dark tan", x, -72, 10, 90)
    for x in (-50, 30):
        seat("98283", "dark tan", x, -72, 60)
    for x in (-60, 40):
        seat("3065", "trans clear", x, -96, 10, 90)
    for x in (-30, 10):
        seat("98283", "dark tan", x, -96, 60)

    # Blue roof wings and a tiled rear roof close the top of the shell.
    seat("87079", "dark blue", -50, -104, 30, 90)
    seat("87079", "dark blue", 30, -104, 30, 90)
    seat("3068b", "dark blue", -10, -104, 50)
    seat("98283", "dark tan", -10, -56, 0)
    seat("3004", "medium blue", -10, -80, 0)
    jumper = seat("3794b", "medium blue", -10, -88, 0)
    sign = model.attach("87087", to=jumper.open[0], by=("hole", 0), orient=ID, color="white")
    model.attach("6091", to=sign.stud[0], by=("hole", 1), orient=ID, color="white")
    # The four-lamp blade sign is supported by the side-facing stud.
    blade = model.attach("3710", to=sign.open[0], by=("hole", 1),
                         orient=spin((0,0,1),90) @ spin((1,0,0),90), color="white")
    for stud in blade.stud:
        model.attach("6141", to=stud, by=("tube",0), color="trans yellow")
    # A small red carpet identifies the entrance.
    seat("3069b", "red", -10, -8, -40)
    return model


if __name__ == "__main__":
    from brickagent import check
    model = build()
    check(model)
    model.write("model.mpd")
