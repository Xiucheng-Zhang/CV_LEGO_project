from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Compact street speeder')
    # A narrow chassis keeps the tyres clear of the bodywork.
    chassis = model.add('3035', color='light bluish grey', pose=spin(UP, 90))
    mounts = {}
    for x in (-30, 30):
        for z in (-80, 80):
            orient = spin(UP, -90 if x < 0 else 90)
            mount = model.add('2458', color='light bluish grey',
                              pose=move(x, -24, z) @ orient)
            mounts[x, z] = mount
            rim = model.attach('55981', to=mount.pin[0], by=('socket', 0),
                               color='light bluish grey')
            model.attach('30648', to=rim.fixed[0], by=('fixed', 0),
                         color='rubber black')
    # Long green rails bridge both axles and carry the cabin.
    rails = []
    for x in (-20, 20):
        rails.append(model.add('3034', color='green',
                               pose=move(x, -32, 0) @ spin(UP, 90)))
    deck = model.add('3032', color='green', pose=move(0, -40, 0))
    glass = model.attach('58181', to=deck.stud.near((-50, -40, -10)),
                         by=('hole', 0), orient=ID, color='trans clear')
    model.attach('3034', to=glass.stud[0], by=('hole', 2),
                 orient=ID, color='green')
    for x in (-10, 10):
        model.add('50950', color='white',
                  pose=move(x, -56, -50))
    model.add('2431', color='white', pose=move(0, -80, 30))
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
