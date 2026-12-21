"""A 52-piece miniature bakery and café terrace."""
from brickagent import Assembly, ID, UP, move, spin, connectors


def build():
    model = Assembly('little_corner_bakery')
    placed = []

    def put(stem, color, x, y, z, turn=0):
        """Seat a grid-aligned part by an existing stud whenever available."""
        orient = spin(UP, turn) if turn else ID
        r = orient.rot
        for subtype in ('hole', 'tube'):
            for i, c in enumerate(connectors(stem, subtype)):
                p = c.at
                q = tuple(sum(r[3*j+k]*p[k] for k in range(3)) + (x,y,z)[j] for j in range(3))
                for lower in placed:
                    for kind in ('stud', 'open'):
                        for target in getattr(lower, kind):
                            if sum((q[j]-target.at[j])**2 for j in range(3)) < 1e-6:
                                part = model.attach(stem, to=target, by=(subtype,i), orient=orient, color=color)
                                placed.append(part)
                                return part
        part = model.add(stem, color=color, pose=move(x,y,z) @ orient)
        placed.append(part)
        return part

    # The two foundation halves are locked together by the green path edges.
    put('3035','black',0,0,0)
    put('3035','black',0,0,-80)
    for x in (-30,30):
        put('3023b','green',x,-8,-40,90)
    put('3460','green',0,-8,-110)

    # Shop walls and the transparent rear window.
    for x,z in ((-60,-30),(60,-30),(0,10)):
        put('98283','sand green',x,-24,z)
    put('4216','sand blue',0,-24,-30)
    put('3065','trans clear',-60,-24,10)

    # Cream awnings also carry the first-floor ledge.
    for x in (-60,60):
        put('15208','tan',x,-32,-30)

    # Two windowed upper storeys; gaps are deliberately left as window openings.
    for floor_y in (-40,-72):
        put('3034','white',0,floor_y,-20)
        for x in (-40,40):
            put('3710','white',x,floor_y,10)
        for x in (-60,0,60):
            if x == 0 and floor_y == -40:
                sign = put('11211','tan',x,floor_y-24,-30)
            else:
                put('4216','sand blue',x,floor_y-24,-30)
        for x in (-70,70):
            put('4216','sand blue',x,floor_y-24,0,90)
        put('4216','sand blue',0,floor_y-24,10)

    # Tan roof fascia, white back cornice, and a continuous dark pitched ridge.
    for x in (-40,40):
        put('3020','dark tan',x,-104,-20)
    put('4510','white',0,-104,10,180)
    for z,turn in ((-30,0),(-10,180)):
        for x in (-60,-20,20,60):
            put('85984','black',x,-104,z,turn)

    # Projecting pastry sign with a small cream awning to either side.
    mount = model.attach('15573', to=sign.open[0], by=('hole',0),
                         orient=spin((1,0,0),90), color='dark bluish grey')
    model.attach('33125', to=mount.open[0], by=('hole',0),
                 orient=spin((0,0,1),-90) @ spin((1,0,0),90), color='dark orange')

    pole = put('64644','tan',-50,-40,-90)
    model.attach('4740',to=pole.open[0],by=('tube',0),orient=ID,color='dark tan')
    for x in (-70,-10):
        put('98138','dark red',x,-16,-110)
    pot = put('6141','reddish brown',50,-8,-90)
    model.attach('59900',to=pot.stud[0],by=('tube',0),orient=ID,color='green')
    for x,z in ((-50,-50),(10,-70)):
        put('15470','bright pink',x,0,z)
    put('64644','black',70,-48,-110)
    return model


if __name__ == '__main__':
    from brickagent import check
    bakery = build()
    check(bakery)
    bakery.write('model.mpd')
