"""105-piece Spy-Trak redesign, using only the original inventory.

The compact center support replaces the tall layered linkage. The four large
wheels, canopy, printed slopes, and rear police pod preserve the main silhouette.
All placement coordinates are LDU, before the small chassis pitch that levels
its front and rear wheel axles. This file is self-contained.
"""
from math import atan2, degrees

from brickagent import Assembly, Pose, spin


# Cardinal orientations for the retained stud-grid and sideways assemblies.
_ROTATIONS = (
    (1, 0, 0, 0, 1, 0, 0, 0, 1),
    (-1, 0, 0, 0, 1, 0, 0, 0, -1),
    (0, 0, -1, 0, 1, 0, 1, 0, 0),
    (0, 0, 1, 0, 1, 0, -1, 0, 0),
    (-1, 0, 0, 0, 0, 1, 0, 1, 0),
    (0, 0, 1, 1, 0, 0, 0, 1, 0),
    (0, 0, -1, -1, 0, 0, 0, 1, 0),
    (1, 0, 0, 0, 0, -1, 0, 1, 0),
)

# Part, original color, position (LDU), orientation index.
_LAYOUT = (
    # Chassis and raised printed center section.
    ('3032', 1, (0.0, 0.0, 0.0), 0),  # plate 4x6
    ('3639', 1, (-40.0, -8.0, 0.0), 1),  # hinge plate 2x4 with articulated joint - male
    ('3639', 1, (40.0, -8.0, 0.0), 1),  # hinge plate 2x4 with articulated joint - male
    ('3639', 0, (-40.0, -16.0, 0.0), 0),  # hinge plate 2x4 with articulated joint - male
    ('3639', 0, (40.0, -16.0, 0.0), 0),  # hinge plate 2x4 with articulated joint - male
    ('3032', 0, (0.0, -24.0, 0.0), 0),  # plate 4x6
    ('3034', 0, (0.0, -56.0, 0.0), 1),  # plate 2x8
    ('3660b', 0, (-30.0, -48.0, 0.0), 2),  # slope brick 45 2x2 inverted with flat bottom pin with inner stopper ring
    ('3660b', 0, (30.0, -48.0, 0.0), 3),  # slope brick 45 2x2 inverted with flat bottom pin with inner stopper ring
    ('3700', 0, (0.0, -80.0, 10.0), 0),  # technic brick 1x2 with hole
    ('3700', 0, (0.0, -80.0, -10.0), 0),  # technic brick 1x2 with hole
    ('3022', 0, (0.0, -88.0, 0.0), 0),  # plate 2x2
    ('3298p53', 0, (-30.0, -88.0, 0.0), 3),  # slope brick 33 3x2 with space police i pattern
    ('3298p53', 0, (30.0, -88.0, 0.0), 2),  # slope brick 33 3x2 with space police i pattern
    ('3020', 1, (0.0, -96.0, 0.0), 0),  # plate 2x4
    # Front steering supports, wheels, and canopy.
    ('3640', 0, (40.0, -16.0, -120.0), 1),  # hinge plate 2x4 with articulated joint - female
    ('3747a', 0, (30.0, -8.0, -120.0), 2),  # slope brick 33 3x2 inverted without ribs between studs
    ('2444', 0, (80.0, -16.0, -120.0), 0),  # plate 2x2 with hole and split underside ribs
    ('3021', 0, (70.0, -24.0, -120.0), 1),  # plate 2x3
    ('2420', 0, (30.0, -24.0, -90.0), 3),  # plate 2x2 corner
    ('3680', 1, (40.0, -32.0, -100.0), 3),  # turntable 2x2 plate base
    ('3673', 7, (100.0, -6.0, -120.0), 1),  # technic pin
    ('2515a', 0, (100.0, -6.0, -120.0), 2),  # wheel 32x56 hard-plastic without inner supports
    ('3640', 0, (-40.0, -16.0, -120.0), 1),  # hinge plate 2x4 with articulated joint - female
    ('3747a', 0, (-30.0, -8.0, -120.0), 3),  # slope brick 33 3x2 inverted without ribs between studs
    ('2444', 0, (-80.0, -16.0, -120.0), 1),  # plate 2x2 with hole and split underside ribs
    ('3021', 0, (-70.0, -24.0, -120.0), 1),  # plate 2x3
    ('2420', 0, (-30.0, -24.0, -90.0), 1),  # plate 2x2 corner
    ('3680', 1, (-40.0, -32.0, -100.0), 3),  # turntable 2x2 plate base
    ('3673', 7, (-100.0, -6.0, -120.0), 1),  # technic pin
    ('2515a', 0, (-100.0, -6.0, -120.0), 3),  # wheel 32x56 hard-plastic without inner supports
    ('2419', 1, (0.0, -40.0, -90.0), 1),  # plate 3x6 without corners
    ('3679', 7, (40.0, -32.0, -100.0), 1),  # turntable 2x2 plate top
    ('3679', 7, (-40.0, -32.0, -100.0), 1),  # turntable 2x2 plate top
    ('3023b', 0, (0.0, -48.0, -110.0), 1),  # plate 1x2
    ('3794a', 0, (0.0, -48.0, -90.0), 1),  # plate 1x2 without groove with 1 centre stud
    ('3700', 0, (0.0, -64.0, -70.0), 1),  # technic brick 1x2 with hole
    ('3039', 0, (30.0, -64.0, -100.0), 2),  # slope brick 45 2x2
    ('3039', 0, (-30.0, -64.0, -100.0), 3),  # slope brick 45 2x2
    ('4732', 0, (0.0, -56.0, -180.0), 1),  # bracket 8x2x1 & 1 3
    ('3023b', 0, (0.0, -64.0, -110.0), 1),  # plate 1x2
    ('3020', 0, (0.0, -64.0, -260.0), 2),  # plate 2x4
    ('3021', 0, (-20.0, -72.0, -90.0), 3),  # plate 2x3
    ('3021', 0, (20.0, -72.0, -90.0), 3),  # plate 2x3
    ('3001', 1, (0.0, -96.0, -80.0), 1),  # brick 2x4
    ('3037', 1, (0.0, -120.0, -90.0), 1),  # slope brick 45 2x4
    ('4315', 0, (0.0, -128.0, -90.0), 0),  # hinge plate 1x4 with car roof holder
    ('4859', 0, (0.0, -72.0, -280.0), 0),  # wing 3x4 with 1x2 cutout without stud notches
    ('2507', 36, (0.0, -124.0, -104.0), 0),  # windscreen 10x4x2.333 canopy
    # Rear wheel supports and platform.
    ('3640', 1, (-40.0, -8.0, 120.0), 0),  # hinge plate 2x4 with articulated joint - female
    ('3021', 0, (-50.0, 0.0, 120.0), 0),  # plate 2x3
    ('3023b', 1, (-50.0, 8.0, 120.0), 3),  # plate 1x2
    ('2444', 1, (-80.0, -8.0, 120.0), 1),  # plate 2x2 with hole and split underside ribs
    ('3020', 0, (-60.0, -16.0, 120.0), 1),  # plate 2x4
    ('3680', 1, (-40.0, -24.0, 120.0), 1),  # turntable 2x2 plate base
    ('3673', 7, (-100.0, 2.0, 120.0), 0),  # technic pin
    ('2515a', 0, (-100.0, 2.0, 120.0), 3),  # wheel 32x56 hard-plastic without inner supports
    ('3640', 1, (40.0, -8.0, 120.0), 0),  # hinge plate 2x4 with articulated joint - female
    ('3021', 0, (50.0, 0.0, 120.0), 0),  # plate 2x3
    ('3023b', 1, (50.0, 8.0, 120.0), 3),  # plate 1x2
    ('2444', 1, (80.0, -8.0, 120.0), 0),  # plate 2x2 with hole and split underside ribs
    ('3020', 0, (60.0, -16.0, 120.0), 0),  # plate 2x4
    ('3680', 1, (40.0, -24.0, 120.0), 0),  # turntable 2x2 plate base
    ('3673', 7, (100.0, 2.0, 120.0), 0),  # technic pin
    ('2515a', 0, (100.0, 2.0, 120.0), 2),  # wheel 32x56 hard-plastic without inner supports
    ('3795', 0, (0.0, -32.0, 120.0), 0),  # plate 2x6
    ('3679', 7, (40.0, -24.0, 120.0), 0),  # turntable 2x2 plate top
    ('3679', 7, (-40.0, -24.0, 120.0), 0),  # turntable 2x2 plate top
    ('3031', 0, (0.0, -40.0, 120.0), 0),  # plate 4x4
    # Sideways rear police pod, with its original transparent details.
    ('4854', 1, (10.0, -106.0, 196.0), 4),  # slope brick 45 4x4 double inverted with open centre
    ('3068b', 0, (10.0, -106.0, 204.0), 4),  # tile 2x2 with groove
    ('4590', 0, (-20.0, -106.0, 220.0), 5),  # plate 1x2 with 2 offset hollow studs
    ('4590', 0, (40.0, -106.0, 220.0), 6),  # plate 1x2 with 2 offset hollow studs
    ('3004', 1, (-20.0, -106.0, 188.0), 6),  # brick 1x2
    ('3004', 1, (40.0, -106.0, 188.0), 6),  # brick 1x2
    ('3024', 0, (-20.0, -76.0, 188.0), 6),  # plate 1x1
    ('3024', 0, (40.0, -76.0, 188.0), 6),  # plate 1x1
    ('4623', 0, (10.0, -76.0, 188.0), 7),  # plate 1x2 with vertical bar on long side and long arm
    ('2431', 0, (10.0, -136.0, 188.0), 7),  # tile 1x4 with groove
    ('4033', 1, (10.0, -76.0, 116.0), 7),  # train window 1x4x3
    ('3855b', 36, (10.0, -72.5, 150.0), 7),  # glass for window 1x4x3 without handle
    ('2362ap53', 0, (-20.0, -106.0, 116.0), 6),  # panel 1x2x3 with space police i left pattern
    ('2362ap54', 0, (40.0, -106.0, 116.0), 5),  # panel 1x2x3 with space police i right pattern
    ('3623', 0, (-20.0, -96.0, 108.0), 5),  # plate 1x3
    ('3623', 0, (40.0, -96.0, 108.0), 5),  # plate 1x3
    ('4623', 0, (10.0, -76.0, 108.0), 7),  # plate 1x2 with vertical bar on long side and long arm
    ('3069b', 1, (-20.0, -106.0, 100.0), 5),  # tile 1x2 with groove
    ('3069b', 1, (40.0, -106.0, 100.0), 5),  # tile 1x2 with groove
    ('4625', 1, (10.0, -76.0, 100.0), 4),  # hinge tile 1x4
    ('4857', 1, (10.0, -106.0, 76.0), 4),  # slope brick 45 4x4 double with hinge
    ('3068b', 0, (10.0, -106.0, 68.0), 4),  # tile 2x2 with groove
    ('3023b', 1, (40.0, -106.0, 84.0), 6),  # plate 1x2
    ('3023b', 1, (40.0, -106.0, 92.0), 6),  # plate 1x2
    ('3023b', 1, (-20.0, -106.0, 84.0), 6),  # plate 1x2
    ('3023b', 1, (-20.0, -106.0, 92.0), 6),  # plate 1x2
    ('4873', 0, (10.0, -136.0, 100.0), 4),  # bar 1x6 with studs open
    ('6141', 36, (-40.0, -136.0, 124.0), 4),  # plate 1x1 round
    ('6141', 36, (60.0, -136.0, 124.0), 4),  # plate 1x1 round
    ('3957a', 36, (40.0, -136.0, 180.0), 4),  # antenna 4h with rounded top
    ('3957a', 36, (20.0, -136.0, 180.0), 4),  # antenna 4h with rounded top
    ('3957a', 36, (0.0, -136.0, 180.0), 4),  # antenna 4h with rounded top
    ('3957a', 36, (-20.0, -136.0, 180.0), 4),  # antenna 4h with rounded top
    # Compact pod mount and restored radio.
    ('3963', 0, (10.0, -64.0, 150.0), 1),  # brick 2x1 with positioning rockets
    ('4085b', 1, (30.0, -104.0, -10.0), 2),  # plate 1x1 with clip vertical thin u-clip
    ('3962a', 0, (50.0, -100.0, -10.0), 1),  # minifig radio with short handle
)


def build():
    chassis = Assembly("simplified_chassis")
    for stem, color, position, orientation in _LAYOUT:
        chassis.add(stem, color=color,
                    pose=Pose(_ROTATIONS[orientation], position))

    model = Assembly("Spy-Trak_105")
    # Axles differ by 8 LDU in height over their 240 LDU wheelbase.
    model.add(chassis, pose=spin((1, 0, 0), degrees(atan2(8, 240))))
    return model


if __name__ == "__main__":
    from brickagent import check

    model = build()
    check(model)
    model.write("model.mpd")
