from brickagent import Assembly, ID, move, spin, UP
from brickagent.pose import Pose


def build():
    m = Assembly('Hermione simplified')
    front = Pose((1,0,0, 0,0,-1, 0,1,0))
    fringe = Pose((-1,0,0, 0,0,1, 0,1,0))
    back = Pose((1,0,0, 0,0,1, 0,-1,0))
    placed = []

    def put(part, color, xyz, orient=ID):
        # Seat on an existing stud when one is available at the authored pose.
        from brickagent import connectors
        pose = move(*xyz) @ orient
        for source in connectors(part):
            if source.sub not in ('hole', 'tube'):
                continue
            p = pose(source.at)
            for old in placed:
                for kind in ('stud', 'open'):
                    for target in getattr(old, kind):
                        if sum((a-b)**2 for a,b in zip(p,target.at)) < 1e-8:
                            try:
                                o = m.attach(part, color=color, to=target,
                                             by=source.address, orient=orient)
                            except ValueError:
                                continue
                            placed.append(o)
                            return o
        o = m.add(part, color=color, pose=pose)
        placed.append(o)
        return o

    put('3958', 'black', (0,-8,0))
    put('3010pzl', 'dark bluish grey', (0,-32,-10))
    put('3010pzl', 'dark bluish grey', (0,-32,10), spin(UP,180))
    put('11211', 'light bluish grey', (-30,-56,0), spin(UP,-90))
    put('11211', 'light bluish grey', (30,-56,0), spin(UP,90))
    put('3004pz3', 'light bluish grey', (0,-56,-30))
    put('3010', 'light bluish grey', (0,-56,30))
    put('3031', 'light bluish grey', (0,-64,0))
    for x in (-20,20):
        put('22885','light bluish grey',(x,-104,-30))
        put('22885','light bluish grey',(x,-104,30),spin(UP,180))

    put('22885','light bluish grey',(-30,-104,0),spin(UP,-90))
    put('22885','light bluish grey',(30,-104,0),spin(UP,90))

    put('3020','tan',(0,-84,-48),front)
    put('92593','tan',(0,-74,-56),front)
    for x in (-30,30):
        put('98138pz1','black',(x,-74,-64),front)
    # Broad brown panels replace the many small individual locks.
    put('3020','reddish brown',(-48,-84,0),Pose((0,1,0, 0,0,-1, -1,0,0)))
    put('3020','reddish brown',(48,-84,0),Pose((0,-1,0, 0,0,-1, 1,0,0)))
    put('3020','reddish brown',(0,-84,48),back)
    for x in (-30,-10,10,30):
        # Fringe seats on the front face's upper row.
        put('54200','reddish brown',(x,-94,-48),fringe)
    for x in (-20,20):
        for z in (-20,20):
            # Curved crown, seated on the side edge studs.
            orient = spin(UP,-90) if x < 0 else spin(UP,90)
            put('15068','reddish brown',(x,-104,z),orient)
    put('3023b','light bluish grey',(-48,-46,0),Pose((0,1,0, 0,0,-1, -1,0,0)))
    hand_l = put('11476','tan',(-56,-46,0),Pose((0,1,0, 0,0,-1, -1,0,0)))
    m.attach('30374',color='dark brown',to=hand_l.clip[0],by=('bar',0),
             orient=Pose((1,0,0,0,0,1,0,-1,0)))
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
