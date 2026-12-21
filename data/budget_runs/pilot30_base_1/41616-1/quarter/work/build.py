from brickagent import Assembly, Pose, ID, UP, spin


def build():
    m = Assembly('Hermione compact')
    def add(part, color, xyz, rot=None):
        return m.add(part, color=color, pose=Pose(t=xyz, rot=rot or ID.rot))
    front = (1,0,0, 0,0,-1, 0,1,0)
    back = (-1,0,0, 0,0,-1, 0,-1,0)
    left = (0,0,1, 0,1,0, -1,0,0)
    right = (0,0,-1, 0,1,0, 1,0,0)
    # Display stand, pleated skirt, and the printed school jumper.
    add('3958', 'black', (0,0,0))
    add('3010pzl', 'dark bluish grey', (0,-24,-10))
    add('3010pzl', 'dark bluish grey', (0,-24,10), spin(UP,180).rot)
    l = add('22885', 'light bluish grey', (-30,-64,0), left)
    r = add('22885', 'light bluish grey', (30,-64,0), right)
    add('3004pz3', 'light bluish grey', (0,-48,-10))
    add('3031', 'light bluish grey', (0,-72,0))
    # A hollow head saves the original's concealed filler bricks.
    add('22885', 'light bluish grey', (0,-112,-30))
    add('22885', 'light bluish grey', (-30,-112,0), left)
    add('22885', 'light bluish grey', (30,-112,0), right)
    add('22885', 'light bluish grey', (0,-112,30), spin(UP,180).rot)
    add('3020', 'light bluish grey', (0,-120,0), spin(UP,90).rot)
    for x in (-20,20):
        for z in (-20,20):
            add('15068', 'reddish brown', (x,-112,z), spin(UP,-90 if x < 0 else 90).rot)
    # Face and printed BrickHeadz eyes.
    add('3020','tan',(0,-92,-48),front)
    eye_row=add('92593','tan',(0,-82,-56),front)
    for i in range(2):
        m.attach('98138pz1', to=eye_row.stud[i], by=('tube',0), orient=Pose(rot=front), color='black')
    for x in (-20,20):
        add('11477','reddish brown',(x,-102,-48),(0,0,1, 1,0,0, 0,1,0))
    # Broad side locks and the back of the hair.
    sl=(0,1,0, 0,0,-1, -1,0,0)
    sr=(0,-1,0, 0,0,-1, 1,0,0)
    add('3020','reddish brown',(-48,-92,0),sl)
    add('3020','reddish brown',(48,-92,0),sr)
    add('3020','reddish brown',(0,-92,48),back)
    add('15068','reddish brown',(-48,-72,0),(0,1,0, 0,0,1, 1,0,0))
    add('15068','reddish brown',(48,-72,0),(0,-1,0, 0,0,1, -1,0,0))
    # Hands with the characteristic wand.
    sleeve_l=m.attach('3023b',to=l.open.near((-40,-34,10)),by=('hole',0),orient=Pose(rot=(0,1,0, 0,0,-1, -1,0,0)),color='light bluish grey')
    sleeve_r=m.attach('3023b',to=r.open.near((40,-34,-10)),by=('hole',0),orient=Pose(rot=(0,-1,0, 0,0,-1, 1,0,0)),color='light bluish grey')
    hand_l=m.attach('11476',to=sleeve_l.stud[0],by=('hole',0),orient=Pose(rot=(0,1,0, 0,0,-1, -1,0,0)),color='tan')
    m.attach('11476',to=sleeve_r.stud[0],by=('hole',0),orient=Pose(rot=(0,-1,0, 0,0,-1, 1,0,0)),color='tan')
    m.attach('30374',to=hand_l.clip[0],by=('bar',0),color='dark brown')
    return m


if __name__ == '__main__':
    from brickagent import check
    model=build()
    check(model)
    model.write('model.mpd')
