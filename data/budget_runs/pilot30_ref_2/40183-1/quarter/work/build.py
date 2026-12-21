from brickagent import Assembly, ID, UP, connectors, move, spin


def build():
    """A compact town hall retaining the clock tower and columned entrance."""
    model = Assembly("Bricktober town hall - 38 pieces")
    placed = []

    def put(stem, color, x, y, z, rotation=ID):
        # Seat each grid-aligned piece on an existing stud.  The coordinates
        # describe the architectural courses; attach authors the actual joint.
        pose = move(x, y, z) @ rotation
        for hole in (*connectors(stem, "hole"), *connectors(stem, "tube")):
            point = pose(hole.at)
            for support in placed:
                for kind in ("stud", "open"):
                    for stud in getattr(support, kind):
                        if sum((a-b)**2 for a, b in zip(point, stud.at)) < 1e-8:
                            part = model.attach(stem, to=stud,
                                                by=(hole.type, hole.index),
                                                orient=rotation, color=color)
                            placed.append(part)
                            return part
        if placed:
            raise ValueError(f"No support for {stem} at {(x, y, z)}")
        part = model.add(stem, pose=pose, color=color)
        placed.append(part)
        return part

    put("3036", "black", 0, 0, -20, spin(UP, 90))

    # Grey plinth; broad floor plates cantilever one stud towards the entrance.
    for x in (-30, 30):
        put("3622", "light bluish grey", x, -24, 50)
        put("3021", "tan", x, -32, 40)
    for x in (-40, 40):
        put("3003", "tan", x, -56, 40)
    put("3065", "trans clear", 0, -56, 30)
    put("3004", "tan", 0, -56, 50)
    for x in (-30, 30):
        put("3021", "white", x, -64, 40)

    # Open windows between the corner piers reduce the upper-storey inventory.
    for x in (-50, 50):
        for z in (30, 50):
            put("3005", "tan", x, -88, z)
    put("3065", "trans clear", 0, -88, 30)
    put("3065", "trans clear", 0, -88, 50)
    for x in (-30, 30):
        put("3021", "white", x, -96, 40)

    for x in (-50, 50):
        for z in (30, 50):
            put("54200", "sand green", x, -96, z,
                spin(UP, -90 if x < 0 else 90))

    for x in (-30, 30):
        put("54200", "sand green", x, -96, 30,
            spin(UP, -90 if x < 0 else 90))

    # Two brick courses retain the original tall, narrow clock-tower silhouette.
    for z in (30, 50):
        put("3004", "tan", 0, -120, z)
    clock_wall = put("11211", "tan", 0, -144, 30)
    put("3004", "tan", 0, -144, 50)
    put("3022", "tan", 0, -152, 40)
    put("30367b", "light bluish grey", 0, -176, 40)
    model.attach("4150p03", to=clock_wall.open[0], by=("hole", 0),
                 orient=spin((1, 0, 0), 90) @ spin(UP, -90), color="white")

    # The single fence part supplies all four entrance columns.
    put("15332", "white", 0, -48, 10)
    for x in (-30, 30):
        put("54200", "sand green", x, -48, 10)
    for x in (-40, 40):
        put("3023b", "green", x, -8, -90)
    put("64644", "black", -50, -48, -90)
    return model


if __name__ == "__main__":
    from brickagent import check
    model = build()
    check(model)
    model.write("model.mpd")
