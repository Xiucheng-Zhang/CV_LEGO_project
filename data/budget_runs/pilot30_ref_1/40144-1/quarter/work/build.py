from brickagent import Assembly, UP, move, spin


def build():
    model = Assembly('Reduced Bricktober toy store')
    def put(part, color, x, y, z, turn=0):
        return model.add(part, color=color, pose=move(x,y,z) @ spin(UP,turn))

    # Two original foundation plates, joined by the side-wall bricks.
    put('3030', 'black', 10, 0, 50)
    put('3030', 'black', 10, 0, -30)
    for x in (-80,100):
        put('59900', 'green', x, -24, -20)

    # Open lower windows, continuous upper white walls, and broad ledges.
    for x in (-80,100):
        put('3010', 'white', x, -56, 50, 90)
    for x in (-30,50):
        put('3010', 'white', x, -56, 80)
    for x in (-70,90):
        put('3020', 'white', x, -32, 50, 90)
    put('3795', 'white', 10, -32, 70)
    for x in (-80,100):
        put('32000', 'white', x, -24, 10, 90)
    put('3010', 'white', 10, -24, 80)
    for x in (-60,80):
        put('3004', 'blue', x, -56, 10, 90)

    # Blue parapet and smooth, eight-stud-wide roof.
    for x in (-50,70):
        put('3001', 'blue', x, -80, 30, 90)
    front = put('30414', 'blue', 10, -80, 0)
    put('30414', 'blue', 10, -80, 60)
    for x in (-30,50):
        for z in (10,50):
            put('87079', 'blue', x, -88, z)

    # Thin red rail below the blue parapet; plates close the facade above the door.
    for x in (-30,10,50):
        put('32028', 'red', x, -56, 0)
    for y in (-48,-40):
        put('3666', 'blue', 10, y, 0)

    # Yellow doorway and tan approach.
    for x in (-20,40):
        put('3005', 'yellow', x, -24, -20)
    put('2431', 'yellow', 10, -32, -20)
    put('3069b', 'tan', 10, -8, -40)
    model.attach('2431', to=front.open[0], by=('hole', 0),
                 orient=spin((1,0,0), 90), color='blue')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
