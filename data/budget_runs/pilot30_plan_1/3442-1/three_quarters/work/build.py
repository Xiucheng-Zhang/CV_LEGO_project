"""A 75-piece red and black six-wheel semi-truck tractor."""
from brickagent import (
    Assembly, ID, UP, Pose, move, spin, connectors, compatible, placement,
)


def build():
    truck = Assembly('reduced_truck')
    lengthwise = spin(UP, 90)
    other_side = spin(UP, -90)
    front = spin((1, 0, 0), 90)
    # Coordinates are in LDU: X across the truck, Z from nose to tail.
    # The long chassis rails are tied together both above and below.
    specs = []

    def spec(stem, color, x, y, z, orient=ID):
        specs.append((stem, color, move(x, y, z) @ orient))

    for x in (-10, 10):
        spec('2465', 'light grey', x, -48, 120, lengthwise)
    spec('3004', 'light grey', 0, -48, 290)
    spec('3068b', 'black', 0, -56, 280)
    spec('3020', 'black', 0, -24, 60)
    spec('3021', 'red', 0, -24, 170, lengthwise)
    spec('3022', 'black', 0, -56, 0)
    spec('3031', 'black', 0, -56, 60)
    spec('3032', 'black', 0, -56, 140)

    # Nose: fenders, a tapering hood, two headlights and a broad bumper.
    spec('2436a', 'red', 0, -56, -30)
    spec('2431', 'light grey', 0, -46, -52, front)
    spec('3710', 'red', 0, -64, -30)
    spec('3788', 'red', 0, -72, 0)
    spec('3020', 'black', 0, -72, 0, lengthwise)
    for x in (-30, 30):
        spec('6141', 'trans neon orange', x, -72, -30)
        spec('3069b', 'red', x, -80, -20, other_side)
        spec('3024', 'trans yellow', x, -70, -52, front)
    spec('3710', 'red', 0, -80, 10)
    spec('2436a', 'red', 0, -80, -30)
    spec('3004', 'light grey', 0, -104, 10)
    spec('3023b', 'light grey', 0, -70, -52, front)
    spec('2412b', 'chrome silver', 0, -70, -60, front)
    spec('4858', 'black', 0, -104, 10)

    # Driving cab and its taller, wider sleeper compartment.
    spec('3010', 'red', 0, -104, 90)
    spec('3188', 'red', -30, -104, 30)
    spec('3189', 'red', 30, -104, 30)
    spec('2437', 'trans light blue', 0, -136, 30)
    for x in (-50, 50):
        for y in (-80, -104):
            spec('3010', 'red', x, y, 140, other_side)
        spec('3010', 'black', x, -128, 140, other_side)
        spec('3040b', 'black', x, -152, 130)
        spec('2412b', 'light grey', x, -160, 140, other_side)
    spec('4215b', 'black', 0, -128, 170)
    spec('2456', 'black', 0, -152, 160)
    spec('3001', 'black', 0, -176, 160)
    spec('3023b', 'light grey', 0, -184, 170)
    spec('4315', 'black', 0, -184, 150)
    spec('3023b', 'light grey', 0, -56, 190)
    spec('2412b', 'chrome silver', 0, -64, 190)
    for x, orient in ((-30, other_side), (30, lengthwise)):
        spec('4070', 'red', x, -80, 90, orient)
        spec('4085c', 'light grey', x, -184, 170, orient)

    # Seat each grid part on an already installed compatible connector.
    # The dependency loop permits underside crossmembers to tie the two rails.
    stem, color, pose = specs.pop(0)
    placed = [truck.add(stem, color=color, pose=pose)]
    while specs:
        progress = False
        for entry in specs[:]:
            stem, color, pose = entry
            orient = Pose(pose.rot)
            match = None
            for source in connectors(stem):
                if source.kind not in ('stud', 'hole'):
                    continue
                intended = pose(source.at)
                for receiver in placed:
                    for target in receiver.connectors():
                        if not compatible(target, source):
                            continue
                        if sum((a-b)**2 for a,b in zip(intended, target.at)) > 1e-10:
                            continue
                        try:
                            candidate = placement(target, source, orient=orient)
                        except ValueError:
                            continue
                        if sum((a-b)**2 for a,b in zip(candidate.t, pose.t)) < 1e-10:
                            match = (target, (source.type, source.index))
                            break
                    if match:
                        break
                if match:
                    break
            if match:
                placed.append(truck.attach(stem, color=color, to=match[0], by=match[1], orient=orient))
                specs.remove(entry)
                progress = True
        if not progress:
            raise RuntimeError(f'Unseated grid parts: {specs}')

    # Each entry tread needs just one side-stud support. The chrome grille
    # bridges along the door, without the original second support/backing plate.
    for x, orientation in ((-30, other_side), (30, lengthwise)):
        base = next(p for p in placed if p.what == '3020' and p.pose.t[1] == -24)
        support = truck.attach('4070', color='red', to=base.stud.near((x, -24, 50)),
                               by=('hole', 1), orient=orientation)
        step_orientation = Pose((0, 1, 0, 0, 0, -1, -1, 0, 0)) if x < 0 else Pose((0, -1, 0, 0, 0, -1, 1, 0, 0))
        truck.attach('2412b', color='chrome silver', to=support.open[0],
                     by=('hole', 1 if x < 0 else 0), orient=step_orientation)

    # Hinged roof, with its pivot seated exactly in the roof holder.
    roof_holder = next(p for p in placed if p.what == '4315')
    truck.attach('4474', color='black', to=roof_holder.hinge[0], by=('hinge', 0), orient=ID)

    for p in placed:
        if p.what == '4070':
            orientation = lengthwise if p.pose.t[0] < 0 else other_side
            truck.attach('71137', color='chrome silver', to=p.clip[0],
                         by=('bar', 2), orient=orientation, slide=-5.5)
        elif p.what == '4085c':
            truck.attach('112', color='chrome silver', to=p.clip[0],
                         by=('bar', 1), orient=ID)

    # Three wheel carriers, each with independently seated rims and tyres.
    for z in (0, 220, 280):
        rail = placed[0]
        axle = truck.attach('6157', color='black',
                            to=rail.hole.near((-10, -24, z-10)),
                            by=('stud', 0), orient=ID)
        for side, orientation in ((0, other_side), (1, lengthwise)):
            rim = truck.attach('6014a', color='white', to=axle.hinge[side],
                               by=('hinge', 0), orient=orientation)
            truck.attach('6015', color='black', to=rim.fixed[0], by=('fixed', 0))

    # Match the original truck's orientation in the four standard camera views.
    model = Assembly('model')
    model.add(truck, pose=spin(UP, -60))
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
