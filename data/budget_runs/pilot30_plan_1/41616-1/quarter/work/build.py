from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Hermione reduced')
    def add(part, xyz, color, orient=ID):
        return model.add(part, pose=move(*xyz) @ orient, color=color)

    add('3958', (0, 0, 0), 'black')
    add('3010pzl', (0, -24, -30), 'dark bluish grey')
    add('3010pzl', (0, -24, -10), 'dark bluish grey', spin(UP, 180))
    add('3004pz3', (0, -48, -30), 'light bluish grey')
    sleeves = []
    for x, yaw in [(-30, -90), (30, 90)]:
        sleeves.append(add('11211', (x, -48, -20), 'light bluish grey', spin(UP, yaw)))
    add('3031', (0, -56, 0), 'light bluish grey')
    hands = []
    for sleeve, angle, hole in zip(sleeves, [-90, 90], [1, 0]):
        hands.append(model.attach('11476', to=sleeve.open.near((0, -38, -30)), by=('hole', hole), orient=spin((0, 0, 1), angle), color='tan'))
    model.attach('30374', to=hands[0].clip[0], by=('bar', 0), color='dark brown', slide=-20)

    for z, yaw in [(-30, 0), (30, 180)]:
        for x in [-20]:
            add('22885', (x, -96, z), 'light bluish grey', spin(UP, yaw))
    for x, yaw in [(-30, -90), (30, 90)]:
        add('22885', (x, -96, 0), 'light bluish grey', spin(UP, yaw))

    front = spin((1, 0, 0), 90)
    face = add('92593', (0, -66, -48), 'tan', front)
    for x in [-30, 30]:
        model.attach('98138pz1', to=face.stud.near((x, -66, -48)), by=('tube', 0), orient=front, color='black')
    forehead = add('3710', (0, -86, -48), 'tan', front)
    for x in [-30, 10]:
        model.attach('15068', to=forehead.stud.near((x, -86, -48)), by=('hole', 1), orient=front @ spin(UP, 180), color='reddish brown')

    for x, angle in [(-48, -90), (48, 90)]:
        side_orient = spin((0, 0, 1), angle) @ spin(UP, 90)
        sheet = add('3020', (x, -76, 0), 'reddish brown', side_orient)
        model.attach('15068', to=sheet.stud.near((x, -66, 10)), by=('hole', 3 if x < 0 else 2), orient=side_orient @ spin(UP, 0 if x < 0 else 180), color='reddish brown')
    rear_orient = spin((1, 0, 0), -90)
    rear = add('3020', (0, -76, 48), 'reddish brown', rear_orient)
    for x in [-30, 30]:
        model.attach('11477', to=rear.stud.near((x, -66, 48)), by=('hole', 1), orient=rear_orient, color='reddish brown')
    add('87079', (0, -104, 0), 'black', spin(UP, 90))
    for x in [-20, 20]:
        for z in [-20, 20]:
            add('15068', (x, -96, z), 'reddish brown', spin(UP, -90 if x < 0 else 90))
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
