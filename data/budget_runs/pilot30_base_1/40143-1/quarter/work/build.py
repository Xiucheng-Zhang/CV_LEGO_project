"""A compact Bricktober bakery, retaining the facade and cafe terrace."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    m = Assembly('Bricktober Bakery — compact')

    def put(part, color, x, y, z, angle=0):
        return m.add(part, color=color, pose=move(x, y, z) @ spin(UP, angle))

    # Two original paving foundations. The floor plates bridge their seam.
    for x in (-20, 60):
        put('3035', 'black', x, 8, 10, 90)

    # Masonry and glazed shopfront; the bakery sign hangs above the entrance.
    for x in (-40, 20, 80):
        put('98283', 'sand green', x, -16, 60, 180)
    for x in (-50, 90):
        put('3005', 'sand green', x, -16, 20)
    put('3065', 'trans clear', 40, -16, 20)
    sign = put('11211', 'tan', 0, -48, 20)
    panel = m.attach('15573', to=sign.open[0], by=('hole', 0),
                     orient=spin((1, 0, 0), 90), color='dark bluish grey')
    m.attach('33125', to=panel.open[0], by=('hole', 0),
             orient=spin((1, 0, 0), 90) @ spin(UP, 90), color='dark orange')

    # Broad white floor slabs replace many individual window plates.
    for y in (-24, -56):
        put('3034', 'white', 20, y, 30)
        for x in (-20, 60):
            put('3710', 'white', x, y, 60)
        for x in (-40, 20, 80):
            put('4216', 'sand blue', x, y - 24, 60, 180)
        for x in (-50, 30, 90):
            put('4216', 'sand blue', x, y - 24, 30, 90)

    # Continuous cornice around the open roof well.
    for x in (-50, 90):
        put('3623', 'white', x, -88, 40, 90)
    put('3666', 'white', 20, -88, 20)
    put('3710', 'white', 0, -88, 60)
    put('3023b', 'white', 60, -88, 60)

    # Two tan-edged, black pitched roof sections.
    for x in (-20, 60):
        put('3020', 'dark tan', x, -96, 30)
        for dx in (-20, 20):
            put('85984', 'black', x + dx, -96, 20)
            put('85984', 'black', x + dx, -96, 40, 180)

    # Cafe terrace: greenery, umbrella table, seats, pavement and street lamp.
    lawn = put('3460', 'green', 20, 0, -60)
    table = m.attach('64644', to=lawn.stud[1], by=('tube', 0), orient=ID, color='tan')
    m.attach('4740', to=table.open[0], by=('tube', 0), orient=ID, color='dark tan')
    for index in (0, 2):
        m.attach('98138', to=lawn.stud[index], by=('tube', 0), orient=ID, color='dark red')
    m.attach('59900', to=lawn.stud[5], by=('tube', 0), orient=ID, color='green')
    put('3666', 'light bluish grey', 20, 0, -20)
    m.attach('64644', to=lawn.stud[7], by=('tube', 0), orient=ID, color='black')
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
