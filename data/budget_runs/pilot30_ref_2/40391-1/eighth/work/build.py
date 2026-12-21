from brickagent import Assembly, UP, move, spin


def build():
    plaque = Assembly('Stormtrooper plaque')
    # Four broad plates preserve the original 12 by 16 stud silhouette.
    for i in range(4):
        plaque.add('3029', color='white', pose=move(0, 0, -80*i))
    plaque.add('6111', color='white', pose=move(10,8,-120) @ spin(UP,90))

    # Red crown background and the rounded white helmet.
    for x in (-40,40):
        plaque.add('3031', color='red', pose=move(x,-8,0))
    plaque.add('30565', color='white', pose=move(-40,-16,-20) @ spin(UP,180))
    plaque.add('30565', color='white', pose=move(40,-16,-20) @ spin(UP,90))
    plaque.add('15068', color='black', pose=move(0,0,-200))
    for x in (-40,40):
        plaque.add('87079', color='black', pose=move(x,-8,-100))
    plaque.add('65426', color='black', pose=move(-60,-8,-160))
    plaque.add('65429', color='black', pose=move(60,-8,-160))
    plaque.add('41769', color='white', pose=move(-40,-16,-140) @ spin(UP,-90))
    plaque.add('41770', color='white', pose=move(40,-16,-140) @ spin(UP,90))
    plaque.add('3623', color='white', pose=move(-30,8,10) @ spin(UP,90))

    # A single hinged Technic prop replaces the original twin-legged stand.
    hinge = plaque.add('44301a', color='white', pose=move(-30,16,0) @ spin(UP,-90))
    arm_orientation = spin((1,0,0),45) @ spin(UP,180)
    arm = plaque.attach('30553', to=hinge.hinge[0], by=('hinge',0), orient=arm_orientation, color='white')
    plaque.attach('23948', to=arm.cross[0], by=('axle',0), slide=-105, color='light bluish grey')
    model = Assembly('First Order Stormtrooper — 20 pieces')
    model.add(plaque, pose=spin((1,0,0),65))
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
