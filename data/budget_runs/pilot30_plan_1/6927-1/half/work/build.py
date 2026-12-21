"""A fixed-cabin, six-wheel communications rover using original inventory."""
from brickagent import Assembly, ID, UP, move, spin
from brickagent.pose import Pose


def build():
    m = Assembly('Compact communications rover')
    def put(p, c, x, y, z, rot=ID):
        return m.add(p, color=c, pose=move(x,y,z) @ rot)
    rz = spin(UP,90)
    # Long chassis rails, tied at the front and underneath the cabin.
    front = put('3034','white',0,0,-20)
    for s in (-1,1):
        rail = put('3895','black',s*70,-24,80,rz)
        for z in (0,80,160):
            pin = m.attach('3749',color='light grey',to=rail.socket.near((s*70,-14,z)),
                           by=('pin',0),orient=ID if s==1 else spin(UP,180))
            rim = m.attach('3482',color='light grey',to=pin.axle[0],by=('cross',0),slide=-1.25,
                           orient=spin(UP,-90*s))
            m.attach('3483',color='rubber black',to=rim.fixed[0],by=('fixed',0),orient=spin(UP,-90*s))
        put('3622','white',s*70,-48,10,rz)
        put('3010p04','white',s*70,-48,80,spin(UP,90*s))
        put('3622','white',s*70,-56,150,rz)
        put('3666','white',s*70,-64,140,rz)
    put('3035','black',0,-32,160)
    floor = put('3036','blue',0,-40,140,rz)
    # Glazed two-slope nose with a narrow white rim and red corner lamps.
    nose = put('4228','trans dark blue',0,-48,-30)
    for s in (-1,1):
        put('3710','white',s*50,-56,-40,rz)
        put('3010','trans dark blue',s*50,-80,-20,rz)
        clip = put('4081a','white',s*50,-56,-90,spin(UP,90*s))
        # Red square lamps fit on the transverse hollow studs.
        m.attach('3024',color='trans red',to=clip.open[0 if s==1 else 1],by=('hole',0))
    put('3666','white',0,-56,-110)
    put('3939','trans dark blue',0,-80,-70)
    put('3939','trans dark blue',0,-104,-30)
    put('3829c01','light grey',0,-16,-30)
    # Three complete windows replace the original elaborate hinged shell.
    put('3010','blue',0,-64,70)
    for s in (-1,1):
        put('3009','blue',s*50,-64,120,rz)
        put('3004','blue',s*50,-64,200,rz)
        put('3004','blue',s*50,-88,80,rz)
        outward = spin(UP,90*s)
        put('3004p90','blue',s*50,-112,80,outward)
        put('3004p20','blue',s*50,-136,80,outward)
        frame = put('4033','blue',s*50,-136,140,outward)
        m.attach('3855b',color='trans yellow',to=frame.hinge[0],by=('hinge',0),orient=outward)
        put('3039p34','blue',s*50,-88,200,spin(UP,-90*s))
    frame = put('4033','blue',0,-136,70)
    m.attach('3855b',color='trans yellow',to=frame.hinge[0],by=('hinge',0),orient=ID)
    roof = put('3036','trans yellow',0,-144,140,rz)
    m.attach('3009', color='blue', to=roof.hole.near((-50,-136,210)),
             by=('stud',0), orient=ID)
    # Two broadside roof dishes and a raised common frame.
    for z in (90,190):
        holder=put('4070','light grey',-10,-168,z,spin(UP,-90))
        upright=m.attach('3710',color='light grey',to=holder.open[0],by=('hole',3),
                         orient=Pose(rot=(0,1,0, 1,0,0, 0,0,-1)))
    # Dishes use the original bracket geometry; upper crossbar ties the uprights.
    dishrot=Pose(rot=(0,1,0, 0,0,-1, -1,0,0))
    put('3666','light grey',-16,-218,140,dishrot)
    for z in (90,190):
        dish=put('3960','light grey',-8,-218,z,dishrot)
        m.attach('3062b',color='trans green',to=dish.tube[0],by=('open',0),orient=dishrot)
    # Brackets turn rear cone studs horizontally without hinge assemblies.
    bracketrot=Pose(rot=(-1,0,0, 0,0,1, 0,1,0))
    conerot=Pose(rot=(0,0,1, 1,0,0, 0,1,0))
    for s in (-1,1):
        put('3956','white',s*80,-44,220,bracketrot)
        put('3943b','black',s*80,-44,228,conerot)
        put('4175','black',s*90,-80,200,spin(UP,90*s))
        put('3957a','black',s*70,-56,50)
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
