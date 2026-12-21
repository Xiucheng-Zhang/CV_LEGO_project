from brickagent import Assembly, Pose, ID, UP, move, spin


def build():
    model = Assembly('Easter sheep')
    def put(part, color, x=0, y=0, z=0, rot=ID):
        return model.add(part, color=color, pose=move(x,y,z) @ rot)
    front = spin((1,0,0),90)
    back = spin((1,0,0),-90)
    # The plinth, two hooves and a hollow, white lower body.
    base = put('3958','black',y=24)
    for x in (-30,30):
        put('3004','light bluish grey',x=x,rot=spin(UP,90))
    put('3031','white',y=-8)
    for x in (-20,20):
        put('22885','white',x,-48,-30)
        put('22885','white',x,-48,30,spin(UP,180))
    for x in (-30,30):
        put('22885','white',x,-48,0,spin(UP,-90 if x<0 else 90))
    put('3031','white',y=-56)
    # Side-stud columns support the broad fleece panels and face.
    for x in (-20,20):
        put('22885','tan',x,-96,-30)
        put('22885','tan',x,-96,30,spin(UP,180))
    for x in (-30,30):
        r = spin(UP,-90 if x<0 else 90)
        put('22885','tan',x,-96,0,r)
        put('22885','white',x,-136,20,r)
    put('3031','white',y=-144)
    # Wool panels; their studs give the fleece texture without separate rounds.
    side_panels=[]
    for x in (-48,48):
        r=Pose((0, 1 if x<0 else -1, 0, 1,0,0, 0,0,-1 if x<0 else 1))
        side_panels.append(put('3020','white',x,-96,-20,r))
        r2=Pose((0, 1 if x<0 else -1,0,-1,0,0,0,0,1 if x<0 else -1))
        put('3021','white',x,-86,20,r2)
    for x in (-20,20):
        put('3020','white',x,-96,48,
            Pose((0,0,-1,1,0,0,0,-1,0)))
    # Broad gray face, printed eyes, sloping nose, and short muzzle.
    for x in (-20,20):
        put('3021','light bluish grey',x,-86,-48,
            Pose((0,0,-1,-1,0,0,0,1,0)))
    put('87079','light bluish grey',0,-116,-56,front)
    eye_bar=put('3710','light bluish grey',0,-86,-56,front)
    for i in (0,3):
        model.attach('98138pz1',to=eye_bar.stud[i],by=('tube',0),color='black')
    put('85984','light bluish grey',0,-86,-56,
        Pose((-1,0,0,0,0,1,0,1,0)))
    put('15573','light bluish grey',0,-66,-56,front)
    # Curved ears seated on the upper side studs.
    for panel in side_panels:
        outward = -1 if panel.stud[0].at[0] < 0 else 1
        r=Pose((0,-outward,0, 0,0,1, -outward,0,0))
        model.attach('11477',to=panel.stud.near((outward*48,-126,-10)),
                     by=('hole',1),orient=r,color='light bluish grey')
    put('3022','white',0,-28,-48,
        Pose((0,0,1,1,0,0,0,1,0)))
    # A rounded forelock curls over the forehead.
    tuft = put('3022','white',0,-152,-40)
    model.attach('15429',to=tuft.stud.near((10,-152,-50)),by=('hole',0),
                 orient=spin(UP,180),color='white')
    model.attach('49307',to=tuft.stud.near((-10,-152,-50)),by=('hole',0),color='white')
    # One grass platform carries the two striped Easter eggs.
    put('3023b','lime',60,16,-10)
    put('30565','lime',100,24,20)
    for x,z,lower,stripe,upper in ((90,10,'red','dark purple','dark turquoise'),
                                 (110,50,'yellow','orange','medium azure')):
        egg=put('24947',lower,x,-8,z)
        band=model.attach('4032a',to=egg.open[0],by=('hole',0),orient=ID,color=stripe)
        model.attach('30367b',to=band.stud[0],by=('hole',0),orient=ID,color=upper)
    return model


if __name__ == '__main__':
    from brickagent import check
    model=build()
    check(model)
    model.write('model.mpd')
