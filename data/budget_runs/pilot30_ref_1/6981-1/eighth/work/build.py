from brickagent import Assembly, ID, UP, move, spin


def build():
    m = Assembly('Aerial Intruder reduced')
    base = m.add('3036', color='black')
    wings=[]
    for side,stem in [(-1,'3933'),(1,'3934')]:
        w=m.add(stem, pose=move(side*140,-8,-40) @ spin(UP,side*90),color='black')
        wings.append(w)
        m.add('2465',pose=move(side*70,8,-100) @ spin(UP,90),color='black')
        pod=m.add('2434',pose=move(side*180,-56,-40) @ spin(UP,90),color='black')
        for outward in [-1,1]:
            # Side-mounted hinges hold the octagonal windows.
            target=pod.open.near((side*180+outward*20,-46,-70))
            h=m.attach('3937',to=target,by=('hole',0 if outward == 1 else 1),orient=spin((0,0,1),outward*90) @ spin(UP,180),color='black')
            m.attach('2418a',to=h.hinge[0],by=('hinge',0),orient=spin((0,0,1),outward*90),color='trans neon green')
        target=pod.open.near((side*200,-46,-10))
        arm=m.attach('4476',to=target,by=('hole',0 if side == 1 else 4),orient=spin((0,0,1),side*90),color='black')
        bracket=m.attach('3956',to=arm.open[2],by=('hole',0),orient=spin((0,0,1),-side*90) @ spin((1,0,0),90),color='black')
        m.attach('4591',to=bracket.hole[5],by=('stud',2 if side == 1 else 1),orient=spin((1,0,0),90),color='white')
    tower=m.attach('2434',to=base.stud.near((-30,0,10)),by=('hole',0),orient=ID,color='black')
    top=tower
    hinge=m.attach('4275b',to=top.open.near((-10,-48,10)),by=('hole',0),orient=spin(UP,-90),color='black')
    lifted=m.attach('4276b',to=hinge.hinge[0],by=('hinge',0),orient=spin((1,0,0),-45) @ spin(UP,90),color='black')
    canopy=m.attach('2408p01',to=lifted.open[0],by=('hole',7),orient=spin((1,0,0),-45),color='trans neon green')
    h2=m.attach('4275b',to=canopy.stud[7],by=('hole',0),orient=spin((1,0,0),-45) @ spin(UP,-90),color='white')
    h3=m.attach('4276b',to=h2.hinge[0],by=('hinge',0),orient=spin((1,0,0),-10) @ spin(UP,90),color='white')
    riser=m.attach('3004',to=h3.open[0],by=('hole',0),orient=spin((1,0,0),-10),color='white')
    m.attach('4285a',to=riser.stud[0],by=('hole',0),orient=spin((1,0,0),-10),color='black')
    return m


if __name__ == '__main__':
    from brickagent import check
    model=build()
    check(model)
    model.write('model.mpd')
