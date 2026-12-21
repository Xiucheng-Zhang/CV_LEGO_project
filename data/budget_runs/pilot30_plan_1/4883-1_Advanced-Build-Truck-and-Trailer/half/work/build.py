"""A reduced, six-axle red tractor and low trailer using original stock."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    m = Assembly('Reduced truck and trailer')
    turn = spin(UP, 90)
    lift = 0
    def add(stem, color, x, y, z, rot=ID):
        return m.add(stem, color=color, pose=move(x, y + lift, z) @ rot)

    # Long plates replace the many small chassis bricks.
    add('3029', 'black', 0, -32, 60, turn)
    add('2445', 'black', 0, -32, 300, turn)
    add('3020', 'red', 0, -40, 180, turn)
    for z in (460, 580):
        add('3032', 'dark bluish grey', 0, -24, z, turn)
    add('3035', 'black', 0, -32, 520, turn)
    # Small front wheels need one plate of extra height below the chassis.
    for z in (-50,-30):
        add('3023b', 'light bluish grey', 0, -24, z)
    for z, y, tyre in ((-40,-16,'30648'), (80,-24,'30391'),
                       (160,-24,'30391'), (420,-16,'30648'),
                       (500,-16,'30648'), (580,-16,'30648')):
        axle = add('6249', 'dark bluish grey', 0, y, z)
        for side, pin in ((-1,0),(1,1)):
            rim = m.attach('51377', color='metallic silver',
                           to=axle.pin[pin], by=('socket',0),
                           orient=spin(UP, side*90))
            m.attach(tyre, color='rubber black', to=rim.fixed[0],
                     by=('fixed',0), orient=spin(UP,side*90))

    # Broad cab floor; two storeys of red walls below the glazing.
    add('3020','red',0,-40,-20)
    lift = -8
    add('3032','red',0,-40,-20)
    for y in (-64,-88):
        for x in (-50,50):
            add('3010','red',x,y,0,turn)
            lamp = add('4070','red',x,y,-50)
            m.attach('6141', color='trans clear', to=lamp.open[0],
                     by=('tube',0), orient=spin((1,0,0),90))
        add('3004' if y == -64 else '3003','red',0,y,10 if y == -64 else 20)
    add('4176','trans brown',0,-136,-30)
    add('4864a','trans brown',-50,-136,20,turn)
    add('4864a','trans brown',50,-136,20,spin(UP,-90))
    add('3032','red',0,-144,0)
    add('43710','red',30,-168,30)
    add('43711','red',-30,-168,30)
    add('3039','red',0,-168,-10)
    # Roof rear fill and small silver cap.
    add('3003','red',0,-168,20)
    add('3023b','light bluish grey',0,-176,30)
    rear = add('2436a','red',0,-96,30,spin(UP,180))
    add('3032','red',0,-96,52,spin((1,0,0),-90) @ spin(UP,180))
    nose = add('2436a','red',0,-48,-50)
    m.attach('45677',color='red',to=nose.open[0],by=('hole',3),
             orient=spin((1,0,0),90))
    add('3010','red',0,-72,-50)
    for x in (-20,20):
        add('3023b','light bluish grey',x,-80,-50)
    grille = add('2436a','red',0,-88,-50)
    for i in (0,2):
        m.attach('2412b',color='metallic silver',to=grille.open[i],
                 by=('hole',0),orient=spin((1,0,0),90))
    lift = 0
    for side in (-1,1):
        add('3623','red',side*50,-40,10)
        add('2412b','metallic silver',side*70,-48,0,turn)

    # Low red tray in the open trailer neck.
    for x in (-20,20):
        add('3020','red',x,-40,320,turn)
    # Upright tan stanchions, with red top rails on each side.
    for side in (-1,1):
        uprights = []
        for z in (290,350):
            base=add('30383','black',side*40,-48,z,
                     ID if side==1 else spin(UP,180))
            upright = m.attach('44302a',color='tan',to=base.hinge[0],
                     by=('hinge',0),orient=spin((0,0,1),90) @ (ID if side==1 else spin((1,0,0),180)))
            uprights.append(upright)
        m.attach('6636',color='red',to=uprights[0].stud[0],by=('hole',1),
                 orient=spin((0,0,1),side*90) @ turn)
    for x in (-30,30):
        add('3021','tan',x,-48,320)
    add('45677','red',0,-64,350)
    # Red box with a silver-grey cap on the trailer neck.
    add('3010','red',10,-64,240,turn)
    add('2431','light bluish grey',10,-72,240,turn)
    # Rear lamps face backward on a broad red tail bar.
    rear = add('2436a','red',0,-32,630,spin(UP,180))
    tail = m.attach('3710',color='red',to=rear.open[0],by=('hole',0),
                    orient=spin((1,0,0),-90) @ spin(UP,180))
    for i,stem,c in ((0,'3024','trans red'),(1,'6141','trans neon orange'),
                     (2,'6141','trans neon orange'),(3,'3024','trans red')):
        m.attach(stem,color=c,to=tail.stud[i],by=('hole',0) if stem=='3024' else ('tube',0),
                 orient=spin((1,0,0),-90) @ spin(UP,180))
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
