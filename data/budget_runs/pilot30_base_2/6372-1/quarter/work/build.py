from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Town house')
    def put(part, color, x, y, z, turn=0):
        return model.add(part, color=color, pose=move(x,y,z) @ spin(UP,turn))

    put('3857','green',0,0,0)
    # The two full-height windows and long side walls define the house.
    for x in (-40,40):
        put('4347c01','yellow',x,-120,-10)
    for level in range(5):
        put('3009','blue',-90,-24*(level+1),40,90)
        put('3008' if level<3 else '3009','blue',90,-24*(level+1),60 if level<3 else 40,90)
    put('3028','blue',20,-128,40)
    # Front canopy, recessed dormer, and the steep stepped red roof.
    for x in (-80,0,80):
        put('3297','red',x,-152,-10)
    for x in (-40,0,40):
        put('3081bc01','yellow',x,-176,30)
    for x in (-70,70):
        for y in (-152,-176):
            put('3004','blue',x,y,40,90)
    for y,z in ((-200,50),(-224,90),(-248,130)):
        for x in (-40,40):
            put('3297','red',x,y,z)
    for x in (-40,40):
        put('3299','red',x,-272,140)
    # A narrow chimney beside the roof.
    for level in range(5):
        put('3004','red',90,-152-level*24,80,90)
    for z in (90,):
        put('3062b','black',90,-272,z)
    # Low side entrance, supported by the house wall, door and outer pier.
    put('3861c','yellow',-170,-120,30,90)
    for level in range(5):
        put('3622','blue',-250,-24*(level+1),50,90)
    put('3033','red',-200,-128,40)
    # Patio wall, white table and the distinctive striped umbrella.
    put('3008','blue',220,-24,130)
    put('3010','blue',240,-48,130)
    pole=put('3957a','light grey',270,-56,130)
    model.attach('3960p04',to=pole.bar[0],by=('cross',0),orient=ID,slide=40,color='white')
    put('3003','white',200,-24,0)
    put('3031','white',200,-32,0)
    put('4079','white',280,-8,0,90)
    put('3022','black',-240,-8,-100)
    put('4345ap03','yellow',-240,-56,-100,180)
    put('4346p03','yellow',-240,-56,-100,180)
    return model


if __name__ == '__main__':
    from brickagent import check
    model=build()
    check(model)
    model.write('model.mpd')
