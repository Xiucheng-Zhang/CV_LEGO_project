"""Twenty-piece First Order helmet display, using the supplied inventory."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    panel = Assembly('helmet display')
    # Four broad plates preserve the original 12 x 16 display silhouette.
    bases = [panel.add('3029', color='white', pose=move(0, 0, -80*i))
             for i in range(4)]
    spine = panel.attach('6111', to=bases[0].hole[20], by=('stud', 9),
                 orient=spin(UP, 90), color='white')

    def seated(stem, x, z, color='white', turn=0, supports=None, level=-8):
        """Seat a piece at a grid position, recording one exact stud connection."""
        from brickagent import connectors
        orient = spin(UP, turn)
        pose = move(x, level, z) @ orient
        source = connectors(stem, 'hole')
        for c in source:
            p = pose(c.at)
            for base in supports or bases:
                for stud in base.stud:
                    if sum((a-b)**2 for a,b in zip(p,stud.at)) < 1e-6:
                        return panel.attach(stem, to=stud, by=('hole',c.index),
                                            orient=orient, color=color)
        raise ValueError((stem, x, z, 'no support'))

    red = [seated('3031', x, 0, 'red') for x in (-80,80)]
    seated('30565', -40, -20, turn=180, supports=red, level=-16)
    seated('30565', 40, -20, turn=90, supports=red, level=-16)
    for x in (-40,40):
        seated('87079', x, -80, 'black')
    cheeks = [seated('2450', -70, -130, 'black', turn=180),
              seated('2450', 70, -130, 'black', turn=90)]
    # The paired wedges give the nose its characteristic pointed top edge.
    seated('43722', -30, -120, turn=-90, supports=cheeks, level=-16)
    seated('43723', 30, -120, turn=90, supports=cheeks, level=-16)
    seated('30565', -40, -180, turn=-90, supports=cheeks, level=-16)
    seated('30565', 40, -180, supports=cheeks, level=-16)

    # A single rear prop makes a three-point stance with the lower display edge.
    bracket = panel.attach('44301a', to=spine.hole[4], by=('stud',0),
                           orient=ID, color='white')
    arm = panel.attach('30553', to=bracket.hinge[0], by=('hinge',0),
                       orient=spin(UP,90) @ spin((1,0,0),-90), color='white')
    panel.attach('23948', to=arm.cross[0], by=('axle',0),
                 orient=spin((0,0,1),90),
                 slide=-99.5, color='light bluish grey')
    model = Assembly('First Order Stormtrooper - 20 pieces')
    model.add(panel, pose=spin((1,0,0),60.55))
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
