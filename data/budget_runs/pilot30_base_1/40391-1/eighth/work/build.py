"""A compact stormtrooper portrait, using the original set's parts."""
from brickagent import Assembly, UP, move, spin, connectors


def build():
    face = Assembly('Stormtrooper relief')
    # Three broad plates replace the original layered frame.
    panels = [face.add('3029', pose=move(0, 0, z), color='white')
              for z in (-80, 0, 80)]
    # A single rear strap ties all three panels together.
    placed = list(panels)
    placed.append(face.add('3832', pose=move(0, 8, 0) @ spin(UP, 90),
                           color='white'))

    def lay(part, color, x, y, z, angle=0):
        orient = spin(UP, angle)
        pose = move(x, y, z) @ orient
        # Match the intended grid position to an existing stud, then let
        # BrickNet author the exact connection and seat the piece.
        for i, hole in enumerate(connectors(part, 'hole')):
            q = tuple(pose.t[j] + sum(pose.rot[3*j+k] * hole.at[k]
                                     for k in range(3)) for j in range(3))
            for support in placed:
                for stud in support.stud:
                    if sum((q[j] - stud.at[j])**2 for j in range(3)) < 1e-8:
                        piece = face.attach(part, to=stud, by=('hole', i),
                                            orient=orient, color=color)
                        placed.append(piece)
                        return piece
        raise ValueError(f'No supporting stud for {part} at {(x, y, z)}')

    for x in (-40, 40):
        lay('3031', 'red', x, -8, -80)
    # The two quadrants form the domed crown.
    lay('30565', 'white', -40, -16, -60, -90)
    lay('30565', 'white', 40, -16, -60, 0)
    # Dark continuous visor and red vertical frame strips.
    for x in (-40, 40):
        lay('87079', 'black', x, -8, 0)
    for x in (-100, 100):
        lay('87079', 'red', x, -8, 20, 90)
    # White tapered cheek mask below the visor.
    lay('2450', 'black', -30, -8, 50)
    lay('2450', 'black', 30, -8, 50, 90)
    lay('51739', 'black', 0, -16, 20)
    lay('43723', 'white', -30, -24, 20, -90)
    lay('43722', 'white', 30, -24, 20, 90)
    lay('30565', 'white', -40, -16, 80, 180)
    lay('30565', 'white', 40, -16, 80, 90)
    lay('15068', 'black', 0, -16, 80)
    model = Assembly('Stormtrooper portrait')
    model.add(face, pose=spin((1, 0, 0), 90) @ spin(UP, 180))
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
