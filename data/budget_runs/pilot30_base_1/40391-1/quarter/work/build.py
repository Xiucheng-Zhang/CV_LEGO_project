"""A 39-piece First Order Stormtrooper display relief."""
from math import sqrt
from brickagent import Assembly, move, spin


def build():
    panel = Assembly('Stormtrooper plaque')
    def put(part, color, x, y, z, yaw=0, orient=None):
        return panel.add(part, color=color, pose=move(x,y,z) @ (orient if orient is not None else spin((0,1,0),yaw)))

    # Four broad panels and two full-height rails form the original-size plaque.
    for z in (0,-80,-160,-240):
        put('3029','white',0,0,z)
    for x in (-110,110):
        put('2465','white',x,8,-120,90)
    put('3795','white',0,8,20)

    # The original folding, twin-axle easel, with exact geometric hinge poses.
    bend = spin((1,0,0),45)
    for x in (-30,30):
        put('44301a','white',x,16,20,90)
        put('30553','white',x,18+10/sqrt(2),-10-10/sqrt(2),orient=bend @ spin((0,1,0),180))
        put('23948','light bluish grey',x,18+120/sqrt(2),-10-120/sqrt(2),orient=bend @ spin((0,1,0),90))
        put('25214','white',x,18+240/sqrt(2),-10-240/sqrt(2),orient=bend @ spin((0,1,0),0 if x>0 else 90))
    put('32062','red',0,18+240/sqrt(2),-10-240/sqrt(2),orient=bend)

    # Red background, visible around the helmet's white silhouette.
    for x in (-80,80):
        put('3031','red',x,-8,0)
    for x in (-110,110):
        put('63864','red',x,-8,-130,90)
    for x in (-110,110):
        put('63864','red',x,-8,-230,90)

    # Rounded crown and straight brow.
    put('30565','white',-40,-16,-20,180)
    put('30565','white',40,-16,-20,-90)
    put('3832','white',0,-8,-60)
    for x in (-40,40):
        put('87079','black',x,-8,-100)
    put('65426','black',-80,-8,-160)
    put('65429','black',80,-8,-160)

    # Four white wedges make the characteristic pointed bridge of the mask.
    put('3795','white',0,-8,-140)
    put('43722','white',-30,-16,-120,90)
    put('43722','white',-30,-16,-160,-90)
    put('43723','white',30,-16,-120,-90)
    put('43723','white',30,-16,-160,90)

    # Broad rounded jaw and the two grey respirator details.
    put('30565','white',-60,-8,-240,90)
    put('30565','white',60,-8,-240,0)
    put('6636','black',0,-8,-190)
    for x in (-70,70):
        put('98138','light bluish grey',x,-16,-250)

    model = Assembly('First Order Stormtrooper — reduced')
    model.add(panel,pose=spin((1,0,0),60))
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
