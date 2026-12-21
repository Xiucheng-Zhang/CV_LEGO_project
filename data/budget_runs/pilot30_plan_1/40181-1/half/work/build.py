"""A 54-piece miniature pizza restaurant."""
import math

from brickagent import Assembly, ID, UP, move, spin, connectors


def build():
    model = Assembly('Pizza restaurant')

    def seat(stem, color, parent, x, z, turn=0, hole=0):
        # Select an exact supporting stud, allowing plates to bridge windows.
        kind = 'hole' if connectors(stem, 'hole') else 'tube'
        h = connectors(stem, kind)[hole].at
        a = math.radians(turn)
        # UP is -Y: its positive rotation maps +X toward +Z.
        hx = math.cos(a) * h[0] - math.sin(a) * h[2]
        hz = math.sin(a) * h[0] + math.cos(a) * h[2]
        studs = parent.stud if len(parent.stud) else parent.open
        target = studs.near((x + hx, studs[0].at[1], z + hz))
        assert abs(target.at[0] - x - hx) < .01 and abs(target.at[2] - z - hz) < .01, (stem, x, z, target.at)
        return model.attach(stem, to=target, by=(kind, hole),
                            orient=spin(UP, turn) if turn else ID, color=color)

    base = model.add('3036', color='black', pose=move(-20, 0, -10) @ spin(UP, 90))
    # Four red strips support the complete ground-floor perimeter.
    left = seat('3710', 'red', base, -70, 30, 90)
    right = seat('3710', 'red', base, 30, 30, 90)
    front = seat('3710', 'red', base, -20, 0)
    back = seat('3710', 'red', base, -20, 60)

    gl = seat('98283', 'medium nougat', left, -70, 10, 90)
    gr = seat('98283', 'medium nougat', right, 30, 10, 90)
    bl = seat('32000', 'dark bluish grey', left, -70, 50, 90, hole=4)
    br = seat('32000', 'dark bluish grey', right, 30, 50, 90, hole=4)
    seat('15533', 'medium nougat', back, -20, 60)
    for x in (-50, -30, 10):
        seat('3005', 'trans clear', front, x, 0)
    seat('3005', 'medium nougat', front, -10, 0)

    fband = seat('3795', 'light bluish grey', gl, -20, -10, hole=1)
    bband = seat('3666', 'light bluish grey', bl, -20, 60)
    lintel = seat('3710', 'red', fband, -40, -20)

    # Upper masonry stands behind the projecting awning lintel.
    uf = seat('15533', 'medium nougat', fband, -40, 0)
    ur = seat('98283', 'medium nougat', fband, 20, 0)
    ulb = seat('98283', 'medium nougat', bband, -70, 50, 90, hole=1)
    urb = seat('98283', 'medium nougat', bband, 30, 50, 90, hole=1)
    ubl = seat('98283', 'medium nougat', bband, -40, 60)
    ub = seat('98283', 'medium nougat', bband, 0, 60)

    tl = seat('98283', 'medium nougat', uf, -70, 10, 90)
    seat('98283', 'medium nougat', ur, 30, 10, 90)
    sign = seat('11211', 'red', uf, -40, 0)
    tbl = seat('98283', 'medium nougat', ulb, -70, 50, 90)
    seat('98283', 'medium nougat', urb, 30, 50, 90)
    seat('3005', 'medium nougat', ubl, -50, 60)
    seat('3005', 'medium nougat', ub, 10, 60)
    roof_front = seat('3795', 'light bluish grey', tl, -20, 10)
    roof_back = seat('3795', 'light bluish grey', tbl, -20, 50, hole=1)
    seat('3024', 'white', roof_front, -70, 0)
    seat('3024', 'white', roof_front, 30, 0)
    seat('61409b', 'dark bluish grey', roof_back, -40, 40, turn=90)
    model.attach('4150p02', to=sign.open[0], by=('hole', 1),
                 orient=spin((1, 0, 0), 90), color='yellow')

    # Canopy columns and four curved Italian-color stripes.
    for x in (-70, -10):
        model.attach('64644', to=base.stud.near((x, 0, -40)),
                     by=('tube', 0), orient=ID, color='black')
    for x, color in [(-70, 'green'), (-50, 'white'), (-30, 'red'), (-10, 'green')]:
        seat('11477', color, lintel, x, -30, hole=0)

    paving = seat('3666', 'light bluish grey', base, -20, -60)
    grass = seat('3623', 'green', base, -50, -80)
    for x in (-70, -30):
        seat('98138', 'orange', grass, x, -80)
    pole = model.attach('64644', to=grass.stud[1], by=('tube', 0), orient=ID, color='black')
    model.attach('4740', to=pole.open[0], by=('tube', 0), orient=ID, color='red')
    for x in (-50, -30):
        leaf = seat('33291', 'bright green', base, x, -40, turn=45)
        model.attach('6141', to=leaf.open[0], by=('tube', 0), orient=ID, color='yellow')
    bush = seat('33291', 'bright green', base, 30, -40, turn=45)
    model.attach('33291', to=bush.open[0], by=('tube', 0), orient=spin(UP, 45), color='bright green')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
