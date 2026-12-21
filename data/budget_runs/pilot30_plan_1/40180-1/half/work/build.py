from brickagent import Assembly, ID, UP, move, spin


def build():
    m = Assembly('Art Deco theater')
    quarter = spin(UP, 90)

    def put(part, color, x, y, z, orient=ID):
        return m.add(part, color=color, pose=move(x, y, z) @ orient)

    put('3036', 'black', -10, 0, -10, quarter)
    for x, z in [(-50, -50), (30, -50)]:
        put('3020', 'light bluish grey', x, -8, z, quarter)
    put('3710','light bluish grey',-10,-8,0)
    for x in (-50, 30):
        lawn = put('3023b', 'green', x, -16, -80)
    for x in (-20, 0):
        put('3069b', 'red', x, -8, -30, quarter)
    for x in (-40, 20):
        pot = put('6141', 'dark purple', x, -16, -40)
        m.attach('33291', color='bright green', to=pot.stud[0], by=('tube', 0), orient=spin(UP,45))
    post = put('64644', 'black', -60, -56, -80)

    # Gray ground floor, continuous blue belt, and masonry upper story.
    for x in (-60, 40):
        put('3710', 'dark bluish grey', x, -8, 30, quarter)
    put('3710', 'dark bluish grey', -10, -8, 60)
    for x in (-40,20):
        put('3622', 'dark bluish grey', x, -32,60)
    for x in (-60,40):
        put('32000','dark bluish grey',x,-32,30,quarter)
        put('4070','tan',x,-32,0)
    for x in (-30,10):
        put('3065','trans clear',x,-32,0)
    for x in (-60,40):
        put('3710','dark blue',x,-40,10,quarter)
    put('3666','dark blue',-10,-40,60)
    put('3020','light bluish grey',-10,-40,-10)
    put('3710','white',-10,-48,-20)
    put('2431','light bluish grey',-10,-56,-20)
    for z in (0,60):
        for x in (-50,-10,30):
            put('98283','dark tan',x,-64,z)
    for x in (-60,40):
        put('98283','dark tan',x,-64,30,quarter)

    # Top windows and roof wings.
    for x in (-50,-10,30):
        put('98283','dark tan',x,-88,60)
    for x in (-60,40):
        put('3065','trans clear',x,-88,30,quarter)
    lamps=[]
    for x in (-60,40):
        lamps.append(put('4070','tan',x,-88,0))
    for x in (-40,20):
        put('3005','trans clear',x,-88,0)
    core = put('3004','medium blue',-10,-88,0)
    for x in (-50,30):
        put('87079','dark blue',x,-96,30,quarter)
    deck=put('3020','light bluish grey',-10,-96,30,quarter)
    put('3068b','dark blue',-10,-104,50)
    spine=put('3004','medium blue',-10,-120,20)
    stripe=put('3023b','light bluish grey',-10,-128,20)
    top=put('3794b','medium blue',-10,-136,20)

    # A centered white sign with a rounded crown and four front-facing lights.
    foot=m.attach('3794b',color='medium blue',to=deck.stud.near((-20,-96,0)),by=('hole',0),orient=ID)
    holder=m.attach('87087',color='white',to=foot.open[0],by=('hole',0),orient=ID)
    crown=m.attach('6091',color='white',to=holder.stud[0],by=('hole',1),orient=ID)
    m.attach('3070b',color='white',to=crown.stud[0],by=('hole',0),orient=ID)
    # X of the plate points upward; its studs point out toward the forecourt.
    upright=spin((0,0,1),90) @ spin((1,0,0),90)
    sign=m.attach('3710',color='white',to=holder.open[0],by=('post',1),orient=upright)
    for stud in sign.stud:
        m.attach('6141',color='trans yellow',to=stud,by=('tube',0),orient=upright)
    for i, holder in enumerate(lamps):
        lamp=m.attach('4599b',color='black',to=holder.open[0],by=('post',0),yaw=(45 if i==0 else -45))
        m.attach('6141',color='trans clear',to=lamp.stud[0],by=('tube',0))
    return m


if __name__ == '__main__':
    from brickagent import check
    model=build()
    check(model)
    model.write('model.mpd')
