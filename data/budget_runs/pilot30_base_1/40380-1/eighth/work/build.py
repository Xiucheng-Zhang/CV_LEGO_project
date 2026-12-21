from brickagent import Assembly, ID, Pose, UP, move, spin


def build():
    model = Assembly('Little Easter sheep')
    white, grey = 'white', 'light bluish grey'
    front = Pose((1,0,0, 0,0,-1, 0,1,0))
    back = Pose((1,0,0, 0,0,1, 0,-1,0))
    face_rotation = Pose((0,0,-1, -1,0,0, 0,1,0))

    def put(part, color, xyz, rotation=ID):
        return model.add(part, color=color, pose=move(*xyz) @ rotation)

    # A broad display plinth and two short grey feet.
    put('3958', 'black', (0,0,0))
    for x in (-30,30):
        put('3004', grey, (x,-24,0), spin(UP,90))

    # White structural bricks also carry the wool panels.
    put('22885',white,(-20,-64,-10))
    put('22885',white,(20,-64,-10))
    put('3031',white,(0,-72,0))
    put('22885',white,(0,-112,-30))
    put('22885',white,(0,-112,30),spin(UP,180))
    put('22885',white,(-30,-112,0),spin(UP,-90))
    put('22885',white,(30,-112,0),spin(UP,90))
    crown = put('3031',white,(0,-120,0))
    put('3031',white,(0,-72,48),back)

    # Two plates make the tall, flat grey face.
    cheeks = [put('3021',grey,(x,-82,-48),face_rotation) for x in (-20,20)]
    for x, cheek in zip((-30,30),cheeks):
        model.attach('98138pz1',color='black',to=cheek.stud.near((x,-82,-48)),by=('tube',0),orient=front)
    model.attach('85984',color=grey,to=cheeks[0].stud.near((-10,-82,-48)),by=('hole',1),orient=front @ spin(UP,180))
    model.attach('15573',color=grey,to=cheeks[0].stud.near((-10,-62,-48)),by=('hole',0),orient=front)

    # Studded white side panels suggest the original fleece.
    for x, rotation in [(-48,Pose((0,1,0, -1,0,0, 0,0,1))),
                        (48,Pose((0,-1,0, -1,0,0, 0,0,-1)))]:
        side=put('3020',white,(x,-72,0),rotation)
        # The curved slopes form ears dropping down from the upper sides.
        model.attach('11477',color=grey,to=side.stud.near((x,-102,-10)),by=('hole',1),orient=rotation @ spin(UP,90))
    put('3020',white,(0,-44,-28),front)
    model.attach('49307',color=white,to=crown.stud.near((-10,-120,-30)),by=('hole',0),orient=ID)
    return model


if __name__ == '__main__':
    from brickagent import check
    model=build()
    check(model)
    model.write('model.mpd')
