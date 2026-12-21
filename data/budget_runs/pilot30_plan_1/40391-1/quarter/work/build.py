from brickagent import Assembly, ID, UP, move, spin, check


def build():
    panel = Assembly('Stormtrooper portrait')
    def put(part, color, x, y, t, angle=0):
        return panel.add(part, color=color, pose=move(x,y,-t) @ spin(UP,angle))
    # Continuous rear rails bind all four horizontal strips of the plaque.
    for x in (-110,110): put('2465','white',x,8,0,90)
    for t in (-120,-40,40,120): put('3029','white',0,0,t)
    bridge=put('6111','white',0,8,-150)
    # Rear hinges attach by their top studs into the bridge underside.
    for x in (-30,30):
        mount=put('44301a','white',x,32,-140,-90)
        arm=panel.attach('30553',to=mount.hinge[0],by=('hinge',0),
                         orient=spin((1,0,0),45) @ spin(UP,180),color='white')
        rod=panel.attach('23948',to=arm.cross[0],by=('axle',0),slide=-100,
                         color='light bluish grey')
        elbow=panel.attach('25214',to=rod.axle[0],by=('cross',1 if x>0 else 0),
                           orient=spin((1,0,0),45) @ spin(UP,0 if x>0 else -90),
                           slide=-102,color='white')
        if x < 0:
            panel.attach('32062',to=elbow.cross[1],by=('axle',0),
                         slide=-12,color='red')
    # Red field, kept exposed at top and on both edges.
    for x in (-40,40): put('3031','red',x,-8,-120)
    for x in (-100,100): put('87079','red',x,-8,-80,90)
    for x in (-110,110):
        for t in (30,90): put('63864','red',x,-8,t,90)
    # Dome: red plates support two rounded white quarters.
    put('30565','white',-40,-16,-100,180)
    put('30565','white',40,-16,-100,90)
    # Visor and tapered sides.
    for x in (-40,40): put('87079','black',x,-8,-40)
    put('51739','black',-60,-8,0)
    put('51739','black',60,-8,0)
    # Raised white bridge of the nose.
    for x in (-10,10): put('3623','white',x,-8,10,90)
    put('43722','white',-30,-16,0,-90)
    put('43723','white',30,-16,0,90)
    # Rounded lower mask, narrow mouth, and small circular fittings.
    put('30565','white',-40,-8,80,-90)
    put('30565','white',40,-8,80,0)
    put('6636','black',0,-16,70)
    for x in (-50,50): put('98138','light bluish grey',x,-16,90)
    model=Assembly('First Order Stormtrooper display')
    model.add(panel,pose=spin((1,0,0),62.5))
    return model


if __name__ == '__main__':
    model=build()
    check(model)
    model.write('model.mpd')
