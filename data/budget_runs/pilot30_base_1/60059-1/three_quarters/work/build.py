"""137-piece logging truck, reduced from the original 182-piece model.

The cab, six wheels, load stakes and chains, roof rack, and three-finger
crane retain the original outline. Redundant underframe layers and small
fittings are omitted. The side tanks are one plate thinner. The crane is
aligned with the stud grid and seated directly on the chassis, eliminating
its concealed axle and turntable hardware.

All placements below are in LDraw units. Each row contains:
part, color, x, y, z, followed by the row-major 3x3 orientation matrix.
No files from original/ are required to build this model.
"""

from brickagent import Assembly, Pose

_CHASSIS_AND_CAB = """
4488 0 -90 -4 80 1 0 0 0 1 0 0 0 1  # plate 2x2 with 1 wheel pin
4488 0 -130 -4 80 -1 0 0 0 1 0 0 0 -1  # plate 2x2 with 1 wheel pin
4488 0 -90 -4 0 1 0 0 0 1 0 0 0 1  # plate 2x2 with 1 wheel pin
4488 0 -130 -4 0 -1 0 0 0 1 0 0 0 -1  # plate 2x2 with 1 wheel pin
4488 0 -90 -4 -240 1 0 0 0 1 0 0 0 1  # plate 2x2 with 1 wheel pin
4488 0 -130 -4 -240 -1 0 0 0 1 0 0 0 -1  # plate 2x2 with 1 wheel pin
3021 2 -110 -12 70 0 0 -1 0 1 0 1 0 0  # plate 2x3
11215 71 -110 -20 110 -1 0 0 0 1 0 0 0 -1  # bracket 5x2x1.333 with understud in centre
32001 0 -110 -20 140 -1 0 0 0 1 0 0 0 -1  # technic plate 2x6 with holes
32001 0 -110 -28 100 0 0 1 0 1 0 -1 0 0  # technic plate 2x6 with holes
2465 0 -120 -28 -120 0 0 1 0 1 0 -1 0 0  # brick 1x16
2465 0 -100 -28 -120 0 0 1 0 1 0 -1 0 0  # brick 1x16
3795 71 -110 -36 40 0 0 1 0 1 0 -1 0 0  # plate 2x6
93274 14 -100 -36 -120 0 0 -1 0 1 0 1 0 0  # bracket 1x2 - 2x4
30165 72 -62 -16 -100 0 -1 0 0 0 -1 1 0 0  # brick 2x2 with curved top and 2 studs on top
30165 72 -62 -16 -140 0 -1 0 0 0 -1 1 0 0  # brick 2x2 with curved top and 2 studs on top
6636 0 -54 -16 -120 0 -1 0 0 0 -1 1 0 0  # tile 1x6
93274 14 -120 -36 -120 0 0 1 0 1 0 -1 0 0  # bracket 1x2 - 2x4
30165 72 -158 -16 -140 0 1 0 0 0 -1 -1 0 0  # brick 2x2 with curved top and 2 studs on top
30165 72 -158 -16 -100 0 1 0 0 0 -1 -1 0 0  # brick 2x2 with curved top and 2 studs on top
6636 0 -166 -16 -120 0 1 0 0 0 -1 -1 0 0  # tile 1x6
3795 71 -110 -36 -200 0 0 1 0 1 0 -1 0 0  # plate 2x6
50745 0 -70 -36 80 0 0 -1 0 1 0 1 0 0  # vehicle, mudguard 4x2 1 2x1 2 3 with arch round
50745 0 -150 -36 80 0 0 1 0 1 0 -1 0 0  # vehicle, mudguard 4x2 1 2x1 2 3 with arch round
50745 0 -70 -36 0 0 0 -1 0 1 0 1 0 0  # vehicle, mudguard 4x2 1 2x1 2 3 with arch round
50745 0 -150 -36 0 0 0 1 0 1 0 -1 0 0  # vehicle, mudguard 4x2 1 2x1 2 3 with arch round
50745 0 -70 -36 -240 0 0 -1 0 1 0 1 0 0  # vehicle, mudguard 4x2 1 2x1 2 3 with arch round
50745 0 -150 -36 -240 0 0 1 0 1 0 -1 0 0  # vehicle, mudguard 4x2 1 2x1 2 3 with arch round
87609 2 -110 -52 -290 1 0 0 0 1 0 0 0 1  # plate 2x6x0.667 with four studs on side and four raised
3666 2 -110 -44 -250 1 0 0 0 1 0 0 0 1  # plate 1x6
3021 2 -80 -44 -220 1 0 0 0 1 0 0 0 1  # plate 2x3
3021 2 -140 -44 -220 1 0 0 0 1 0 0 0 1  # plate 2x3
3710 14 -160 -52 -260 0 0 1 0 1 0 -1 0 0  # plate 1x4
3710 14 -60 -52 -260 0 0 1 0 1 0 -1 0 0  # plate 1x4
3666 14 -110 -52 -210 -1 0 0 0 1 0 0 0 -1  # plate 1x6
87544 2 -130 -124 -210 1 0 0 0 1 0 0 0 1  # panel 1x2x3 reinforced with hollow studs
87544 2 -90 -124 -210 1 0 0 0 1 0 0 0 1  # panel 1x2x3 reinforced with hollow studs
87544 2 -160 -124 -220 0 0 -1 0 1 0 1 0 0  # panel 1x2x3 reinforced with hollow studs
87544 2 -60 -124 -220 0 0 1 0 1 0 -1 0 0  # panel 1x2x3 reinforced with hollow studs
3822 2 -60 -76 -290 1 0 0 0 1 0 0 0 1  # door 1x3x1 left
3821 2 -160 -76 -290 1 0 0 0 1 0 0 0 1  # door 1x3x1 right
3829c01 1 -90 -60 -290 1 0 0 0 1 0 0 0 1  # car steering stand and wheel complete
87609 2 -110 -66 -316 -1 0 0 0 0 1 0 1 0  # plate 2x6x0.667 with four studs on side and four raised
32001 0 -110 -16 -308 1 0 0 0 0 -1 0 1 0  # technic plate 2x6 with holes
3021 2 -130 -26 -316 0 0 1 1 0 0 0 1 0  # plate 2x3
3021 2 -90 -26 -316 0 0 1 1 0 0 0 1 0  # plate 2x3
6636 0 -110 -6 -324 -1 0 0 0 0 1 0 1 0  # tile 1x6
2412b 0 -90 -26 -324 -1 0 0 0 0 1 0 1 0  # tile 1x2 grille with groove
2412b 0 -130 -26 -324 -1 0 0 0 0 1 0 1 0  # tile 1x2 grille with groove
2412b 0 -90 -46 -324 -1 0 0 0 0 1 0 1 0  # tile 1x2 grille with groove
2412b 0 -130 -46 -324 -1 0 0 0 0 1 0 1 0  # tile 1x2 grille with groove
6141 57 -60 -46 -316 0 0 1 1 0 0 0 1 0  # plate 1x1 round
6141 57 -160 -46 -316 0 0 1 1 0 0 0 1 0  # plate 1x1 round
54200 47 -60 -26 -308 0 0 -1 -1 0 0 0 1 0  # slope brick 31 1x1x0.667
54200 47 -160 -26 -308 0 0 1 1 0 0 0 1 0  # slope brick 31 1x1x0.667
11477 2 -70 -66 -308 0 0 -1 -1 0 0 0 1 0  # slope brick curved 2x1
11477 2 -150 -66 -308 0 0 1 1 0 0 0 1 0  # slope brick curved 2x1
3069b 2 -110 -66 -324 -1 0 0 0 0 1 0 1 0  # tile 1x2 with groove
4176 47 -110 -124 -290 1 0 0 0 1 0 0 0 1  # windscreen 2x6x2
32028 0 -130 -132 -290 1 0 0 0 1 0 0 0 1  # plate 1x2 with door rail
32028 0 -90 -132 -290 1 0 0 0 1 0 0 0 1  # plate 1x2 with door rail
3666 0 -110 -132 -210 1 0 0 0 1 0 0 0 1  # plate 1x6
4085c 0 -160 -132 -230 0 0 1 0 1 0 -1 0 0  # plate 1x1 with clip vertical thick u-clip
4085c 0 -160 -132 -290 0 0 1 0 1 0 -1 0 0  # plate 1x1 with clip vertical thick u-clip
4085c 0 -60 -132 -230 0 0 -1 0 1 0 1 0 0  # plate 1x1 with clip vertical thick u-clip
4085c 0 -60 -132 -290 0 0 -1 0 1 0 1 0 0  # plate 1x1 with clip vertical thick u-clip
48336 0 -24.444 -118 -277.272 0 -0.707106781187 0.707106781187 1 0 0 0 0.707106781187 0.707106781187  # plate 1x2 with handle type 2
48336 0 -195.556 -118 -277.272 0 0.707106781187 -0.707106781187 -1 0 0 0 0.707106781187 0.707106781187  # plate 1x2 with handle type 2
3666 2 -110 -140 -210 1 0 0 0 1 0 0 0 1  # plate 1x6
58176 57 -40 -124 -230 1 0 0 0 1 0 0 0 1  # cylinder domed 1x1x1.667 with bar
58176 57 -180 -124 -230 1 0 0 0 1 0 0 0 1  # cylinder domed 1x1x1.667 with bar
52031 2 -110 -148 -230 1 0 0 0 1 0 0 0 1  # slope brick 45 4x6x0.667 double curved
2555 72 -140 -156 -230 0 0 -1 0 1 0 1 0 0  # tile 1x1 with clip
2555 72 -80 -156 -230 0 0 -1 0 1 0 1 0 0  # tile 1x1 with clip
92589 148 -180 -162.485 -228.06 0 1 0 0.241919107756 0 -0.970296421359 -0.970296421359 0 -0.241919107756  # door 1x4x6 lattice
3021 2 -90 -44 -150 0 0 1 0 1 0 -1 0 0  # plate 2x3
3021 2 -130 -44 -150 0 0 1 0 1 0 -1 0 0  # plate 2x3
3666 2 -110 -44 -110 1 0 0 0 1 0 0 0 1  # plate 1x6
3666 2 -110 -44 30 1 0 0 0 1 0 0 0 1  # plate 1x6
3032 2 -110 -44 -40 0 0 -1 0 1 0 1 0 0  # plate 4x6
3021 2 -90 -44 70 0 0 1 0 1 0 -1 0 0  # plate 2x3
3021 2 -130 -44 70 0 0 1 0 1 0 -1 0 0  # plate 2x3
6583 0 -110 -52 -170 1 0 0 0 1 0 0 0 1  # plate 1x6 with train wagon end
6583 0 -110 -52 90 -1 0 0 0 1 0 0 0 -1  # plate 1x6 with train wagon end
6636 0 -120 -52 20 0 0 1 0 1 0 -1 0 0  # tile 1x6
6636 0 -100 -52 20 0 0 1 0 1 0 -1 0 0  # tile 1x6
6636 0 -120 -52 -100 0 0 1 0 1 0 -1 0 0  # tile 1x6
6636 0 -100 -52 -100 0 0 1 0 1 0 -1 0 0  # tile 1x6
92280 71 -140 -52 -120 0 0 -1 0 1 0 1 0 0  # plate 1x2 with single clip on top
92280 71 -80 -52 -120 0 0 -1 0 1 0 1 0 0  # plate 1x2 with single clip on top
92280 71 -80 -52 40 0 0 1 0 1 0 -1 0 0  # plate 1x2 with single clip on top
92280 71 -140 -52 40 0 0 1 0 1 0 -1 0 0  # plate 1x2 with single clip on top
87617 0 -160 -58 30 0 0 -1 0 1 0 1 0 0  # cylinder 1x1x4.333 with handle
87617 0 -60 -58 30 0 0 1 0 1 0 -1 0 0  # cylinder 1x1x4.333 with handle
87617 0 -160 -58 -110 0 0 -1 0 1 0 1 0 0  # cylinder 1x1x4.333 with handle
87617 0 -60 -58 -110 0 0 1 0 1 0 -1 0 0  # cylinder 1x1x4.333 with handle
92338-f2 72 -60 -156 -110 0 0 -1 0 1 0 1 0 0  # minifig chain 6l with 6l span catenary
92338-f2 72 -60 -156 30 0 0 -1 0 1 0 1 0 0  # minifig chain 6l with 6l span catenary
"""

_CRANE = """
3941 14 -110 -52 140 1 0 0 0 1 0 0 0 1  # brick 2x2 round without reinforcement
4032b 71 -110 -60 140 1 0 0 0 1 0 0 0 1  # plate 2x2 round with reduced axlehole
3941 14 -110 -84 140 1 0 0 0 1 0 0 0 1  # brick 2x2 round without reinforcement
6232 14 -110 -108 140 1 0 0 0 1 0 0 0 1  # brick 2x2 with pin and axlehole
11212 72 -120.000929352296 -116 150.000465893666 1 0 0 0 1 0 0 0 1  # plate 3x3
2458 72 -100.00322888541 -148 139.999468491571 0 0 -1 0 1 0 1 0 0  # brick 1x2 with pin
63869 71 -79.99995222501 -118 159.99974556084 0 0 -1 1 0 0 0 -1 0  # technic cross block 3x2 axle triple pin
32062 4 -79.99995222501 -128 159.99974556084 0 0 -1 1 0 0 0 -1 0  # technic axle 2 notched
30552 0 -79.99995222501 -148 159.99974556084 -1 0 0 0 0 1 0 1 0  # hinge arm locking with single finger and axlehole
4079 1 -130.000086259832 -124 160.002295033302 1 0 0 0 1 0 0 0 1  # minifig seat 2x2
30387 14 -79.999178867297 -200.426 131.716243100891 0.000001758787 0.000001758787 1 -0.707106781187 0.707106781187 0 -0.707106781184 -0.707106781184 0.0000024873  # hinge brick 1x4 locking double, two finger end with 9 teeth
30387 14 -80.000377493753 -238.711 39.289873749048 0 0 1 0 1 0 -1 0 0  # hinge brick 1x4 locking double, two finger end with 9 teeth
30396 14 -79.999982084922 -208.713 -10.709687857467 -1 0 0 0 0 1 0 1 0  # hinge 1x2 locking with 2 fingers and towball socket, 9 teeth
4032b 14 -49.999987460775 -168.712 -10.709675581503 0 1 0 0 0 -1 -1 0 0  # plate 2x2 round with reduced axlehole
4085c 0 -57.999985480116 -158.712 -20.709679789634 0 1 0 0 0 -1 -1 0 0  # plate 1x1 with clip vertical thick u-clip
2420 72 -57.999993664091 -178.712 -0.709683373536 0 1 0 1 0 0 0 0 -1  # plate 2x2 corner
3022 71 -65.999981867161 -168.712 -10.709685673573 0 1 0 1 0 0 0 0 -1  # plate 2x2
3700 14 -89.999980292971 -178.712 -10.709691949454 0 1 0 0 0 -1 -1 0 0  # technic brick 1x2 with hole
6628 0 -79.999982084922 -188.712 -10.709687857467 0 1 0 1 0 0 0 0 -1  # technic pin towball with friction
3022 71 -97.9999824043 -168.712 -10.709697949537 0 1 0 1 0 0 0 0 -1  # plate 2x2
4085c 0 -105.999970607369 -158.712 -20.709700249574 0 1 0 0 0 -1 -1 0 0  # plate 1x1 with clip vertical thick u-clip
2420 72 -105.999978791345 -178.712 -0.709703833476 0 1 0 1 0 0 0 0 -1  # plate 2x2 corner
4150 14 -113.99997871878 -168.712 -10.709698225336 0 1 0 1 0 0 0 0 -1  # tile 2x2 round with cross underside stud
30374 14 -117.99997472841 -138.712 -20.709704341561 0 1 0 1 0 0 0 0 -1  # bar 4l lightsaber blade
92220 14 -61.999977673556 -138.712 -20.709675973445 -1 0.000002469834 -0.000002026289 0.000003160678 0.857166682674 -0.51503910347 0.000000464806 -0.515039103474 -0.857166682678  # claw hooked with clip
92220 14 -77.999981896214 -138.712 -20.70968797361 1 -0.000002469834 0.000002026289 0.000003160678 0.857166682674 -0.51503910347 -0.000000464806 0.515039103474 0.857166682678  # claw hooked with clip
92220 14 -93.999978210694 -138.712 -20.709688249409 -1 0.000002469834 -0.000002026289 0.000003160678 0.857166682674 -0.51503910347 0.000000464806 -0.515039103474 -0.857166682678  # claw hooked with clip
"""

_WHEELS = """
6014a 71 -60 1 80 0 0 -1 0 1 0 1 0 0  # wheel rim 12x11 with round hole
87697 256 -54 1 80 0 0 -1 0 1 0 1 0 0  # tyre 12 40x11 wide with centre band
6014a 71 -160 1 80 0 0 1 0 1 0 -1 0 0  # wheel rim 12x11 with round hole
87697 256 -166 1 80 0 0 1 0 1 0 -1 0 0  # tyre 12 40x11 wide with centre band
6014a 71 -60 1 0 0 0 -1 0 1 0 1 0 0  # wheel rim 12x11 with round hole
87697 256 -54 1 0 0 0 -1 0 1 0 1 0 0  # tyre 12 40x11 wide with centre band
6014a 71 -160 1 0 0 0 1 0 1 0 -1 0 0  # wheel rim 12x11 with round hole
87697 256 -166 1 0 0 0 1 0 1 0 -1 0 0  # tyre 12 40x11 wide with centre band
6014a 71 -60 1 -240 0 0 -1 0 1 0 1 0 0  # wheel rim 12x11 with round hole
87697 256 -54 1 -240 0 0 -1 0 1 0 1 0 0  # tyre 12 40x11 wide with centre band
6014a 71 -160 1 -240 0 0 1 0 1 0 -1 0 0  # wheel rim 12x11 with round hole
87697 256 -166 1 -240 0 0 1 0 1 0 -1 0 0  # tyre 12 40x11 wide with centre band
"""


def build():
    """Return the connected truck using only the available original pieces."""
    model = Assembly("Reduced logging truck")
    for section in (_CHASSIS_AND_CAB, _CRANE, _WHEELS):
        for row in section.strip().splitlines():
            values = row.partition("#")[0].split()
            stem, color = values[:2]
            position = tuple(map(float, values[2:5]))
            rotation = tuple(map(float, values[5:14]))
            model.add(stem, color=int(color), pose=Pose(rot=rotation, t=position))
    return model


if __name__ == "__main__":
    from brickagent import check, connections, parts

    truck = build()
    assert len(parts(truck)) <= 137
    assert len(connections(truck).components) == 1
    check(truck)
    truck.write("model.mpd")
