"""A 78-piece yellow utility truck with a folding work basket.

Coordinates are in LDraw units. The retained silhouette uses the measured
cab, chassis, wheelbase, and equipment dimensions of the reference truck.
"""
from brickagent import Assembly, ID, Pose


# color, position, orientation matrix, part ID. +Y is down.
_LAYOUT = """
1 72 0 0 0 0 0 -1 0 1 0 1 0 0 2445.dat
1 4 0 -8 0 0 0 -1 0 1 0 1 0 0 3022.dat
1 15 0 -8 110 -1 0 0 0 1 0 0 0 -1 3023b.dat
1 15 0 -8 -110 -1 0 0 0 1 0 0 0 -1 3023b.dat
1 0 -20 -8 80 -1 0 0 0 1 0 0 0 -1 4488.dat
1 0 20 -8 80 1 0 0 0 1 0 0 0 1 4488.dat
1 0 -20 -8 -80 -1 0 0 0 1 0 0 0 -1 4488.dat
1 0 20 -8 -80 1 0 0 0 1 0 0 0 1 4488.dat
1 71 0 -16 0 0 0 -1 0 1 0 1 0 0 3029.dat
1 14 0 -40 -80 0 0 -1 0 1 0 1 0 0 3003.dat
1 14 0 -40 -110 0 0 -1 0 1 0 1 0 0 52501.dat
1 72 40 -40 -80 0 0 -1 0 1 0 1 0 0 50745.dat
1 72 -40 -40 -80 0 0 1 0 1 0 -1 0 0 50745.dat
1 14 0 -40 -50 0 0 -1 0 1 0 1 0 0 52501.dat
1 14 0 -40 -30 0 0 -1 0 1 0 1 0 0 52501.dat
1 14 0 -40 -10 0 0 -1 0 1 0 1 0 0 52501.dat
1 71 -20 -40 -50 -1 0 0 0 1 0 0 0 -1 47457.dat
1 71 20 -40 -50 -1 0 0 0 1 0 0 0 -1 47457.dat
1 72 -30 -40 50 -1 0 0 0 1 0 0 0 -1 3005.dat
1 72 30 -40 50 -1 0 0 0 1 0 0 0 -1 3005.dat
1 72 40 -40 80 0 0 -1 0 1 0 1 0 0 50745.dat
1 72 -40 -40 80 0 0 1 0 1 0 -1 0 0 50745.dat
1 0 0 -40 110 -1 0 0 0 1 0 0 0 -1 30414.dat
1 72 -50 -48 -80 0 0 1 0 1 0 -1 0 0 3710.dat
1 72 50 -48 -80 0 0 1 0 1 0 -1 0 0 3710.dat
1 0 0 -48 -110 1 0 0 0 1 0 0 0 1 30414.dat
1 14 0 -28 -128 1 0 0 0 0 -1 0 1 0 3795.dat
1 71 0 -28 -136 1 0 0 0 0 -1 0 1 0 3020.dat
1 47 -50 -38 -128 0 0 1 1 0 0 0 1 0 54200.dat
1 47 50 -38 -128 0 0 -1 -1 0 0 0 1 0 54200.dat
1 14 -40 -72 -110 1 0 0 0 1 0 0 0 1 3039.dat
1 14 0 -72 -110 1 0 0 0 1 0 0 0 1 3039.dat
1 14 40 -72 -110 1 0 0 0 1 0 0 0 1 3039.dat
1 14 50 -72 -90 1 0 0 0 1 0 0 0 1 3822.dat
1 14 -50 -72 -90 1 0 0 0 1 0 0 0 1 3821.dat
1 14 0 -20 128 1 0 0 0 0 1 0 -1 0 3795.dat
1 36 -30 -30 136 1 0 0 0 0 1 0 -1 0 3070b.dat
1 36 30 -30 136 1 0 0 0 0 1 0 -1 0 3070b.dat
1 72 0 -10 136 1 0 0 0 0 1 0 -1 0 6636.dat
1 72 0 -48 60 0 0 -1 0 1 0 1 0 0 3033.dat
1 40 0 -120 -90 1 0 0 0 1 0 0 0 1 4176.dat
1 14 -50 -72 -20 0 0 -1 0 1 0 1 0 0 3004.dat
1 14 50 -72 -20 0 0 -1 0 1 0 1 0 0 3004.dat
1 14 0 -72 -30 1 0 0 0 1 0 0 0 1 3010.dat
1 71 -20 -72 10 0 0 -1 0 1 0 1 0 0 3002.dat
1 4 20 -56 0 0 0 -1 0 1 0 1 0 0 3022.dat
1 14 20 -64 0 -1 0 0 0 1 0 0 0 -1 3176.dat
1 14 20 -72 0 -1 0 0 0 1 0 0 0 -1 3176.dat
1 14 0 -96 -10 -1 0 0 0 1 0 0 0 -1 3010.dat
1 40 0 -120 -10 1 0 0 0 1 0 0 0 1 30413.dat
1 14 -50 -120 -20 0 0 -1 0 1 0 1 0 0 3245a.dat
1 14 50 -120 -20 0 0 -1 0 1 0 1 0 0 3245a.dat
1 14 0 -136 -30 1 0 0 0 1 0 0 0 1 52031.dat
1 14 0 -128 -10 1 0 0 0 1 0 0 0 1 3666.dat
1 15 0 -136 -10 1 0 0 0 1 0 0 0 1 3666.dat
1 71 -40 -96 70 0 0 1 0 1 0 -1 0 0 4532.dat
1 15 -57 -92 94 -1 0 0 0 1 0 0 0 -1 4533.dat
1 71 -40 -96 130 0 0 1 0 1 0 -1 0 0 4532.dat
1 15 -57 -92 154 -1 0 0 0 1 0 0 0 -1 4533.dat
1 14 -50 -104 100 0 0 1 0 1 0 -1 0 0 6636.dat
1 14 -30 -104 100 0 0 1 0 1 0 -1 0 0 6636.dat
1 0 20 -84 30 -1 0 0 0 0 1 0 1 0 41532.dat
1 71 20 -114 100 0 0 -1 0 1 0 1 0 0 30388.dat
1 71 20 -74 180 0 0 -1 1 0 0 0 -1 0 30386.dat
1 15 20 -14 200 -1 0 0 0 1 0 0 0 -1 51858.dat
1 71 50 -3 -80 0 0 -1 0 1 0 1 0 0 6014a.dat
1 256 56 -3 -80 0 0 -1 0 1 0 1 0 0 6015.dat
1 71 -50 -3 -80 0 0 1 0 1 0 -1 0 0 6014a.dat
1 256 -56 -3 -80 0 0 1 0 1 0 -1 0 0 6015.dat
1 71 50 -3 80 0 0 -1 0 1 0 1 0 0 6014a.dat
1 256 56 -3 80 0 0 -1 0 1 0 1 0 0 6015.dat
1 71 -50 -3 80 0 0 1 0 1 0 -1 0 0 6014a.dat
1 256 -56 -3 80 0 0 1 0 1 0 -1 0 0 6015.dat
"""


def build():
    model = Assembly("reduced_repair_truck")
    cab_floor = warning_strip = front_panel = None
    for row in _LAYOUT.splitlines():
        if not row.strip():
            continue
        fields = row.split()
        stem, color = fields[14].removesuffix(".dat"), int(fields[1])
        occurrence = model.add(stem, color=color,
                               pose=Pose(tuple(map(float, fields[5:14])),
                                         tuple(map(float, fields[2:5]))))
        if stem == "3020":
            front_panel = occurrence
        if stem == "3003":
            cab_floor = occurrence
        if stem == "3666" and color == 15:
            warning_strip = occurrence

    model.attach("3829c01", color="blue", to=cab_floor.stud.near((-10, -40, -90)),
                 by=("hole", 0), orient=ID)
    for x in (-50, 30):
        model.attach("3069b", color="trans orange",
                     to=warning_strip.stud.near((x, -136, -10)),
                     by=("hole", 0), orient=ID)

    # Keep the characteristic ribbed grille within the same 78-part budget.
    grille_orientation = Pose((-1, 0, 0, 0, 0, 1, 0, 1, 0))
    for x in (-10, 30):
        model.attach("2412b", color="dark bluish grey",
                     to=front_panel.stud.near((x, -38, -136)),
                     by=("hole", 0), orient=grille_orientation)
    return model


if __name__ == "__main__":
    from brickagent import check
    truck = build()
    check(truck)
    truck.write("model.mpd")
