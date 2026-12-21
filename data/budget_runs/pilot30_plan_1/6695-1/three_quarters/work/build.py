"""A 76-piece Shell tanker with a shorter tank and simplified equipment."""
from brickagent import Assembly, ID, Pose, UP, move, spin


def build():
    model = Assembly("compact_shell_tanker")
    # Cab geometry retains the tall windscreen, printed doors and front grille.
    cab_parts = [('3020', 0, (70, -32, 0), (0, 0, 1, 0, 1, 0, -1, 0, 0)),
     ('3020', 0, (70, -40, -60), (0, 0, 1, 0, 1, 0, -1, 0, 0)),
     ('3020', 0, (70, -40, 40), (0, 0, 1, 0, 1, 0, -1, 0, 0)),
     ('3034', 0, (70, -48, -20), (0, 0, 1, 0, 1, 0, -1, 0, 0)),
     ('4211', 4, (70, -64, -60), (1, 0, 0, 0, 1, 0, 0, 0, 1)),
     ('3787', 0, (70, -64, 60), (1, 0, 0, 0, 1, 0, 0, 0, 1)),
     ('3829c01', 15, (70, -64, -70), (1, 0, 0, 0, 1, 0, 0, 0, 1)),
     ('3023b', 0, (40, -64, -20), (0, 0, 1, 0, 1, 0, -1, 0, 0)),
     ('3023b', 0, (100, -64, -20), (0, 0, 1, 0, 1, 0, -1, 0, 0)),
     ('3680c01', 0, (70, -64, 60), (1, 0, 0, 0, 1, 0, 0, 0, 1)),
     ('3023b', 0, (70, -80, -90), (-1, 0, 0, 0, 1, 0, 0, 0, -1)),
     ('3023b', 0, (70, -72, -90), (-1, 0, 0, 0, 1, 0, 0, 0, -1)),
     ('4070', 15, (40, -88, -90), (1, 0, 0, 0, 1, 0, 0, 0, 1)),
     ('4070', 15, (100, -88, -90), (1, 0, 0, 0, 1, 0, 0, 0, 1)),
     ('3010', 15, (70, -88, -10), (1, 0, 0, 0, 1, 0, 0, 0, 1)),
     ('3024', 46, (40, -78, -104), (0, 0, 1, 1, 0, 0, 0, 1, 0)),
     ('3024', 46, (100, -78, -104), (0, 0, 1, 1, 0, 0, 0, 1, 0)),
     ('3822p60', 15, (100, -88, -70), (1, 0, 0, 0, 1, 0, 0, 0, 1)),
     ('3821p60', 15, (40, -88, -70), (1, 0, 0, 0, 1, 0, 0, 0, 1)),
     ('4175', 0, (70, -88, -90), (1, 0, 0, 0, 1, 0, 0, 0, 1)),
     ('3823', 47, (70, -136, -70), (1, 0, 0, 0, 1, 0, 0, 0, 1)),
     ('4213', 15, (70, -144, -40), (1, 0, 0, 0, 1, 0, 0, 0, 1)),
     ('4214', 15, (70, -136, -10), (1, 0, 0, 0, 1, 0, 0, 0, 1))]
    for stem, color, position, rotation in cab_parts:
        model.add(stem, color=color, pose=Pose(rot=rotation, t=position))

    def put(stem, color, x, y, z, rotation=ID):
        return model.add(stem, color=color, pose=move(x, y, z) @ rotation)

    along = spin(UP, 90)
    opposite = spin(UP, -90)
    # Split the front red sill to reserve both long red plates for the tank.
    put("3023b", "red", 50, -64, -90)
    put("3023b", "red", 90, -64, -90)

    def wheels(z):
        axle = put("122c01", "black", 70, -32, z)
        # The offset-tread tire seats around each wheel with its deep face inward.
        # Use the physical rim seat; these legacy fixed labels differ from the rim geometry.
        put("4084", "black", 39, -26, z, opposite)
        put("4084", "black", 101, -26, z, along)

    wheels(-60)
    wheels(60)

    # Trailer spine is raised to join the tank floor and both axle supports.
    spine = put("3832", "black", 70, -64, 200, along)
    put("3795", "yellow", 70, -72, 100, along)
    put("3020", "yellow", 70, -72, 240, along)
    put("3023b", "yellow", 80, -72, 180, along)

    # Faceted yellow underside; a straight center section replaces the cabinet.
    for z in (60, 100, 140, 180, 220, 260):
        put("3660b", "yellow", 80, -96, z, along)
    for z in (60, 100, 220, 260):
        put("3660b", "yellow", 60, -96, z, opposite)
    put("3010", "yellow", 40, -96, 160, along)

    # Continuous red belt, including the two end faces.
    for x in (40, 100):
        put("3460", "red", x, -104, 120, along)
        put("3710", "red", x, -104, 240, along)
    for z in (50, 270):
        put("3023b", "red", 70, -104, z)

    for x in (40, 100):
        for z in (100, 220):
            put("3009", "white", x, -128, z, along)
    put("3004", "white", 70, -128, 50)
    put("3001", "white", 70, -128, 240, along)
    for z in (80, 160, 240):
        put("3037", "white", 80, -152, z, along)
        put("3037", "white", 60, -152, z, opposite)
    for z in (100, 220):
        put("4032a", "black", 70, -160, z)

    # Rear axle sits at the same height as the tractor's two axles.
    wheels(240)
    for y in (-40, -48):
        put("3022", "black", 70, y, 240)
    put("3787", "black", 70, -64, 240)
    for x, rotation, socket in ((60, opposite, 0), (80, along, 1)):
        holder = put("4081a", "black", x, -72, 290, rotation)
        model.attach("3024", to=holder.open[socket], by=("hole", 0), color="trans red")
    return model


if __name__ == "__main__":
    from brickagent import check
    model = build()
    check(model)
    model.write("model.mpd")
