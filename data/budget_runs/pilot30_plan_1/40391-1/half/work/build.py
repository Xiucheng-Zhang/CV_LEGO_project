"""A reduced-piece First Order stormtrooper display plaque."""
from brickagent import Assembly, ID, UP, move, spin, connectors, compatible


def build():
    panel = Assembly('stormtrooper plaque')
    placed = []

    def put(stem, color, x, y, z, angle=0):
        """Seat grid parts by a matching connector whenever one is available."""
        rotation = spin(UP, angle)
        pose = move(x, y, z) @ rotation
        for kind, mate in [('hole', 'stud'), ('stud', 'hole')]:
            for source in connectors(stem, kind):
                point = pose(source.at)
                for existing in placed:
                    for target in getattr(existing, mate):
                        if sum((a-b)**2 for a, b in zip(point, target.at)) < 1e-8:
                            if compatible(target, source):
                                item = panel.attach(stem, to=target, by=source,
                                                    orient=rotation, color=color)
                                placed.append(item)
                                return item
        item = panel.add(stem, pose=pose, color=color)
        placed.append(item)
        return item

    # Four broad panels joined along both sides by the back frame.
    for z in (0, -80, -160, -240):
        put('3029', 'white', 0, 0, z)
    for x in (-110, 110):
        put('2465', 'white', x, 8, -120, 90)
    put('6111', 'white', 0, 8, -270)
    put('4477', 'white', 0, 8, 30)
    put('3710', 'light bluish grey', 0, 8, 10)
    hinges = [put('44301a', 'white', x, 16, 20, -90) for x in (-30, 30)]
    put('4477', 'white', 0, 24, 30)

    # The rear U-shaped leg: all joint poses are computed from connectors.
    elbows = []
    for i, hinge in enumerate(hinges):
        arm = panel.attach('30553', to=hinge.hinge[0], by=('hinge', 0),
                           orient=spin((1, 0, 0), 45) @ spin(UP, 180), color='white')
        axle = panel.attach('23948', to=arm.cross[0], by=('axle', 0),
                            orient=spin((1, 0, 0), 45) @ spin(UP, -90),
                            slide=-100, color='light bluish grey')
        rot = spin((1, 0, 0), 45)
        if i == 0:
            rot = rot @ spin(UP, -90)
        elbow = panel.attach('25214', to=axle.axle[0], by=('cross', 0 if i == 0 else 1),
                             orient=rot, slide=-102, color='white')
        elbows.append(elbow)
    panel.attach('32062', to=elbows[1].cross[0], by=('axle', 0),
                 orient=spin((1, 0, 0), 45), slide=12, color='red')

    # Red field remains visible around the white silhouette.
    for x in (-30, 30):
        put('26603', 'red', x, -8, 20)
    put('43723', 'red', 90, -8, 20, 90)
    put('43723', 'red', -100, -8, 10, 180)
    put('63864', 'red', 90, -8, -10, 180)
    put('63864', 'red', -70, -8, 10, 90)
    for x in (-100, 100):
        put('87079', 'red', x, -8, -60, 90)
    for x in (-110, 110):
        for z in (-130, -210):
            put('63864', 'red', x, -8, z, 90)
        put('3023b', 'red', x, -8, -260, 90)
    for x in (-60, 60):
        put('3031', 'red', x, -8, -220)
    put('4477', 'red', 0, -8, -270)

    # Thin concealed backing for the relief.
    for x in (-60, 60):
        put('3795', 'white', x, -8, -80, 90)
    put('3666', 'light bluish grey', 0, -8, -10)
    put('3034', 'dark turquoise', 0, -16, -140)
    put('3020', 'tan', 0, -8, -140)
    put('3020', 'tan', 0, -8, -220, 90)

    # Rounded crown and brow.
    put('30565', 'white', -60, -16, -20, 180)
    put('30565', 'white', 60, -16, -20, 90)
    put('87079', 'white', 0, -16, -20, 90)
    put('3832', 'white', 0, -16, -80)
    put('6636', 'white', 0, -24, -70)
    put('11477', 'white', 80, -16, -70, 90)
    put('11477', 'white', -80, -16, -70, -90)

    # Broad dark visor.
    for x in (-60, 60):
        put('51739', 'black', x, -24, -100)
    for x in (-40, 40):
        put('87079', 'black', x, -32, -100)

    # Central pointed shield above the dark cheek recesses.
    put('3020', 'tan', 0, -24, -140)
    put('3176', 'white', -60, -24, -140, -90)
    put('3176', 'white', 60, -24, -140, 90)
    for x in (-30, 30):
        put('11212', 'light bluish grey', x, -32, -150)
    for stem, x, angles in [('43722', -30, (-90, 90)), ('43723', 30, (90, -90))]:
        for z, angle in zip((-120, -160), angles):
            put(stem, 'white', x, -40, z, angle)
    put('65426', 'black', -80, -16, -200)
    put('65429', 'black', 80, -16, -200)
    for x in (-50, 50):
        put('3666', 'white', x, -16, -220, 90)
    put('87079', 'white', 0, -16, -240)
    put('6636', 'white', 0, -24, -270)
    put('63864', 'black', 10, -32, -210)
    for stem, x, angles in [('41769', -40, (-90, 90)), ('41770', 40, (90, -90))]:
        for z, angle in zip((-200, -240), angles):
            put(stem, 'white', x, -24, z, angle)
    put('24307', 'white', -100, -16, -240)
    put('24299', 'white', 100, -16, -240)
    for x in (-70, 70):
        put('98138', 'light bluish grey', x, -32, -230)

    model = Assembly('First Order stormtrooper — reduced')
    model.add(panel, pose=spin((1, 0, 0), 60))
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
