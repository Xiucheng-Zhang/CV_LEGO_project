from brickagent import Assembly, ID, UP, at, move, spin


def build():
    model = Assembly('Six wheel radar rover')
    # Longitudinal chassis rails, tied by the white deck and cabin floor.
    rails = []
    for x in (-50, 50):
        rail = model.add('3895', color='black', pose=move(x, 0, 30) @ spin(UP, 90))
        rails.append(rail)
        for z in (-50, 30, 110):
            socket = rail.socket.near((x, 10, z))
            pin = model.attach('3749', to=socket, by=('pin', 0),
                               orient=ID if x > 0 else spin(UP, 180), color='light grey')
            rim = model.attach('3482', to=pin.axle[0], by=('cross', 0),
                               orient=spin(UP, -90 if x < 0 else 90), slide=-1.25, color='light grey')
            model.attach('3483', to=rim.fixed[0], by=('fixed', 0), color='rubber black')
    # The printed fenders also support the deck above the tires.
    grilles = []
    for x in (-50, 50):
        grilles.append(model.add('3010p04', pose=move(x, -24, -30) @ spin(UP, -90 if x < 0 else 90), color='white'))
    deck = model.attach('3034', to=grilles[0].stud.near((-50, -24, -60)),
                        by=('hole', 2), orient=ID, color='white')
    floor = model.add('3036', pose=move(0, -32, 70) @ spin(UP, 90), color='blue')
    model.attach('3939', to=deck.stud.near((-50, -32, -60)), by=('hole', 4), orient=ID,
                 color='trans dark blue')
    # Three tall frames form the cabin; the back remains open.
    model.add('4033', pose=move(0, -104, 0), color='blue')
    for x in (-50, 50):
        model.add('4033', pose=move(x, -104, 50) @ spin(UP, -90 if x < 0 else 90), color='blue')
    roof = model.add('3036', pose=move(0, -112, 70) @ spin(UP, 90), color='trans yellow')
    # Radar faces across the rover, just like the original.
    for z in (20, 120):
        mount = model.attach('4070', to=roof.stud.near((-10, -112, z)), by=('hole', 1),
                             orient=spin(UP, -90), color='light grey')
        mast = model.attach('3710', to=mount.open[0], by=('hole', 0),
                            orient=spin((0, 0, 1), -90), color='light grey')
        dish = model.attach('3960', to=mast.hole[3], by=('stud', 0),
                            color='light grey')
        model.attach('3062b', to=dish.tube[0], by=('open', 0), color='trans green')
    for x in (-40, 40):
        bracket = model.attach('3956', to=floor.hole.near((x + 10, -24, 130)),
                               by=('stud', 0), orient=spin((1, 0, 0), 90) @ spin(UP, 180),
                               color='white')
        model.attach('3943b', to=bracket.hole[5], by=('stud', 2),
                     orient=spin((1, 0, 0), 90), color='black')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
