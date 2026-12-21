"""A hollow, plate-clad Easter sheep, reduced to 48 original pieces."""
from brickagent import Assembly, Pose, ID, UP, move, spin


def build():
    m = Assembly('Easter sheep')
    white, grey = 'white', 'light bluish grey'
    front = Pose((1,0,0, 0,0,-1, 0,1,0))
    back = Pose((1,0,0, 0,0,1, 0,-1,0))
    left = Pose((0,1,0, -1,0,0, 0,0,1))
    right = Pose((0,-1,0, -1,0,0, 0,0,-1))

    def put(part, color, x, y, z, orientation=ID):
        return m.add(part, color=color, pose=move(x,y,z) @ orientation)

    # A single cross-strip joins the rounded lawns to the display plinth.
    put('4477', 'black', 0,40,30)
    put('3666', 'black', 0,40,-30)
    plinth = put('3958', 'black', 0,32,0)
    lawn_l = put('30565', 'lime', -100,32,0, spin(UP,-90))
    lawn_r = put('30565', 'lime', 100,32,0)
    for x in (-30,30):
        put('3004', grey, x,8,0, spin(UP,90))
    put('3020', white, 0,0,0)

    # Four white wall bricks replace the original filled torso.
    for x,z,angle in ((0,-10,0),(0,10,180),(-30,0,-90),(30,0,90)):
        put('22885', white, x,-40,z,spin(UP,angle))
    put('3022', white, 0,-20,-28,front)
    put('3022', white, 0,-20,28,back)
    put('3022', white, -48,-20,0,left)
    put('3022', white, 48,-20,0,right)

    # Tall side walls carry the head; two concealed bricks anchor its face.
    for x,angle in ((-30,-90),(30,90)):
        put('22885', white, x,-80,0,spin(UP,angle))
        put('22885', white, x,-120,0,spin(UP,angle))
    put('22885', 'tan', 0,-80,-10)
    put('22885', 'tan', 0,-80,10,spin(UP,180))
    side_l = put('3020', white, -48,-80,0,left)
    side_r = put('3020', white, 48,-80,0,right)
    put('3031', white, 0,-80,28,back)
    # Two vertical grey plates make a broad, expressive face.
    face_orientation = Pose((0,0,-1, -1,0,0, 0,1,0))
    for x in (-20,20):
        put('3021', grey, x,-70,-28,face_orientation)
    put('87079', grey, 0,-100,-36,front)
    put('85984', grey, 0,-70,-28,Pose((-1,0,0, 0,0,1, 0,1,0)))
    for x in (-30,30):
        put('98138pz1', 'black', x,-70,-36,front)
    put('3710', grey, 0,-50,-36,front)
    # Curved ears attach directly to the side fleece, saving hinge hardware.
    for side, ear_orientation in ((side_l, Pose((0,1,0, 0,0,1, 1,0,0))),
                                  (side_r, Pose((0,-1,0, 0,0,1, -1,0,0)))):
        m.attach('11477', to=side.stud.near((side.stud[0].at[0],-110,10)),
                 by=('hole',1), orient=ear_orientation, color=grey)
    crown = put('3031', white, 0,-128,0)
    m.attach('49307', to=crown.stud.near((10,-128,-10)),
             by=('hole',0), orient=ID, color=white)

    # Two eggs, one raised on its original stone pedestal.
    pedestal = put('3040b','dark bluish grey',110,8,30,spin(UP,90))
    egg1 = m.attach('24947',to=pedestal.stud[0],by=('tube',0),orient=ID,color='yellow')
    m.attach('30367b',to=egg1.open[0],by=('hole',0),orient=ID,color='medium azure')
    egg2 = m.attach('24947',to=lawn_r.stud.near((90,32,-10)),by=('tube',0),orient=ID,color='red')
    m.attach('30367b',to=egg2.open[0],by=('hole',0),orient=ID,color='dark turquoise')

    # A four-petal tulip balances the eggs on the opposite lawn.
    stem = m.attach('3062b',to=lawn_l.stud.near((-110,32,10)),by=('tube',0),orient=ID,color='green')
    leaf = m.attach('32607',to=stem.open[0],by=('tube',0),orient=spin(UP,45),color='bright green')
    flower = m.attach('4733',to=leaf.open[0],by=('hole',0),orient=ID,color='lime')
    petal_orientations = (
        Pose((0,1,0, 0,0,-1, -1,0,0)),
        Pose((1,0,0, 0,0,-1, 0,1,0)),
        Pose((-1,0,0, 0,0,-1, 0,-1,0)),
        Pose((0,-1,0, 0,0,-1, 1,0,0)),
    )
    for i, orientation in enumerate(petal_orientations, 1):
        m.attach('11477',to=flower.open[i],by=('hole',1),orient=orientation,color='coral')
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
