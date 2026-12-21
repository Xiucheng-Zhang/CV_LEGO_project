from brickagent import Assembly, UP, move, spin


def build():
    model = Assembly('Green striped sports coupe')
    def put(part, color, x=0, y=0, z=0, angle=0):
        return model.add(part, color=color, pose=move(x,y,z) @ spin(UP,angle))

    # One floor ties together four wheel mounts; front is negative Z.
    put('3035','light bluish grey',angle=90)
    for z in (-80,80):
        for x in (-30,30):
            angle = -90 if x < 0 else 90
            mount = put('2458','light bluish grey',x,-24,z,angle)
            rim = model.attach('55981',to=mount.pin[0],by=('socket',0),
                               orient=spin(UP,angle+180),slide=0,color='light bluish grey')
            model.attach('30648',to=rim.fixed[0],by=('fixed',0),
                         orient=spin(UP,angle+180),color='rubber black')
        angle = 0 if z<0 else 180
        bumper = put('30414','black',0,-48,z + (-10 if z<0 else 10),angle)
        fascia = model.attach('3020',to=bumper.open[1],by=('hole',3),
                     orient=spin(UP,angle) @ spin((1,0,0),90),color='green')
        model.attach('3069b',to=fascia.stud[3],by=('hole',0),
                     orient=spin(UP,angle) @ spin((1,0,0),90),color='yellow')
    # Broad deck plates, joined by the hood stripe and rear roof pillars.
    for z in (-100,-40,60,100):
        put('3034','green',y=-56,z=z)
    for x in (-10,10):
        put('2431','white',x,-64,-80,90)
    put('58181','trans clear',y=-80,z=10)
    for x in (-50,50):
        put('4286','green',x,-80,50,180)
    put('3032','green',y=-88,z=40)
    for z in (20,60):
        put('3022','white',y=-96,z=z)
    for x in (-50,50):
        put('3005','green',x,-80,110)
    put('4162','green',y=-88,z=110)
    for x in (-50,50):
        put('54200','trans clear',x,-56,-110)
    for x in (-70,70):
        put('54200','trans orange',x,-56,110,180)
    # Attach the tapered door panels to the back sockets of headlight bricks.
    for x in (-30,30):
        angle = 90 if x<0 else -90
        holder = put('4070','reddish brown',x,-24,-10,angle)
        model.attach('41769' if x<0 else '41770',to=holder.hole[0],by=('stud',1),
                     orient=spin((0,0,1),90 if x<0 else -90),
                     color='green')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
