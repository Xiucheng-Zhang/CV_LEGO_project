"""A 42-piece Street Speeder retaining the stripes, glazing and spoiler."""
from brickagent import Assembly, ID, UP, move, spin, connectors, compatible


def build():
    model = Assembly("Street Speeder - reduced")
    placed = []

    def seat(stem, color, x, y, z, rotation=ID):
        """Seat a part at a planned grid position, recording an exact join."""
        pose = move(x, y, z) @ rotation
        for source in connectors(stem):
            if source.type not in ('stud', 'open', 'hole', 'tube', 'post'):
                continue
            position = pose(source.at)
            for other in placed:
                for target in other.connectors():
                    if compatible(source, target) and all(abs(a-b) < .001 for a,b in zip(position, target.at)):
                        item = model.attach(stem, to=target, by=source, orient=rotation, color=color)
                        placed.append(item)
                        return item
        raise ValueError(f'No seat for {stem} at {(x,y,z)}')

    # Two long sills join the axle blocks; no hidden multilayer chassis is needed.
    placed.append(model.add('3034', color='green',
                            pose=move(-40,-32,-60) @ spin(UP,90)))
    seat('3001','red',0,-24,-140)
    seat('3004','green',-30,-24,20,spin(UP,90))
    for z in (-160,40):
        seat('3034','green',0,-32,z)
    seat('3004','green',30,-24,20,spin(UP,90))
    seat('3034','green',40,-32,-60,spin(UP,90))

    # Four original wheels and their individual pin mounts.
    for z in (-140,20):
        for side in (-1,1):
            holder=seat('2458','light bluish grey',30*side,0,z,spin(UP,90*side))
            wheel=model.attach('55981',to=holder.pin[0],by=('socket',0),
                               orient=spin(UP,-90*side),slide=9,seat='center',
                               color='light bluish grey')
            model.attach('30648',to=wheel.fixed[0],by=('fixed',0),color='rubber black')

    for z in (-100,0):
        seat('3034','green',0,-40,z)

    # The stepped decks seat both ends of the curved white-and-grey bonnet.
    for x, color in ((-30,'white'),(-10,'light bluish grey'),
                     (10,'light bluish grey'),(30,'white')):
        seat('50950',color,x,-56,-130)

    seat('58181','trans clear',0,-64,-50)
    for x in (-50,50):
        seat('4286','green',x,-64,10,spin(UP,180))
    seat('3032','green',0,-72,-20)
    for x in (-30,30):
        seat('2431','white',x,-80,-20,spin(UP,90))
    # Lower cabin panels and a broad floor replace hidden layers and roof infill.
    for side in (-1,1):
        seat('3660b','green',50*side,-24,-60,spin(UP,90*side))
    seat('3035','light bluish grey',0,0,-60)

    # Rear wing and clear sloping headlights.
    for x in (-70,70):
        seat('3005','green',x,-56,50)
    seat('4162','green',0,-64,50)
    for x in (-70,70):
        seat('54200','trans clear',x,-32,-150)

    # Vertical green nose with its yellow registration plate.
    front=seat('30414','black',0,-24,-170)
    fascia=model.attach('3020',to=front.open[0],by=('hole',1),
                        orient=spin((1,0,0),90),color='green')
    model.attach('3069b',to=fascia.stud.near((-10,-14,-188)),by=('hole',0),
                 orient=spin((1,0,0),90),color='yellow')
    return model


if __name__ == '__main__':
    from brickagent import check
    model=build()
    check(model)
    model.write('model.mpd')
