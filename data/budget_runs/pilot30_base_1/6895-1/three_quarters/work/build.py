"""A lighter Spy-Trak: rigid chassis, original canopy and police pod."""
from pathlib import Path
import numpy as np
from brickagent import Assembly, Pose, ID, UP, move, spin


def _reference():
    rows = []
    level = np.array(((1,0,0),(0,.999506587590385,-.031409892763668),(0,.031409892763668,.999506587590384)))
    for line in (Path(__file__).parent/'original/model.mpd').read_text().splitlines():
        if line.startswith('1 '):
            t=line.split()
            rows.append((t[-1][:-4],int(t[1]),level.T@np.array(list(map(float,t[2:5]))),level.T@np.array(list(map(float,t[5:14]))).reshape(3,3)))
    return rows


def build():
    model = Assembly('Spy-Trak lightweight')
    refs = _reference()
    def add(part, color, x,y,z, orient=ID):
        return model.add(part, color=color, pose=move(x,y,z)@orient)
    def copy(indices, anchor, target):
        result={}
        origin=refs[anchor][2]
        for i in indices:
            stem,c,p,r=refs[i]
            p=np.round(p-origin,3)+np.array(target)
            u, _, v = np.linalg.svd(r)
            r=u@v
            result[i]=model.add(stem,color=c,pose=Pose(tuple(r.flat),tuple(p)))
        return result

    # Four large wheels mounted directly to a laminated, rigid chassis.
    add('3032',1,0,-8,0)
    for x in (-30,30):
        for z in (-60,60):
            add('3666',0,x,-16,z,spin(UP,90))
    add('2419',1,0,-24,-90,spin(UP,180))
    add('3795',0,0,-24,120)
    for z in (-120,120):
        for side in (-1,1):
            orient=ID if side==1 else spin(UP,180)
            mount=add('2444',0 if z<0 else 1,side*80,-8,z,orient)
            pin=model.attach('3673',to=mount.socket[0],by=('pin',0),orient=orient,color=7)
            wheel_orientation=spin(UP,90 if side==1 else -90)
            model.attach('2515a',to=pin.pin[1],by=('socket',0),orient=wheel_orientation,color=0)
            add('3021',0,side*70,-16,z)

    # The long cockpit retains its original hinged red windscreen.
    cockpit = copy([63,67,68,69,70,71,74,75,76,77,78,79,80],60,(0,-24,-90))
    # Complete police pod, with the original printed panels and red roof lights.
    pod = copy(range(107,140),97,(0,-18,126))
    jumper=add('3794a',0,0,-32,130)
    clip=model.attach('4085b',to=jumper.open[0],by=('hole',0),orient=ID,color=1)
    # The central console keeps its working pivot and printed slope panels.
    add('3032',0,0,-24,0)
    copy([i for i in range(11,44) if i not in (20,26,28,29)],6,(0,-8,0))
    for index in (12,15):
        model.attach('73587p01',to=cockpit[69].stud[index],by=('tube',0),orient=ID,color=0)
    return model


if __name__ == '__main__':
    from brickagent import check, connections, clashes, parts
    model=build()
    print('components',connections(model).components)
    print('clashes',clashes(model))
    check(model)
    model.write('model.mpd')
