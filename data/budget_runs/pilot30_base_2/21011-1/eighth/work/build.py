"""A 46-piece Brandenburg Gate, retaining five passages and both pavilions."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Brandenburg Gate')
    turn = spin(UP, 90)

    # Two broad paving slabs, tied together underneath by a long black plate.
    base_l = model.add('3033', color='dark bluish grey', pose=move(-100, 0, 0))
    base_r = model.add('3033', color='dark bluish grey', pose=move(100, 0, 0))
    model.add('2445', color='black', pose=move(0, 8, 0))

    def atop(stem, support, target, source=0, orient=ID, color='tan', kind='stud'):
        return model.attach(stem, to=getattr(support, kind).near(target),
                            by=('hole', source), orient=orient, color=color)

    # Six piers, with the wider ceremonial passage in the middle.
    piers = []
    for x in (-110, -70, -30, 30, 70, 110):
        base = base_l if x < 0 else base_r
        lower = atop('3245a', base, (x, 0, -10), orient=turn)
        upper = atop('3245a', lower, (x, -48, -10), orient=turn)
        piers.append(upper)

    # Continuous entablature and attic, with a copper-green roof.
    roofs = []
    for i in (0, 3):
        cornice = atop('3795', piers[i], ([-110, 30][i // 3], -96, -10), source=1 if i == 0 else 3)
        attic = atop('2456', cornice, ([-110, 10][i // 3], -104, -10))
        roofs.append(attic)
    for x in (-110, -70, -30, 10, 50, 90):
        roof = roofs[0 if x < 0 else 1]
        atop('3069b', roof, (x, -128, -10), color='sand green')

    # Spindled fences compress each pavilion's colonnade into two pieces.
    for x, base in ((-160, base_l), (160, base_r)):
        front = atop('30055', base, (x - 30, 0, -10))
        atop('30055', base, (x - 30, 0, 10))
        cap = atop('3020', front, (x - 30, -48, -10), kind='open')
        outer = -30 if x < 0 else 30
        for dx in (-30, -10, 10, 30):
            if dx != outer:
                atop('3069b', cap, (x + dx, -56, -10), orient=turn, color='sand green')
            else:
                for z in (-10, 10):
                    atop('54200', cap, (x + dx, -56, z),
                         orient=ID if z < 0 else spin(UP, 180), color='sand green')

    # A compact gray quadriga silhouette above the central gateway.
    chariot = atop('4733', roofs[0], (-10, -128, 10), color='light bluish grey')
    model.attach('6141', to=chariot.open[0], by=('tube', 0), orient=ID, color='light bluish grey')
    for x in (-30, 10):
        model.attach('4599a', to=roofs[0 if x < 0 else 1].stud.near((x, -128, 10)),
                     by=('tube', 0), orient=spin(UP, 180), color='light bluish grey')
    # A name tile on the front edge of the display base.
    atop('4162p07', base_l, (-70, 0, -50), color='black')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
