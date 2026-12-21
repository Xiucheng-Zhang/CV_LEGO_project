from brickagent import Assembly, ID, move, spin


def build():
    model = Assembly('Hermione simplified')
    # Compact uniform and display base.
    model.add('3958', color='black')
    model.add('3001', pose=move(0, -24, 0), color='dark bluish grey')
    model.add('3010', pose=move(0, -48, 10), color='light bluish grey')
    model.add('3004pz3', pose=move(0, -48, -10), color='light bluish grey')
    # Four side-stud bricks form a connected head and carry the face/hair.
    front = model.add('22885', pose=move(0, -88, -10), color='light bluish grey')
    left = model.add('22885', pose=move(-30, -88, 0) @ spin((0,1,0), 90), color='light bluish grey')
    right = model.add('22885', pose=move(30, -88, 0) @ spin((0,1,0), -90), color='light bluish grey')
    face = model.attach('3020', to=front.open[0], by=('hole', 3), orient=spin((1,0,0), 90), color='tan')
    for i in [1,7]:
        model.attach('98138pz1', to=face.stud[i], by=('tube', 0), color='black')
    model.attach('3020', to=left.open[0], by=('hole', 5), orient=spin((0,0,1), -90), color='reddish brown')
    model.attach('3020', to=right.open[0], by=('hole', 2), orient=spin((0,0,1), 90), color='reddish brown')
    back = model.add('22885', pose=move(0, -88, 10) @ spin((0,1,0), 180), color='light bluish grey')
    model.attach('3020', to=back.open[0], by=('hole', 3), orient=spin((0,1,0),180) @ spin((1,0,0),90), color='reddish brown')
    # Curved crown, with the longer side panels suggesting hanging hair.
    for support, hole in ((left, 2), (right, 3)):
        model.attach('15068', to=support.stud.near((support.stud[0].at[0], -88, -10)), by=('hole', hole), orient=ID, color='reddish brown')
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
