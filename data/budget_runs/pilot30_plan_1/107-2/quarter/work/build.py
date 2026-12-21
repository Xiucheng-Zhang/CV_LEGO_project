from brickagent import Assembly, ID, UP, move, spin


def build():
    m = Assembly('red semi truck')
    long = spin(UP, 90)
    front = m.add('3034', color='black', pose=long)
    bridge = m.attach('3034', color='black', to=front.stud.near((10,0,70)), by=('hole',6), orient=long)
    # The two lower rails meet, joined by the overlapping upper rail.
    rear = m.add('3034', color='black', pose=move(0,0,160) @ long)
    for rail, z in ((front,-60),(rear,220)):
        axle=m.attach('4600',color='light grey',to=rail.hole.near((-10,8,z-10)),by=('stud',0),orient=ID)
        for i in range(2):
            rim=m.attach('4624',color='light grey',to=axle.hinge[i],by=('hinge',0))
            # This tyre's physical seat shares the rim's native origin.
            m.add('4084',color='black',pose=rim.pose)
    riser=m.attach('3020',color='black',to=bridge.stud.near((-10,-8,10)),by=('hole',2),orient=ID)
    cab=m.add('3032',color='red',pose=move(0,-24,-20) @ long)
    hood=m.attach('3002',color='red',to=cab.stud.near((10,-16,-50)),by=('hole',4),orient=long)
    m.attach('3068b',color='white',to=hood.stud[0],by=('hole',0),orient=long)
    wind=m.attach('3823',color='trans clear',to=cab.stud.near((-30,-16,-10)),by=('hole',1),orient=ID)
    holder=m.attach('4214',color='white',to=cab.stud.near((-30,-16,30)),by=('hole',0),orient=ID)
    m.attach('4213',color='white',to=holder.hinge[0],by=('hinge',0),orient=ID)
    for x in [-30,30]:
        m.attach('3957a',color='black',to=bridge.stud.near((x,-8,50)),by=('tube',0),orient=ID)
    support=m.attach('3010',color='red',to=bridge.stud.near((10,-8,130)),by=('hole',1),orient=long)
    # A sideways window frame replaces three hidden support bricks.
    support=m.attach('3853',color='white',to=support.stud[3],by=('hole',0),orient=spin(UP,-90))
    roof=m.attach('3032',color='white',to=support.open[1],by=('hole',5),orient=long)
    for x, yaw, idx in [(-30,90,27),(30,-90,23)]:
        mount=m.attach('4070',color='black',to=roof.hole.near((x,-104,170)),by=('stud',0),orient=spin(UP,yaw))
        orient=spin(UP,yaw) @ spin((1,0,0),90)
        panel=m.attach('3029',color='white',to=mount.hole[0],by=('stud',idx),orient=orient)
    # A small plate bridges the seam between the coplanar roof sections.
    roof2=m.add('3031',color='white',pose=move(0,-112,260))
    m.attach('3023b',color='white',to=roof.stud.near((10,-112,210)),by=('hole',0),orient=long)
    back=m.attach('3010',color='white',to=roof2.hole.near((-30,-104,290)),by=('stud',0),orient=ID)
    stripe=m.attach('3001p0d',color='white',to=back.hole[0],by=('stud',7),orient=spin(UP,180))
    m.attach('3010',color='white',to=stripe.hole[7],by=('stud',0),orient=ID)
    return m


if __name__ == '__main__':
    from brickagent import check
    model=build()
    check(model)
    model.write('model.mpd')
