"""A 39-piece First Order helmet display with a working rear easel."""
from brickagent import Assembly, Pose, UP, move, spin


def build():
    panel = Assembly('helmet display')
    def put(stem, color, x, y, z, turn=0):
        return panel.add(stem, color=color, pose=move(x,y,z) @ spin(UP,turn))

    # Four large plates locked together by continuous rear edge rails.
    for z in (0,-80,-160,-240):
        put('3029','white',0,0,z)
    for x in (-110,110):
        put('2465','white',x,8,-120,90)

    # Two locking hinges and the original U-shaped axle easel.
    arm_orientation = Pose(rot=(-1,0,0, 0,2**-.5,2**-.5, 0,2**-.5,-2**-.5))
    axle_orientation = Pose(rot=(0,0,1, 2**-.5,2**-.5,0, -2**-.5,2**-.5,0))
    elbow_orientation = spin((1,0,0),45)
    put('3795','white',0,8,20)
    elbows=[]
    for x in (-30,30):
        hinge=put('44301a','white',x,16,20,-90)
        arm=panel.attach('30553',to=hinge.hinge[0],by=('hinge',0),orient=arm_orientation,color='white')
        rod=panel.attach('23948',to=arm.cross[0],by=('axle',0),orient=axle_orientation,slide=-100,color='light bluish grey')
        orient=elbow_orientation if x==30 else axle_orientation
        idx=1 if x==30 else 0
        elbow=panel.attach('25214',to=rod.axle[0],by=('cross',idx),orient=orient,slide=-102,color='white')
        elbows.append(elbow)
    panel.attach('32062',to=elbows[1].cross[0],by=('axle',0),orient=elbow_orientation,slide=12,color='red')

    # Rounded crown, with red peeking around its corners.
    for x in (-40,40):
        put('3031','red',x,-8,-20)
    put('30565','white',-60,-16,-20,180)
    put('30565','white',60,-16,-20,90)
    put('87079','white',0,-16,-20,90)
    put('3832','white',0,-8,-80)
    # Broad dark eye slit and tapered cheeks.
    for x in (-40,40):
        put('87079','black',x,-8,-120)
    put('2450','black',-90,-8,-170,180)
    put('2450','black',90,-8,-170,90)
    for x in (-30,30):
        put('11212','light bluish grey',x,-8,-170)
    for stem,x,z,turn in [('43722',-30,-140,-90),('43723',30,-140,90),
                          ('41769',-40,-180,90),('41770',40,-180,-90)]:
        put(stem,'white',x,-16,z,turn)
    # Rounded chin and narrow mouth slit.
    put('30565','white',-40,-8,-240,-90)
    put('30565','white',40,-8,-240,0)
    put('3795','white',0,-16,-220)
    put('63864','black',10,-24,-230)
    for x in (-100,100):
        put('87079','red',x,-8,-20,90)
    put('4477','red',0,-8,30)

    scene=Assembly('First Order Stormtrooper - reduced')
    scene.add(panel,pose=spin((1,0,0),60))
    return scene


if __name__ == '__main__':
    from brickagent import check
    model=build()
    check(model)
    model.write('model.mpd')
