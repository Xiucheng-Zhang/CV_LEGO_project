"""A simplified Galactic Peace Keeper, using only its original inventory."""
from brickagent import Assembly, ID, UP, Pose, move, spin


def build():
    model = Assembly('Galactic Peace Keeper - reduced')
    def add(part, color, x, y, z, orient=ID):
        return model.add(part, color=color, pose=move(x,y,z) @ orient)
    ry = spin(UP, 90)
    back = spin(UP, 180)
    add('3034','blue',0,0,-2,ry)
    # Broad inverted shoulders and the projecting nose.
    add('4854','blue',0,-24,-22,ry)
    add('4854','blue',0,-24,58,ry)
    add('3747a','blue',0,-24,-72)
    add('4856','black',0,-48,-132,back)
    add('4859','black',0,-56,-202)
    # One plate ties the shoulders together; a window frame carries the canopy.
    add('3020','black',0,-32,18)
    window = add('4033','blue',0,-104,8)
    model.attach('3855b', to=window.hinge[0], by=('hinge',0), orient=ID, color='trans red')
    roof = add('4315','blue',0,-112,8)
    model.attach('2507', to=roof.hinge[0], by=('hinge',0), orient=ID, color='trans red')
    # Crossbeam and forward-facing side cladding.
    add('3460','black',0,-32,68)
    for x, part, rot in [(-50,'2468p53',Pose((-1,0,0,0,0,1,0,1,0))),
                         (50,'2468p54',Pose((0,0,-1,-1,0,0,0,1,0)))]:
        holder = add('4070','blue',x,-56,68)
        model.attach(part, to=holder.open[0], by=('hole',0), orient=rot, color='black')
    # Outboard wings and paired red emitters.
    for sign in (-1, 1):
        rot = spin(UP,-90) if sign == -1 else ID
        add('2450','blue',sign*90,-24,68,rot)
        gun = add('4733','black',sign*110,-48,88)
        model.attach('4589', to=gun.open[2], by=('tube',0),
                     orient=spin((1,0,0),90), color='trans red')
    # The rear compartment is built sideways to keep its printed panels horizontal.
    add('3004','blue',0,-56,68)
    rear_mount = add('4070','blue',10,-80,68)
    rear_orientation = spin((1,0,0),90)
    front = model.attach('4857', to=rear_mount.hole[0], by=('stud',4),
                         orient=rear_orientation, color='blue')
    # Build the shell in its own stud-aligned frame, then mount it to the nose.
    pod = Assembly('rear compartment')
    floor = pod.add('3020',color='black')
    side = pod.add('2362ap53',color='black',pose=move(-30,-72,0) @ ry)
    pod.add('2362ap54',color='black',pose=move(30,-72,0) @ spin(UP,-90))
    pod.attach('4854', to=floor.hole[0], by=('stud',0), orient=ID, color='blue')
    # The panels' top studs join the blue front cap's underside.
    model.attach(pod, to=front.hole[0], by=side.stud[0], orient=rear_orientation)
    return model


if __name__ == '__main__':
    from brickagent import check, view
    model = build()
    check(model)
    model.write('model.mpd')
    view(model, 'preview.png')
