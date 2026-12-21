from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('Reduced Art Deco theater')
    base = model.add('3036', color='black', pose=spin(UP, 90))

    def on(part, support, point, color, orient=ID, by=('hole', 0)):
        return model.attach(part, to=support.stud.near(point), by=by, orient=orient, color=color)

    # Ground floor: four-stud-square shell and transparent entrance; open rear.
    left = on('3622', base, (-30, 0, -10), 'dark bluish grey', spin(UP, 90))
    right = on('3622', base, (30, 0, -10), 'dark bluish grey', spin(UP, 90))
    front = on('3065', base, (-10, 0, -30), 'trans clear')
    piers = [on('4070', base, (x, 0, -30), 'tan', by=('hole', 1)) for x in (-30, 30)]
    # Two plates bond the walls and form the intermediate floor.
    floor_front = on('3020', piers[0], (-30, -24, -30), 'light bluish grey', by=('hole', 1))
    floor_back = on('3020', left, (-30, -24, 10), 'light bluish grey')
    # Upper corners, windows, and rear masonry.
    upper_piers = [on('4070', floor_front, (x, -32, -30), 'tan', by=('hole', 1)) for x in (-30, 30)]
    windows = [on('3065', floor_back, (x, -32, 10), 'trans clear', spin(UP, 90), by=('hole', 2)) for x in (-30, 30)]
    rear = [on('98283', floor_back, (x, -32, 30), 'dark tan') for x in (-30, 10)]
    # Broad blue eaves leave a slot for the white tower.
    on('87079', upper_piers[0], (-30, -56, -30), 'dark blue', spin(UP, 90), by=('hole', 0))
    on('87079', upper_piers[1], (30, -56, -30), 'dark blue', spin(UP, 90), by=('hole', 1))
    on('3068b', rear[0], (-10, -56, 30), 'dark blue', by=('hole', 1))
    # White fin with a vertical four-bulb face.
    sign_low = on('87087', floor_front, (-10, -32, -30), 'white', spin(UP, 180))
    sign_high = on('87087', sign_low, (-10, -56, -30), 'white')
    face = model.attach('3710', to=sign_high.open[0], by=('hole', 2),
                        orient=spin((0, 0, 1), 90) @ spin((1, 0, 0), 90), color='white')
    for stud in face.stud:
        model.attach('6141', to=stud, by=('tube', 0), color='trans yellow')
    backing = on('3004', sign_high, (-10, -80, -30), 'medium blue', spin(UP, 90))
    model.attach('6091', to=backing.stud[0], by=('hole', 1), orient=ID, color='white')
    # Projecting canopy, carpet, and paired greenery.
    model.attach('2412b', to=floor_front.stud.near((-10, -32, -50)), by=('hole', 0),
                 orient=ID, color='white')
    on('3069b', base, (-10, 0, -50), 'red', spin(UP, 90), by=('hole', 2))
    for x in (-30, 30):
        pot = on('6141', base, (x, 0, -50), 'dark purple', by=('tube', 0))
        model.attach('33291', to=pot.stud[0], by=('tube', 0), color='bright green')
    for x in (-50, 30):
        on('3023b', base, (x, 0, -70), 'green')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
