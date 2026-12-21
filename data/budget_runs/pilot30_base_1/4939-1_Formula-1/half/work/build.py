"""A lean Formula 1 car, retaining the original wheelbase and aero silhouette."""
from brickagent import Assembly, Pose, UP, move, spin, check


def build():
    car = Assembly('Formula 1 — lightweight')
    def put(part, color, x, y, z, turn=0):
        return car.add(part, color=color, pose=move(x,y,z) @ spin(UP,turn))
    yellow, grey, silver = 'yellow', 'dark bluish grey', 'light bluish grey'
    # Overlapping chassis plates, with transverse suspension supports.
    put('3035',grey,0,0,0,90)
    put('2445',grey,0,-8,-100,90)
    put('3020',grey,0,-8,100,90)
    for z in (-150,-130,110):
        put('3666',grey,0,0,z)
    put('3666','dark red',0,0,130)
    put('3022','black',0,0,-180)
    for x in (-50,50):
        for z in (-140,120):
            holder = put('2458',silver,x,-24,z,90 if x>0 else -90)
            rim = car.attach('55981',to=holder.pin[0],by=('socket',0),
                             orient=spin(UP,-90 if x>0 else 90),slide=0,color=silver)
            car.attach('30648',to=rim.fixed[0],by=('fixed',0),color='rubber black')
    # Broad front wing and sloping nose.
    put('3666',yellow,0,-16,-210)
    for x in (-50,50):
        put('3023b',yellow,x,-8,-200,90)
        put('54200',yellow,x,-8,-190)
    put('3020',yellow,0,-16,-160,90)
    put('3298',yellow,0,-40,-170)
    put('2412b','black',0,-48,-170)
    put('3023b',yellow,0,-24,-130)
    put('3666',yellow,0,-32,-130)
    # The forward cowling uses three supporting yellow bricks.
    for x in (-10,10):
        for z in (-110,-70):
            if x == 10 and z == -70:
                continue
            nose=put('4070',yellow,x,-32,z,-90 if x<0 else 90)
            if z == -110:
                car.attach('50950',to=nose.open[0],by=('hole',1),
                    orient=Pose(rot=(0,-1,0,1,0,0,0,0,1)) if x>0 else Pose(rot=(0,1,0,-1,0,0,0,0,1)),color=yellow)
    put('3020',yellow,0,-40,-100,90)
    put('3021',yellow,0,-48,-70,90)
    for x in (-30,30):
        # Side walls also provide the cockpit rails and sidepod mounts.
        wall=put('30414',grey,x,-24,0,90 if x>0 else -90)
        put('3666',yellow,x,-32,0,90)
        put('2412b',silver,x,-40,0,90)
        for z,turn in ((-30,0),(30,180)):
            put('54200',yellow,x,-32,z,turn)
        car.attach('50950',to=wall.open[3 if x>0 else 0],by=('hole',1),
                   orient=Pose(rot=(0,-1,0,-1,0,0,0,0,-1)) if x>0 else Pose(rot=(0,1,0,1,0,0,0,0,-1)),color=grey)
    put('3068b','dark red',0,-24,0)
    # Tapered engine cover behind the open cockpit.
    put('3022','black',0,-8,40)
    put('3034',yellow,0,-16,40,90)
    put('3794a','dark red',0,-24,30)
    put('54200',grey,0,-24,30,180)
    put('41770',yellow,-20,-24,80,180)
    put('41769',yellow,20,-24,80,180)
    put('3021',yellow,0,-32,70,90)
    for x in (-10,10):
        put('54200',yellow,x,-32,50,180)
    put('3795',yellow,0,-32,140)
    # Hinged rear aerofoil. Clips are placed by their actual bar connection.
    bar=put('48336','black',0,-40,150,180)
    tilt=spin((1,0,0),44.03)
    clips=[]
    for slide in (-10,10):
        clips.append(car.attach('6019',to=bar.bar[0],by=('clip',0),
                                orient=tilt,slide=slide,color=yellow))
    # Wing plates seat on the clips; the tile above ties both halves together.
    for clip, part, x, turn in [(clips[0],'43722',-20,-90),
                                (clips[1],'43723',20,90)]:
        car.add(part,color=yellow,pose=clip.pose @ move(x,-8,10) @ spin(UP,turn))
    car.add('2431',color=yellow,pose=clips[0].pose @ move(10,-16,0))
    return car


if __name__ == '__main__':
    model=build()
    check(model)
    model.write('model.mpd')
