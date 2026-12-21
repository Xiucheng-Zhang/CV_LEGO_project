from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Reduced Super Soarer')
    turn = spin(UP, 90)
    back = spin(UP, 180)

    def seat(stem, color, support, xyz, orient=ID, below=False):
        """Attach at a planned grid position, selecting its coincident connector."""
        probe = Assembly('probe').add(stem, pose=move(*xyz) @ orient)
        sources = probe.stud if below else probe.hole
        targets = support.hole if below else list(support.stud) + list(support.open)
        for source_index, source in enumerate(sources):
            for target in targets:
                if sum((a-b)**2 for a, b in zip(source.at, target.at)) < 1e-6:
                    return model.attach(stem, to=target,
                                        by=('stud' if below else 'hole', source_index),
                                        orient=orient, color=color)
        raise ValueError(f'No seated connector for {stem} at {xyz}')

    # Overlapping long plates retain a continuous narrow yellow fuselage.
    front = model.add('3832', color='yellow', pose=move(0, 0, -60) @ turn)
    rear = seat('3832', 'yellow', front, (0, -8, 60), turn)
    spar = seat('3832', 'yellow', front, (0, 8, 0), below=True)

    cockpit = seat('3020', 'black', front, (0, -8, -100), turn)
    nose = seat('44728', 'white', front, (0, -8, -150))
    model.attach('3942b', to=nose.open[0], by=('hole', 1),
                 orient=spin((1, 0, 0), 90), color='black')
    seat('30602', 'trans brown', cockpit, (0, -8, -120))
    seat('30602', 'trans brown', cockpit, (0, -8, -80), back)

    # Main wings, dark trailing edges, and white outer tips.
    right = seat('50304', 'yellow', spar, (100, 0, -10), turn)
    left = seat('50305', 'yellow', spar, (-100, 0, -10), spin(UP, -90))
    seat('4162', 'dark blue', right, (100, -8, 10))
    seat('4162', 'dark blue', left, (-100, -8, 10))
    seat('43723', 'white', right, (180, 8, -10), below=True)
    seat('43722', 'white', left, (-180, 8, -10), below=True)
    for x in (-10, 10):
        seat('4162', 'white', rear, (x, -16, 40), turn)
    for x in (-60, 60):
        seat('3660b', 'light bluish grey', spar, (x, 16, -10), below=True)

    # Small tailplanes and a two-level swept fin.
    tail = seat('2419', 'yellow', rear, (0, -16, 150))
    seat('2431', 'dark blue', tail, (-40, -24, 170))
    seat('2431', 'dark blue', tail, (40, -24, 170))
    j1 = seat('3794b', 'white', tail, (0, -24, 130))
    j2 = seat('3794b', 'white', tail, (0, -24, 150))
    lower = seat('3040b', 'yellow', j1, (0, -48, 130))
    aft = seat('3665b', 'yellow', j2, (0, -48, 150), back)
    upper = seat('3040b', 'yellow', lower, (0, -72, 150))
    capbase = model.attach('3005', to=aft.open[0], by=('hole', 0),
                          orient=ID, color='yellow')
    seat('54200', 'trans red', upper, (0, -72, 150))
    seat('54200', 'trans red', capbase, (0, -72, 170), back)

    # Rear-facing twin exhausts, each attached to two rows of the bracket.
    exhaust = seat('93274', 'black', rear, (0, 0, 150), back, below=True)
    for index in (1, 3):
        model.attach('3941', to=exhaust.open[index], by=('hole', 0),
                     orient=spin((1, 0, 0), -90), color='dark bluish grey')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
