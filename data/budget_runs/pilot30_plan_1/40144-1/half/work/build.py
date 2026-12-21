from brickagent import Assembly, ID, UP, move, spin


def build():
    m = Assembly('Reduced Toys R Us store')

    def put(part, color, x, y, z, turn=0):
        return m.add(part, color=color, pose=move(x, y, z) @ spin(UP, turn))

    # Two adjoining base plates; the facade and side walls bridge their seam.
    put('3030', 'black', 10, 0, 50)
    put('3030', 'black', 10, 0, -30)
    for x in (-80, 100):
        put('32000', 'white', x, -24, 50, 90)
        put('3005', 'white', x, -24, 20)
    put('3005', 'white', 80, -24, 80)
    put('2877', 'dark bluish grey', -50, -24, 80, 180)
    put('3010', 'white', 10, -24, 80)
    for x in (-70, 90):
        put('3020', 'white', x, -32, 50, 90)
    put('3795', 'white', 10, -32, 70)
    # Continuous blue belt, then the white upper side and rear walls.
    put('3023b', 'blue', 10, -40, 80)
    for x in (-80, 100):
        put('3023b', 'blue', x, -40, 50, 90)
        put('3010', 'white', x, -64, 50, 90)
    for x in (-50, 70):
        put('3710', 'blue', x, -40, 80)
    for x in (-30, 50):
        put('3010', 'white', x, -64, 80)
        put('3010', 'tan', x, -56, 60)
    # Front wall and projecting red fascia.
    for x in (-60, 80):
        put('3004', 'blue', x, -24, 10, 90)
    for x in (-50, 70):
        put('3023b', 'blue', x, -32, 0)
    put('3666', 'blue', 10, -40, 0)
    put('2420', 'blue', -60, -40, 20, 180)
    put('2420', 'blue', 80, -40, 20, 90)
    for x in (-60, 80):
        put('3023b', 'blue', x, -48, 10, 90)
    for x in (-30, 10, 50):
        put('32028', 'red', x, -48, 0)
    for x in (-30, 50):
        put('3710', 'blue', x, -56, 0)
    # Blue cap, with a smooth tiled roof and side-mounted front sign.
    front = put('30414', 'blue', 10, -80, 0)
    put('30414', 'blue', 10, -80, 60)
    for x in (-50, 70):
        put('3001', 'blue', x, -80, 30, 90)
    for x in (-30, 50):
        for z in (10, 50):
            put('87079', 'blue', x, -88, z)
    m.attach('2431', to=front.open[0], by=('hole', 0), color='blue')
    # Yellow portal and glazed red door.
    for x in (-20, 40):
        put('3024', 'yellow', x, -8, -20)
        put('3005', 'yellow', x, -32, -20)
    put('2431', 'yellow', 10, -40, -20)
    put('3023b', 'red', 10, -8, -20)
    for y in (-16, -24):
        put('3023b', 'trans clear', 10, y, -20)
    put('3069b', 'red', 10, -32, -20)
    for z in (-40, -60):
        put('3069b', 'tan', 10, -8, z)
    for x in (-60, 80):
        put('3623', 'green', x, -8, -60)
    for x in (-80, 100):
        pot = put('6141', 'reddish brown', x, -8, 0)
        m.attach('59900', to=pot.stud[0], by=('tube', 0), orient=ID, color='green')
    put('64644', 'black', 100, -48, -60)
    for y in (-8, -16):
        put('6141', 'pearl silver', 80, y, -20)
    put('98138', 'pearl silver', 80, -24, -20)
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
