"""Space-police buggy (after the 140-piece original), rebuilt with at most 105 pieces.

Layout follows the original: a centre chassis carrying a rolled side-pod unit,
four hinged wheel modules, a cockpit body on the front turntables and a cargo
box body on the rear turntables.  Pieces dropped relative to the original are
hidden fillers, duplicate supports and small details.  The cargo box is
anchored to its deck by a hinge tile, and the steering axle is gone.

Each piece gets an exact pose; BrickAgent infers the stud, hinge, clip, turntable
and pin joints from geometry.  Poses are authored on the straight grid (LDU,
-Y up) and then posed like the original: wheel modules steered about their
hinge pins, the bodies riding along on the turntables, the side pods rolled
18 degrees about their pin axis, and the whole buggy pitched so that all four
wheels touch the ground.
"""
import math

from brickagent import Assembly, check
from brickagent.pose import Pose

ID = (1, 0, 0, 0, 1, 0, 0, 0, 1)

# (group, part, colour, rotation (row-major), translation) on the straight grid
PARTS = [
    ('chassis', '3032'    , 'blue'      , ID, (0, 0, 0)),  # 0
    ('chassis', '3639'    , 'blue'      , (-1, 0, 0, 0, 1, 0, 0, 0, -1), (-40, -8, 0)),  # 1
    ('chassis', '3639'    , 'blue'      , (-1, 0, 0, 0, 1, 0, 0, 0, -1), (40, -8, 0)),  # 2
    ('chassis', '3639'    , 'black'     , ID, (-40, -16, 0)),  # 3
    ('chassis', '3639'    , 'black'     , ID, (40, -16, 0)),  # 4
    ('chassis', '3032'    , 'black'     , ID, (0, -24, 0)),  # 6
    ('chassis', '3666'    , 'black'     , ID, (0, -32, 30)),  # 7
    ('chassis', '3666'    , 'black'     , ID, (0, -40, 30)),  # 8
    ('chassis', '3666'    , 'black'     , ID, (0, -32, -30)),  # 9
    ('chassis', '3666'    , 'black'     , ID, (0, -40, -30)),  # 10
    ('chassis', '3040b'   , 'black'     , (0, 0, 1, 0, 1, 0, -1, 0, 0), (-30, -64, -30)),  # 11
    ('chassis', '3040b'   , 'black'     , (0, 0, 1, 0, 1, 0, -1, 0, 0), (-30, -64, 30)),  # 12
    ('chassis', '3040b'   , 'black'     , (0, 0, -1, 0, 1, 0, 1, 0, 0), (30, -64, -30)),  # 13
    ('chassis', '3040b'   , 'black'     , (0, 0, -1, 0, 1, 0, 1, 0, 0), (30, -64, 30)),  # 14
    ('chassis', '3710'    , 'black'     , ID, (0, -72, 30)),  # 15
    ('chassis', '3710'    , 'black'     , ID, (0, -72, -30)),  # 16
    ('chassis', '2458'    , 'black'     , ID, (0, -96, 30)),  # 17
    ('chassis', '2458'    , 'black'     , (-1, 0, 0, 0, 1, 0, 0, 0, -1), (0, -96, -30)),  # 18
    ('chassis', '4085b'   , 'blue'      , (0, 0, -1, 0, 1, 0, 1, 0, 0), (10, -104, -30)),  # 19
    ('chassis', '3962a'   , 'black'     , (-1, 0, 0, 0, 1, 0, 0, 0, -1), (30, -100, -30)),  # 25
    ('pod'    , '3034'    , 'black'     , (-1, 0, 0, 0, 1, 0, 0, 0, -1), (0, -72, 0)),  # 27
    ('pod'    , '3660b'   , 'black'     , (0, 0, -1, 0, 1, 0, 1, 0, 0), (-30, -64, 0)),  # 28
    ('pod'    , '3660b'   , 'black'     , (0, 0, 1, 0, 1, 0, -1, 0, 0), (30, -64, 0)),  # 29
    ('pod'    , '3023b'   , 'blue'      , (0, 0, 1, 0, 1, 0, -1, 0, 0), (-30, -80, 0)),  # 32
    ('pod'    , '3023b'   , 'blue'      , (0, 0, 1, 0, 1, 0, -1, 0, 0), (30, -80, 0)),  # 33
    ('pod'    , '3963'    , 'black'     , (0, 0, 1, 0, 1, 0, -1, 0, 0), (-90, -80, 10)),  # 34
    ('pod'    , '3963'    , 'black'     , (0, 0, -1, 0, 1, 0, 1, 0, 0), (90, -80, 10)),  # 35
    ('pod'    , '3700'    , 'black'     , ID, (0, -96, 10)),  # 36
    ('pod'    , '3700'    , 'black'     , ID, (0, -96, -10)),  # 37
    ('pod'    , '3298p53' , 'black'     , (0, 0, 1, 0, 1, 0, -1, 0, 0), (-30, -104, 0)),  # 39
    ('pod'    , '3298p53' , 'black'     , (0, 0, -1, 0, 1, 0, 1, 0, 0), (30, -104, 0)),  # 40
    ('pod'    , '3020'    , 'blue'      , ID, (0, -112, 0)),  # 41
    ('chassis', '2412a'   , 'black'     , (-1, 0, 0, 0, 1, 0, 0, 0, -1), (0, -112, -30)),  # 42
    ('FR'     , '3640'    , 'black'     , (-1, 0, 0, 0, 1, 0, 0, 0, -1), (40, -16, -120)),  # 44
    ('FR'     , '2444'    , 'black'     , ID, (80, -16, -120)),  # 46
    ('FR'     , '3021'    , 'black'     , (-1, 0, 0, 0, 1, 0, 0, 0, -1), (70, -24, -120)),  # 47
    ('FR'     , '3680'    , 'blue'      , (0, 0, 1, 0, 1, 0, -1, 0, 0), (40, -32, -100)),  # 49
    ('FR'     , '3673'    , 'light grey', (-1, 0, 0, 0, 1, 0, 0, 0, -1), (100, -6, -120)),  # 50
    ('FR'     , '2515a'   , 'black'     , (0, 0, -1, 0, 1, 0, 1, 0, 0), (100, -6, -120)),  # 51
    ('FL'     , '3640'    , 'black'     , (-1, 0, 0, 0, 1, 0, 0, 0, -1), (-40, -16, -120)),  # 52
    ('FL'     , '2444'    , 'black'     , (-1, 0, 0, 0, 1, 0, 0, 0, -1), (-80, -16, -120)),  # 54
    ('FL'     , '3021'    , 'black'     , (-1, 0, 0, 0, 1, 0, 0, 0, -1), (-70, -24, -120)),  # 55
    ('FL'     , '3680'    , 'blue'      , (0, 0, 1, 0, 1, 0, -1, 0, 0), (-40, -32, -100)),  # 57
    ('FL'     , '3673'    , 'light grey', (-1, 0, 0, 0, 1, 0, 0, 0, -1), (-100, -6, -120)),  # 58
    ('FL'     , '2515a'   , 'black'     , (0, 0, 1, 0, 1, 0, -1, 0, 0), (-100, -6, -120)),  # 59
    ('fbody'  , '2419'    , 'blue'      , (-1, 0, 0, 0, 1, 0, 0, 0, -1), (0, -40, -90)),  # 60
    ('fbody'  , '3679'    , 'light grey', (-1, 0, 0, 0, 1, 0, 0, 0, -1), (40, -32, -100)),  # 61
    ('fbody'  , '3679'    , 'light grey', (-1, 0, 0, 0, 1, 0, 0, 0, -1), (-40, -32, -100)),  # 62
    ('fbody'  , '3023b'   , 'black'     , (-1, 0, 0, 0, 1, 0, 0, 0, -1), (0, -48, -110)),  # 63
    ('fbody'  , '3039'    , 'black'     , (0, 0, -1, 0, 1, 0, 1, 0, 0), (30, -64, -100)),  # 67
    ('fbody'  , '3039'    , 'black'     , (0, 0, 1, 0, 1, 0, -1, 0, 0), (-30, -64, -100)),  # 68
    ('fbody'  , '4732'    , 'black'     , (-1, 0, 0, 0, 1, 0, 0, 0, -1), (0, -56, -180)),  # 69
    ('fbody'  , '3020'    , 'black'     , (0, 0, -1, 0, 1, 0, 1, 0, 0), (0, -64, -260)),  # 71
    ('fbody'  , '3021'    , 'black'     , (0, 0, 1, 0, 1, 0, -1, 0, 0), (-20, -72, -90)),  # 74
    ('fbody'  , '3021'    , 'black'     , (0, 0, 1, 0, 1, 0, -1, 0, 0), (20, -72, -90)),  # 75
    ('fbody'  , '3001'    , 'blue'      , (-1, 0, 0, 0, 1, 0, 0, 0, -1), (0, -96, -80)),  # 76
    ('fbody'  , '3037'    , 'blue'      , (-1, 0, 0, 0, 1, 0, 0, 0, -1), (0, -120, -90)),  # 77
    ('fbody'  , '4315'    , 'black'     , ID, (0, -128, -90)),  # 78
    ('fbody'  , '4859'    , 'black'     , ID, (0, -72, -280)),  # 79
    ('fbody'  , '2507'    , 'trans red' , ID, (0, -124, -104)),  # 80
    ('RL'     , '3640'    , 'blue'      , ID, (-40, -8, 120)),  # 81
    ('RL'     , '3021'    , 'black'     , ID, (-50, 0, 120)),  # 82
    ('RL'     , '2444'    , 'blue'      , (-1, 0, 0, 0, 1, 0, 0, 0, -1), (-80, -8, 120)),  # 84
    ('RL'     , '3020'    , 'black'     , (-1, 0, 0, 0, 1, 0, 0, 0, -1), (-60, -16, 120)),  # 85
    ('RL'     , '3680'    , 'blue'      , (-1, 0, 0, 0, 1, 0, 0, 0, -1), (-40, -24, 120)),  # 86
    ('RL'     , '3673'    , 'light grey', ID, (-100, 2, 120)),  # 87
    ('RL'     , '2515a'   , 'black'     , (0, 0, 1, 0, 1, 0, -1, 0, 0), (-100, 2, 120)),  # 88
    ('RR'     , '3640'    , 'blue'      , ID, (40, -8, 120)),  # 89
    ('RR'     , '3021'    , 'black'     , ID, (50, 0, 120)),  # 90
    ('RR'     , '2444'    , 'blue'      , ID, (80, -8, 120)),  # 92
    ('RR'     , '3020'    , 'black'     , ID, (60, -16, 120)),  # 93
    ('RR'     , '3680'    , 'blue'      , ID, (40, -24, 120)),  # 94
    ('RR'     , '3673'    , 'light grey', ID, (100, 2, 120)),  # 95
    ('RR'     , '2515a'   , 'black'     , (0, 0, -1, 0, 1, 0, 1, 0, 0), (100, 2, 120)),  # 96
    ('rbody'  , '3795'    , 'black'     , ID, (0, -32, 120)),  # 97
    ('rbody'  , '3679'    , 'light grey', ID, (40, -24, 120)),  # 98
    ('rbody'  , '3679'    , 'light grey', ID, (-40, -24, 120)),  # 99
    ('rbody'  , '3031'    , 'black'     , ID, (0, -40, 100)),  # 100
    ('rbody'  , '3666'    , 'black'     , (0, 0, 1, 0, 1, 0, -1, 0, 0), (-30, -48, 120)),  # 101
    ('rbody'  , '3666'    , 'black'     , (0, 0, 1, 0, 1, 0, -1, 0, 0), (30, -48, 120)),  # 102
    ('rbody'  , '3710'    , 'black'     , ID, (0, -40, 170)),  # 103
    ('box'    , '4854'    , 'blue'      , (-1, 0, 0, 0, 0, 1, 0, 1, 0), (0, -96, 184)),  # 107
    ('box'    , '4590'    , 'black'     , (0, 0, 1, 1, 0, 0, 0, 1, 0), (-30, -96, 208)),  # 109
    ('box'    , '4590'    , 'black'     , (0, 0, -1, -1, 0, 0, 0, 1, 0), (30, -96, 208)),  # 110
    ('box'    , '3004'    , 'blue'      , (0, 0, -1, -1, 0, 0, 0, 1, 0), (-30, -96, 176)),  # 111
    ('box'    , '3004'    , 'blue'      , (0, 0, -1, -1, 0, 0, 0, 1, 0), (30, -96, 176)),  # 112
    ('box'    , '2431'    , 'black'     , (1, 0, 0, 0, 0, -1, 0, 1, 0), (0, -126, 176)),  # 116
    ('box'    , '4033'    , 'blue'      , (1, 0, 0, 0, 0, -1, 0, 1, 0), (0, -66, 104)),  # 117
    ('box'    , '2362ap53', 'black'     , (0, 0, -1, -1, 0, 0, 0, 1, 0), (-30, -96, 104)),  # 119
    ('box'    , '2362ap54', 'black'     , (0, 0, 1, 1, 0, 0, 0, 1, 0), (30, -96, 104)),  # 120
    ('box'    , '3623'    , 'black'     , (0, 0, 1, 1, 0, 0, 0, 1, 0), (-30, -86, 96)),  # 121
    ('box'    , '3623'    , 'black'     , (0, 0, 1, 1, 0, 0, 0, 1, 0), (30, -86, 96)),  # 122
    ('box'    , '3023b'   , 'blue'      , (0, 0, 1, 1, 0, 0, 0, 1, 0), (-30, -96, 88)),  # 124
    ('box'    , '3023b'   , 'blue'      , (0, 0, 1, 1, 0, 0, 0, 1, 0), (30, -96, 88)),  # 125
    ('rbody'  , '4625'    , 'blue'      , (-1, 0, 0, 0, 1, 0, 0, 0, -1), (0, -56, 90)),  # 126
    ('box'    , '4857'    , 'blue'      , (-1, 0, 0, 0, 0, 1, 0, 1, 0), (0, -96, 64)),  # 127
    ('box'    , '3023b'   , 'blue'      , (0, 0, -1, -1, 0, 0, 0, 1, 0), (30, -96, 72)),  # 129
    ('box'    , '3023b'   , 'blue'      , (0, 0, -1, -1, 0, 0, 0, 1, 0), (30, -96, 80)),  # 130
    ('box'    , '3023b'   , 'blue'      , (0, 0, -1, -1, 0, 0, 0, 1, 0), (-30, -96, 72)),  # 131
    ('box'    , '3023b'   , 'blue'      , (0, 0, -1, -1, 0, 0, 0, 1, 0), (-30, -96, 80)),  # 132
    ('box'    , '4873'    , 'black'     , (-1, 0, 0, 0, 0, 1, 0, 1, 0), (0, -126, 88)),  # 133
    ('box'    , '3957a'   , 'trans red' , (-1, 0, 0, 0, 0, 1, 0, 1, 0), (30, -126, 168)),  # 136
    ('box'    , '3957a'   , 'trans red' , (-1, 0, 0, 0, 0, 1, 0, 1, 0), (10, -126, 168)),  # 137
    ('box'    , '3957a'   , 'trans red' , (-1, 0, 0, 0, 0, 1, 0, 1, 0), (-10, -126, 168)),  # 138
    ('box'    , '3957a'   , 'trans red' , (-1, 0, 0, 0, 0, 1, 0, 1, 0), (-30, -126, 168)),  # 139
]

FRONT_STEER = math.radians(15.0)
# rear steer chosen so the rear body sits at the same sideways offset as the front body
REAR_STEER = -math.asin(40 * math.sin(FRONT_STEER) / 60)
POD_ROLL = math.radians(18.0)
POD_PIVOT = (0.0, -86.0, 0.0)
PITCH_SIN = 0.031409892763668


def _mm(a, b):
    return tuple(sum(a[3 * r + k] * b[3 * k + c] for k in range(3)) for r in range(3) for c in range(3))


def _mv(m, v):
    return tuple(sum(m[3 * r + k] * v[k] for k in range(3)) for r in range(3))


def _yaw(a):
    c, s = math.cos(a), math.sin(a)
    return (c, 0, s, 0, 1, 0, -s, 0, c)


def _roll(a):
    c, s = math.cos(a), math.sin(a)
    return (c, -s, 0, s, c, 0, 0, 0, 1)


def _about(q, pivot):
    """Rigid motion: rotate by q about pivot."""
    def f(rot, t):
        d = _mv(q, [t[i] - pivot[i] for i in range(3)])
        return _mm(q, rot), tuple(pivot[i] + d[i] for i in range(3))
    return f


def _shift(d):
    return lambda rot, t: (rot, tuple(t[i] + d[i] for i in range(3)))


def _orthonormal(rot):
    # Gram-Schmidt on the rows to remove float round-off
    r0, r1 = rot[0:3], rot[3:6]
    n0 = math.sqrt(sum(v * v for v in r0))
    r0 = [v / n0 for v in r0]
    d = sum(a * b for a, b in zip(r0, r1))
    r1 = [b - d * a for a, b in zip(r0, r1)]
    n1 = math.sqrt(sum(v * v for v in r1))
    r1 = [v / n1 for v in r1]
    r2 = [r0[1] * r1[2] - r0[2] * r1[1], r0[2] * r1[0] - r0[0] * r1[2], r0[0] * r1[1] - r0[1] * r1[0]]
    return tuple(r0 + r1 + r2)


def _group_moves():
    qf, qr = _yaw(FRONT_STEER), _yaw(REAR_STEER)
    front = _mv(qf, (0, 0, -40))  # turntable centre seen from its hinge pin
    rear = _mv(qr, (0, 0, 60))
    df = (front[0], 0.0, front[2] + 40)
    dr = (rear[0], 0.0, rear[2] - 60)
    return {
        "chassis": _shift((0, 0, 0)),
        "pod": _about(_roll(POD_ROLL), POD_PIVOT),
        "FR": _about(qf, (40, 0, -60)),
        "FL": _about(qf, (-40, 0, -60)),
        "RR": _about(qr, (40, 0, 60)),
        "RL": _about(qr, (-40, 0, 60)),
        "fbody": _shift(df),
        "rbody": _shift(dr),
        "box": _shift(dr),
    }


def build():
    moves = _group_moves()
    body = Assembly("buggy")
    for group, part, colour, rot, t in PARTS:
        rot, t = moves[group](rot, t)
        body.add(part, pose=Pose(rot=_orthonormal(rot), t=t), color=colour)
    s = PITCH_SIN
    c = math.sqrt(1 - s * s)
    model = Assembly("space_police_buggy")
    model.add(body, pose=Pose(rot=(1, 0, 0, 0, c, -s, 0, s, c)))
    return model


if __name__ == "__main__":
    m = build()
    check(m)
    m.write("model.mpd")
