"""82-piece ship rebuilt from the original 109-piece inventory.

The full-length hull, wheel assemblies, white cabin, and full-height mast remain.
The blue keel and deck fillers are omitted; deck slopes sit on the yellow hull.
The bridge is one brick lower and its roof fittings use ordinary stud connections.
All coordinates are LDraw units, with negative Y pointing upward.
"""
from brickagent import Assembly, Pose


LONG = (1, 0, 0, 0, 1, 0, 0, 0, 1)
CROSS = (0, 0, 1, 0, 1, 0, -1, 0, 0)
CROSS_BACK = (0, 0, -1, 0, 1, 0, 1, 0, 0)
REVERSE = (-1, 0, 0, 0, 1, 0, 0, 0, -1)

# Part, colour, position, orientation. Positions preserve exact seated joins.
PARTS = (
    # Yellow hull
    ('3001', 'yellow', (-100, -24, 20), LONG),
    ('3001', 'yellow', (-20, -24, 20), LONG),
    ('3001', 'yellow', (60, -24, 20), LONG),
    ('3001', 'yellow', (140, -24, 20), LONG),
    ('3002', 'yellow', (-170, -24, 20), LONG),
    ('3002', 'yellow', (-230, -24, 20), LONG),
    ('3003', 'yellow', (200, -24, 20), LONG),
    ('3003', 'yellow', (200, -24, -20), LONG),
    ('3001', 'yellow', (140, -24, -20), LONG),
    ('3001', 'yellow', (60, -24, -20), LONG),
    ('3001', 'yellow', (-20, -24, -20), LONG),
    ('3001', 'yellow', (-100, -24, -20), LONG),
    ('3002', 'yellow', (-170, -24, -20), LONG),
    ('3002', 'yellow', (-230, -24, -20), LONG),
    ('3005', 'yellow', (-270, -24, 10), CROSS),
    # Red gunwales and cabin foundation
    ('3001', 'red', (160, -48, 20), LONG),
    ('3001', 'red', (160, -48, -20), LONG),
    ('3002', 'red', (-270, -48, 0), LONG),
    ('3002', 'red', (-210, -48, 0), LONG),
    ('3001', 'red', (220, -48, 0), CROSS),
    ('3001', 'red', (100, -48, 0), CROSS),
    ('3008', 'red', (-200, -48, 30), LONG),
    ('3008', 'red', (-200, -48, -30), LONG),
    ('3009', 'red', (-60, -48, 30), LONG),
    ('3009', 'red', (-60, -48, -30), LONG),
    ('3010', 'red', (40, -48, 30), LONG),
    ('3010', 'red', (40, -48, -30), LONG),
    # Blue bow and lower cabin supports
    ('3001', 'blue', (-320, -72, 0), LONG),
    ('3010', 'blue', (-180, -72, 30), LONG),
    ('3010', 'blue', (-180, -72, -30), LONG),
    ('3001', 'blue', (-240, -72, 0), CROSS),
    ('3001', 'white', (200, -72, 0), CROSS),
    ('3004', 'blue', (-280, -72, 30), LONG),
    ('3004', 'blue', (-280, -72, -30), LONG),
    ('3004', 'red', (-190, -72, 0), CROSS),
    # Recessed deck slopes
    ('3299', 'red', (-40, -48, 0), LONG),
    ('3300', 'red', (-120, -48, 0), LONG),
    ('3300', 'red', (40, -48, 0), LONG),
    # Cabin rear wall and wheel supports
    ('3001', 'white', (200, -96, 0), CROSS),
    ('3010', 'yellow', (-190, -96, 0), CROSS),
    ('3010', 'yellow', (-240, -96, 10), LONG),
    ('3010', 'yellow', (-240, -96, -10), LONG),
    ('3003', 'white', (200, -120, 20), LONG),
    ('3003', 'white', (200, -120, -20), LONG),
    # Black wheel assemblies
    ('3137c05', 'black', (-260, -120, 0), CROSS),
    ('3137c05', 'black', (-220, -120, 0), CROSS),
    # White cabin frames and side panes
    ('3853', 'white', (90, -120, 0), CROSS),
    ('3853', 'white', (140, -120, -30), LONG),
    ('3853', 'white', (140, -120, 30), REVERSE),
    ('3854', 'white', (174, -116, 34), CROSS),
    ('3854', 'white', (174, -116, -34), CROSS),
    ('3854', 'white', (106, -116, -34), CROSS_BACK),
    ('3854', 'white', (106, -116, 34), CROSS_BACK),
    # Yellow mast with red crossbar tips
    ('3004', 'yellow', (-210, -144, 0), CROSS_BACK),
    ('3004', 'yellow', (-210, -168, 0), CROSS_BACK),
    ('3004', 'yellow', (-210, -192, 0), CROSS_BACK),
    ('3004', 'yellow', (-210, -216, 0), CROSS_BACK),
    ('3004', 'yellow', (-210, -240, 0), CROSS_BACK),
    ('3010', 'yellow', (-210, -264, 0), CROSS_BACK),
    ('3004', 'yellow', (-210, -288, 0), CROSS_BACK),
    ('3005', 'red', (-210, -288, -30), CROSS_BACK),
    ('3005', 'red', (-210, -288, 30), CROSS_BACK),
    ('3004', 'yellow', (-210, -312, 0), CROSS_BACK),
    ('3004', 'yellow', (-210, -336, 0), CROSS_BACK),
    # Cabin ceiling and bridge
    ('3034', 'red', (140, -128, 20), LONG),
    ('3034', 'red', (140, -128, -20), LONG),
    ('3005', 'blue', (210, -152, 30), LONG),
    ('3005', 'red', (210, -176, 30), LONG),
    ('3004', 'red', (160, -152, 30), LONG),
    ('3004', 'red', (160, -152, -30), LONG),
    ('3004', 'trans clear', (120, -152, 30), LONG),
    ('3004', 'trans clear', (120, -152, -30), LONG),
    ('3004', 'trans clear', (170, -152, 0), CROSS),
    ('3004', 'trans clear', (90, -152, 20), CROSS),
    ('3004', 'trans clear', (90, -152, -20), CROSS),
    # Bridge roof and fittings
    ('3020', 'red', (160, -160, 20), LONG),
    ('3020', 'red', (160, -160, -20), LONG),
    ('3021', 'red', (90, -160, 20), LONG),
    ('3021', 'red', (90, -160, -20), LONG),
    ('3005', 'blue', (210, -200, 30), LONG),
    ('3003', 'red', (120, -184, 0), LONG),
    ('3004', 'red', (130, -208, 0), CROSS),
)


def build():
    """Return one connected ship using only available original pieces."""
    model = Assembly("Ship")
    for stem, colour, position, rotation in PARTS:
        model.add(stem, color=colour, pose=Pose(rot=rotation, t=position))
    return model


if __name__ == "__main__":
    from brickagent import check

    model = build()
    check(model)
    model.write("model.mpd")
