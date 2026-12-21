from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Miniature Toys R Us store')
    # Two adjoining paving plates are tied together by the store walls.
    front = model.add('3030', pose=move(0, 0, -40), color='black')
    model.add('3030', pose=move(0, 0, 40), color='black')
    sides = []
    for x in (-30, 30):
        sides.append(model.attach('3010', to=front.stud.near((x, 0, -30)),
                                  by=('hole', 0), orient=spin(UP, 90), color='white'))
    # The short back wall closes the white shell.
    model.add('3010', pose=move(0, -24, 50), color='white')
    # A yellow portal projects one stud beyond the blue facade.
    pillars = []
    for x in (-30, 30):
        pillars.append(model.attach('3005', to=front.stud.near((x, 0, -50)),
                                    by=('hole', 0), orient=ID, color='yellow'))
    model.attach('2431', to=pillars[0].stud[0], by=('hole', 0), orient=ID, color='yellow')
    model.add('3020', pose=move(0, -32, 20), color='white')
    model.add('3001', pose=move(0, -48, -20), color='blue')
    model.add('3001', pose=move(0, -56, 20), color='blue')
    # A high red sign band remains visible above the projecting entrance.
    for x in (-20, 20):
        model.add('32028', pose=move(x, -56, -30), color='red')
    for z in (-20, 20):
        model.add('87079', pose=move(0, -64, z), color='blue')
    for x in (-70, 70):
        model.attach('59900', to=front.stud.near((x, 0, -30)),
                     by=('tube', 0), orient=ID, color='green')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
