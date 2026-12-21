"""A compact, rigid-chassis version of the Space Police Spy-Trak."""
from brickagent import Assembly, ID, UP, Pose, move, spin


def build():
    m = Assembly('Spy-Trak simplified')
    turn = spin(UP, 90)
    def add(p, c, x, y, z, r=ID):
        return m.add(p, color=c, pose=move(x,y,z) @ r)

    # Two simple axle beams replace the articulated suspension.
    for z, col in ((-90,'black'), (110,'blue')):
        for side in (-1,1):
            r = ID if side == 1 else spin(UP,180)
            holder = add('2444',col,side*60,-16,z,r)
            pin = m.attach('3673',to=holder.socket[0],by=('pin',0),color='light grey')
            m.attach('2515a',to=pin.pin[1],by=('socket',0),orient=turn if side == 1 else spin(UP,-90),color='black')
    add('3795','black',0,-24,-90)
    add('3032','blue',0,-24,110)
    add('2419','blue',0,-32,-80,spin(UP,180))
    add('3032','black',0,-32,110)
    add('3034','black',0,-40,10,turn)

    # The long, low cockpit retains its original canopy and tapered nose.
    add('3039','black',30,-56,-90,turn)
    add('3039','black',-30,-56,-90,spin(UP,-90))
    add('3023b','black',0,-40,-100)
    add('4732','black',0,-48,-170,spin(UP,180))
    add('3023b','black',0,-56,-100)
    add('3020','black',0,-56,-250,turn)
    add('4859','black',0,-64,-270)
    add('3021','black',-20,-64,-80,turn)
    add('3021','black',20,-64,-80,turn)
    add('3001','blue',0,-88,-70,spin(UP,180))
    add('3037','blue',0,-112,-80,spin(UP,180))
    roof = add('4315','black',0,-120,-80)
    m.attach('2507',to=roof.hinge[0],by=('hinge',0),orient=ID,color='trans red')

    # Low central instrument deck, with the two printed police slopes.
    add('3700','black',0,-64,0)
    add('3700','black',0,-64,20)
    add('3022','black',0,-72,10)
    add('3298p53','black',-30,-72,10,spin(UP,-90))
    add('3298p53','black',30,-72,10,turn)
    deck = add('3020','blue',0,-80,10)
    radio_clip = m.attach('4085b', to=deck.stud.near((30,-80,0)),
                          by=('hole',0), orient=turn, color='blue')
    m.attach('3962a', to=radio_clip.clip[0], by=('bar',0),
             orient=spin(UP,180), color='black')

    # Rear prisoner compartment; the sideways panels keep their readable logos.
    pod = Assembly('Police compartment')
    rear_parts = [
        ('4854', 1, (0, -96, 68), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
        ('3004', 1, (-30, -96, 60), (0, 0, -1, -1, 0, 0, 0, 1, 0)),
        ('3004', 1, (30, -96, 60), (0, 0, -1, -1, 0, 0, 0, 1, 0)),
        ('3024', 0, (-30, -66, 60), (0, 0, -1, -1, 0, 0, 0, 1, 0)),
        ('3024', 0, (30, -66, 60), (0, 0, -1, -1, 0, 0, 0, 1, 0)),
        ('4623', 0, (0, -66, 60), (1, 0, 0, 0, 0, -1, 0, 1, 0)),
        ('2431', 0, (0, -126, 60), (1, 0, 0, 0, 0, -1, 0, 1, 0)),
        ('4033', 1, (0, -66, -12), (1, 0, 0, 0, 0, -1, 0, 1, 0)),
        ('3855b', 36, (0, -62.5, 22), (1, 0, 0, 0, 0, -1, 0, 1, 0)),
        ('2362ap53', 0, (-30, -96, -12), (0, 0, -1, -1, 0, 0, 0, 1, 0)),
        ('2362ap54', 0, (30, -96, -12), (0, 0, 1, 1, 0, 0, 0, 1, 0)),
        ('3623', 0, (-30, -86, -20), (0, 0, 1, 1, 0, 0, 0, 1, 0)),
        ('3623', 0, (30, -86, -20), (0, 0, 1, 1, 0, 0, 0, 1, 0)),
        ('4623', 0, (0, -66, -20), (1, 0, 0, 0, 0, -1, 0, 1, 0)),
        ('3069b', 1, (-30, -96, -28), (0, 0, 1, 1, 0, 0, 0, 1, 0)),
        ('3069b', 1, (30, -96, -28), (0, 0, 1, 1, 0, 0, 0, 1, 0)),
        ('4625', 1, (0, -66, -28), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
        ('4857', 1, (0, -96, -52), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
        ('3023b', 1, (30, -96, -44), (0, 0, -1, -1, 0, 0, 0, 1, 0)),
        ('3023b', 1, (30, -96, -36), (0, 0, -1, -1, 0, 0, 0, 1, 0)),
        ('3023b', 1, (-30, -96, -44), (0, 0, -1, -1, 0, 0, 0, 1, 0)),
        ('3023b', 1, (-30, -96, -36), (0, 0, -1, -1, 0, 0, 0, 1, 0)),
        ('4873', 0, (0, -126, -28), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
        ('6141', 36, (-50, -126, -4), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
        ('6141', 36, (50, -126, -4), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
        ('3957a', 36, (30, -126, 52), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
        ('3957a', 36, (10, -126, 52), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
        ('3957a', 36, (-10, -126, 52), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
        ('3957a', 36, (-30, -126, 52), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
    ]
    pp = []
    for stem, col, pos, rot in rear_parts:
        pp.append(pod.add(stem, color=col, pose=Pose(rot=rot,t=pos)))
    # A clipped pedestal fixes the removable compartment to the chassis.
    pedestal = add('3794a','black',-20,-40,100)
    riser = m.attach('3024',to=pedestal.open[0],by=('hole',0),orient=ID,color='blue')
    mount = m.attach('4081b',to=riser.stud[0],by=('hole',0),orient=turn,color='blue')
    front_bar = pp[13]
    m.attach(pod,to=mount.clip[0],by=front_bar.bar[0],orient=ID,slide=-8)
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
