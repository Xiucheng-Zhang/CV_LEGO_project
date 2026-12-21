"""A 52-piece repair truck retaining the cab, cupboards and lifting basket."""
from brickagent import Assembly, Pose


def build():
    model = Assembly("reduced_repair_truck")
    # Plate 2x2 with 1 wheel pin
    model.add('4488', color=0, pose=Pose((-1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, -1.0), (-20.0, -8.0, 80.0)))
    # Plate 2x2 with 1 wheel pin
    model.add('4488', color=0, pose=Pose((1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0), (20.0, -8.0, 80.0)))
    # Plate 2x2 with 1 wheel pin
    model.add('4488', color=0, pose=Pose((-1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, -1.0), (-20.0, -8.0, -80.0)))
    # Plate 2x2 with 1 wheel pin
    model.add('4488', color=0, pose=Pose((1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0), (20.0, -8.0, -80.0)))
    # Plate 4x12
    model.add('3029', color=71, pose=Pose((0.0, 0.0, -1.0, 0.0, 1.0, 0.0, 1.0, 0.0, 0.0), (0.0, -16.0, 0.0)))
    # Slope brick 45 6x1 double inverted with open centre
    model.add('52501', color=14, pose=Pose((0.0, 0.0, -1.0, 0.0, 1.0, 0.0, 1.0, 0.0, 0.0), (0.0, -40.0, -110.0)))
    # Vehicle, mudguard 4x2 1 2x1 2 3 with arch round
    model.add('50745', color=72, pose=Pose((0.0, 0.0, -1.0, 0.0, 1.0, 0.0, 1.0, 0.0, 0.0), (40.0, -40.0, -80.0)))
    # Vehicle, mudguard 4x2 1 2x1 2 3 with arch round
    model.add('50745', color=72, pose=Pose((0.0, 0.0, 1.0, 0.0, 1.0, 0.0, -1.0, 0.0, 0.0), (-40.0, -40.0, -80.0)))
    # Vehicle, mudguard 4x2 1 2x1 2 3 with arch round
    model.add('50745', color=72, pose=Pose((0.0, 0.0, -1.0, 0.0, 1.0, 0.0, 1.0, 0.0, 0.0), (40.0, -40.0, 80.0)))
    # Vehicle, mudguard 4x2 1 2x1 2 3 with arch round
    model.add('50745', color=72, pose=Pose((0.0, 0.0, 1.0, 0.0, 1.0, 0.0, -1.0, 0.0, 0.0), (-40.0, -40.0, 80.0)))
    # Plate 1x4
    model.add('3710', color=72, pose=Pose((0.0, 0.0, 1.0, 0.0, 1.0, 0.0, -1.0, 0.0, 0.0), (-50.0, -48.0, -80.0)))
    # Plate 1x4
    model.add('3710', color=72, pose=Pose((0.0, 0.0, 1.0, 0.0, 1.0, 0.0, -1.0, 0.0, 0.0), (50.0, -48.0, -80.0)))
    # Brick 1x4 with studs on side
    model.add('30414', color=0, pose=Pose((1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0), (0.0, -48.0, -110.0)))
    # Plate 2x4
    model.add('3020', color=71, pose=Pose((1.0, 0.0, 0.0, 0.0, 0.0, -1.0, 0.0, 1.0, 0.0), (0.0, -28.0, -128)))
    # Slope brick 31 1x1x0.667
    model.add('54200', color=47, pose=Pose((0.0, 0.0, 1.0, 1.0, 0.0, 0.0, 0.0, 1.0, 0.0), (-30, -38, -128)))
    # Slope brick 31 1x1x0.667
    model.add('54200', color=47, pose=Pose((0.0, 0.0, -1.0, -1.0, 0.0, 0.0, 0.0, 1.0, 0.0), (30, -38, -128)))
    # Tile 1x6
    model.add('6636', color=72, pose=Pose((-1, 0, 0, 0, 0, 1, 0, 1, 0), (0, -18, -136)))
    # Slope brick 45 2x2
    model.add('3039', color=14, pose=Pose((1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0), (-40.0, -72.0, -110.0)))
    # Slope brick 45 2x2
    model.add('3039', color=14, pose=Pose((1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0), (0.0, -72.0, -110.0)))
    # Slope brick 45 2x2
    model.add('3039', color=14, pose=Pose((1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0), (40.0, -72.0, -110.0)))
    # Door 1x3x1 left
    model.add('3822', color=14, pose=Pose((1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0), (50.0, -72.0, -90.0)))
    # Door 1x3x1 right
    model.add('3821', color=14, pose=Pose((1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0), (-50.0, -72.0, -90.0)))
    # Plate 6x10
    model.add('3033', color=72, pose=Pose((0.0, 0.0, -1.0, 0.0, 1.0, 0.0, 1.0, 0.0, 0.0), (0.0, -48.0, 60.0)))
    # Windscreen 2x6x2
    model.add('4176', color=40, pose=Pose((1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0), (0.0, -120.0, -90.0)))
    # Brick 1x2
    model.add('3004', color=14, pose=Pose((0.0, 0.0, -1.0, 0.0, 1.0, 0.0, 1.0, 0.0, 0.0), (-50.0, -72.0, -20.0)))
    # Brick 1x2
    model.add('3004', color=14, pose=Pose((0.0, 0.0, -1.0, 0.0, 1.0, 0.0, 1.0, 0.0, 0.0), (50.0, -72.0, -20.0)))
    # Brick 1x4
    model.add('3010', color=14, pose=Pose((1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0), (0.0, -72.0, -10)))
    # Brick 2x3
    model.add('3002', color=71, pose=Pose((0.0, 0.0, -1.0, 0.0, 1.0, 0.0, 1.0, 0.0, 0.0), (20, -72, 70)))
    # Brick 1x4
    model.add('3010', color=14, pose=Pose((-1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, -1.0), (0.0, -96.0, -10.0)))
    # Brick 1x2x2
    model.add('3245a', color=14, pose=Pose((0.0, 0.0, -1.0, 0.0, 1.0, 0.0, 1.0, 0.0, 0.0), (-50.0, -120.0, -20.0)))
    # Brick 1x2x2
    model.add('3245a', color=14, pose=Pose((0.0, 0.0, -1.0, 0.0, 1.0, 0.0, 1.0, 0.0, 0.0), (50.0, -120.0, -20.0)))
    # Slope brick 45 4x6x0.667 double curved
    model.add('52031', color=14, pose=Pose((1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0), (0.0, -136.0, -30.0)))
    # Plate 1x6
    model.add('3666', color=15, pose=Pose((1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0), (0.0, -128.0, -10.0)))
    # Tile 1x2 with groove
    model.add('3069b', color=57, pose=Pose((1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0), (-40.0, -136.0, -10.0)))
    # Tile 1x2 with groove
    model.add('3069b', color=57, pose=Pose((1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0), (40.0, -136.0, -10.0)))
    # Container cupboard 2x3x2 with solid studs
    model.add('4532', color=71, pose=Pose((0.0, 0.0, 1.0, 0.0, 1.0, 0.0, -1.0, 0.0, 0.0), (-40.0, -96.0, 70.0)))
    # Container cupboard 2x3x2 door
    model.add('4533', color=15, pose=Pose((-1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, -1.0), (-57.0, -92.0, 94.0)))
    # Container cupboard 2x3x2 with solid studs
    model.add('4532', color=71, pose=Pose((0.0, 0.0, 1.0, 0.0, 1.0, 0.0, -1.0, 0.0, 0.0), (-40.0, -96.0, 130.0)))
    # Container cupboard 2x3x2 door
    model.add('4533', color=15, pose=Pose((-1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, -1.0), (-57.0, -92.0, 154.0)))
    # Tile 1x6
    model.add('6636', color=14, pose=Pose((0.0, 0.0, 1.0, 0.0, 1.0, 0.0, -1.0, 0.0, 0.0), (-50.0, -104.0, 100)))
    # Tile 1x6
    model.add('6636', color=14, pose=Pose((0.0, 0.0, 1.0, 0.0, 1.0, 0.0, -1.0, 0.0, 0.0), (-30.0, -104.0, 100)))
    # Hinge brick 1x6 locking double
    model.add('30388', color=71, pose=Pose((0.0, 0.0, -1.0, 0.0, 1.0, 0.0, 1.0, 0.0, 0.0), (30.0, -96.0, 120.0)))
    # Hinge brick 1x2 locking double, two finger end with 9 teeth
    model.add('30386', color=71, pose=Pose((0.0, 0.0, -1.0, 1.0, 0.0, 0.0, 0.0, -1.0, 0.0), (30.0, -56.0, 200.0)))
    # Crane basket 3x2x2 with click lock hinge
    model.add('51858', color=15, pose=Pose((-1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, -1.0), (30.0, 4.0, 220.0)))
    # Wheel rim 12x11 with round hole
    model.add('6014a', color=71, pose=Pose((0.0, 0.0, -1.0, 0.0, 1.0, 0.0, 1.0, 0.0, 0.0), (50.0, -3.0, -80.0)))
    # Tyre 12 40x11 wide
    model.add('6015', color=256, pose=Pose((0.0, 0.0, -1.0, 0.0, 1.0, 0.0, 1.0, 0.0, 0.0), (56.0, -3.0, -80.0)))
    # Wheel rim 12x11 with round hole
    model.add('6014a', color=71, pose=Pose((0.0, 0.0, 1.0, 0.0, 1.0, 0.0, -1.0, 0.0, 0.0), (-50.0, -3.0, -80.0)))
    # Tyre 12 40x11 wide
    model.add('6015', color=256, pose=Pose((0.0, 0.0, 1.0, 0.0, 1.0, 0.0, -1.0, 0.0, 0.0), (-56.0, -3.0, -80.0)))
    # Wheel rim 12x11 with round hole
    model.add('6014a', color=71, pose=Pose((0.0, 0.0, -1.0, 0.0, 1.0, 0.0, 1.0, 0.0, 0.0), (50.0, -3.0, 80.0)))
    # Tyre 12 40x11 wide
    model.add('6015', color=256, pose=Pose((0.0, 0.0, -1.0, 0.0, 1.0, 0.0, 1.0, 0.0, 0.0), (56.0, -3.0, 80.0)))
    # Wheel rim 12x11 with round hole
    model.add('6014a', color=71, pose=Pose((0.0, 0.0, 1.0, 0.0, 1.0, 0.0, -1.0, 0.0, 0.0), (-50.0, -3.0, 80.0)))
    # Tyre 12 40x11 wide
    model.add('6015', color=256, pose=Pose((0.0, 0.0, 1.0, 0.0, 1.0, 0.0, -1.0, 0.0, 0.0), (-56.0, -3.0, 80.0)))
    return model


if __name__ == "__main__":
    from brickagent import check
    check(build())
