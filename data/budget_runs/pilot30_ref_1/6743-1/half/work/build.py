"""83-piece Street Speeder, using only the original part/color inventory.

Retains the original wheelbase, striped hood and roof, windshield and spoiler.
Hidden bracing, hinged doors and layered trim are replaced with fewer pieces.
All positions use native LDraw units: X/Z horizontal, negative Y upward.
"""
from brickagent import Assembly, Pose

TURN_RIGHT = (0, 0, -1, 0, 1, 0, 1, 0, 0)
TURN_HALF = (-1, 0, 0, 0, 1, 0, 0, 0, -1)
TURN_LEFT = (0, 0, 1, 0, 1, 0, -1, 0, 0)
STRAIGHT = (1, 0, 0, 0, 1, 0, 0, 0, 1)
REAR_FACE = (-1, 0, 0, 0, 0, -1, 0, -1, 0)
FRONT_FACE = (-1, 0, 0, 0, 0, 1, 0, 1, 0)
FRONT_LEFT_LAMP = (0, 0, 1, 1, 0, 0, 0, 1, 0)
FRONT_RIGHT_LAMP = (0, 0, -1, -1, 0, 0, 0, 1, 0)
REAR_LEFT_LAMP = (0, 0, 1, -1, 0, 0, 0, -1, 0)
REAR_RIGHT_LAMP = (0, 0, -1, 1, 0, 0, 0, -1, 0)

# (part id, LDraw color, position, orientation)
PARTS = (

    # Chassis and the original four wheel assemblies.
    ('3035', 71, (0, 0, 0), TURN_RIGHT),
    ('3032', 71, (0, 0, -140), TURN_RIGHT),
    ('3036', 71, (0, -8, -60), TURN_HALF),
    ('2458', 71, (-30, -24, 40), TURN_LEFT),
    ('2458', 71, (30, -24, 40), TURN_RIGHT),
    ('2458', 71, (30, -24, -160), TURN_RIGHT),
    ('2458', 71, (-30, -24, -160), TURN_LEFT),
    ('55981', 71, (60, -14, -160), TURN_LEFT),
    ('30648', 256, (60, -14, -160), TURN_LEFT),
    ('55981', 71, (60, -14, 40), TURN_LEFT),
    ('30648', 256, (60, -14, 40), TURN_LEFT),
    ('55981', 71, (-60, -14, 40), TURN_RIGHT),
    ('30648', 256, (-60, -14, 40), TURN_RIGHT),
    ('55981', 71, (-60, -14, -160), TURN_RIGHT),
    ('30648', 256, (-60, -14, -160), TURN_RIGHT),

    # Deck supports and broad green body plates.
    ('3004', 2, (-30, -48, 40), TURN_LEFT),
    ('3004', 2, (30, -48, 40), TURN_LEFT),
    ('3001', 4, (0, -48, -160), STRAIGHT),
    ('3034', 2, (0, -48, 80), TURN_HALF),
    ('3034', 2, (0, -56, 60), TURN_HALF),
    ('3034', 2, (0, -56, 20), TURN_HALF),
    ('3034', 2, (0, -56, -160), TURN_HALF),
    ('3034', 2, (0, -48, -200), TURN_HALF),

    # Front and rear bumper mounts.
    ('30414', 0, (0, -40, -190), STRAIGHT),
    ('30414', 0, (0, -40, 70), TURN_HALF),
    ('3710', 0, (0, -8, 70), TURN_HALF),
    ('3710', 71, (0, -16, 70), TURN_HALF),
    ('3710', 0, (0, -8, -190), TURN_HALF),
    ('3710', 71, (0, -16, -190), TURN_HALF),

    # Windshield supports and hood.
    ('3022', 15, (-60, -16, -100), TURN_RIGHT),
    ('3022', 15, (60, -16, -100), TURN_RIGHT),
    ('3795', 72, (0, -24, -100), STRAIGHT),
    ('3660b', 2, (-60, -48, -110), STRAIGHT),
    ('3660b', 2, (60, -48, -110), STRAIGHT),
    ('3460', 2, (0, -56, -130), TURN_HALF),
    ('41770', 2, (-60, -64, -120), TURN_HALF),
    ('41769', 2, (60, -64, -120), TURN_HALF),
    ('3020', 0, (-20, -64, -120), TURN_RIGHT),
    ('3020', 0, (20, -64, -120), TURN_RIGHT),

    # Rear quarter panels, cabin and spoiler.
    ('41770', 2, (-60, -64, 20), TURN_HALF),
    ('41769', 2, (60, -64, 20), TURN_HALF),
    ('4286', 2, (-50, -88, -10), TURN_HALF),
    ('4286', 2, (50, -88, -10), TURN_HALF),
    ('58181', 47, (0, -88, -70), STRAIGHT),
    ('3032', 2, (0, -96, -40), STRAIGHT),
    ('3005', 2, (-50, -72, 90), TURN_LEFT),
    ('3005', 2, (50, -72, 90), TURN_LEFT),
    ('4162', 2, (0, -80, 90), TURN_HALF),

    # White and gray racing stripes.
    ('50950', 15, (-30, -72, -190), STRAIGHT),
    ('50950', 15, (30, -72, -190), STRAIGHT),
    ('50950', 71, (-10, -72, -190), STRAIGHT),
    ('50950', 71, (10, -72, -190), STRAIGHT),
    ('3069b', 15, (-30, -72, -140), TURN_LEFT),
    ('3069b', 15, (30, -72, -140), TURN_LEFT),
    ('3068b', 71, (0, -72, -140), TURN_LEFT),
    ('2431', 15, (-30, -104, -40), TURN_RIGHT),
    ('2431', 15, (30, -104, -40), TURN_RIGHT),
    ('3068b', 71, (0, -104, -20), TURN_RIGHT),
    ('3068b', 71, (0, -104, -60), TURN_RIGHT),
    ('3623', 15, (-30, -64, 50), TURN_LEFT),
    ('3623', 15, (30, -64, 50), TURN_LEFT),

    # Simplified bumpers, lights and number plates.
    ('3460', 2, (0, -30, 88), REAR_FACE),
    ('3460', 71, (0, -10, 88), REAR_FACE),
    ('3460', 2, (0, -30, -208), FRONT_FACE),
    ('3460', 71, (0, -10, -224), FRONT_FACE),
    ('3069b', 14, (0, -30, -224), FRONT_FACE),
    ('2412b', 0, (0, -10, -232), FRONT_FACE),
    ('54200', 47, (-70, -30, -216), FRONT_LEFT_LAMP),
    ('54200', 47, (70, -30, -216), FRONT_RIGHT_LAMP),
    ('3069b', 14, (0, -30, 104), REAR_FACE),
    ('2412b', 0, (0, -10, 104), REAR_FACE),
    ('54200', 57, (-70, -30, 88), REAR_LEFT_LAMP),
    ('54200', 57, (70, -30, 88), REAR_RIGHT_LAMP),

    # Door supports; the side panels are attached in build().
    ('3004', 2, (-50, -32, -40), TURN_RIGHT),
    ('4070', 70, (-50, -56, -50), TURN_LEFT),
    ('3004', 2, (50, -32, -40), TURN_RIGHT),
    ('4070', 70, (50, -56, -50), TURN_RIGHT),

    # Broad plates tie the bumper rows together.
    ('3020', 0, (0, -20, 96), REAR_FACE),
    ('3034', 2, (0, -20, -216), FRONT_FACE),
)

def build():
    """Return a fresh, connected model containing exactly 83 pieces."""
    model = Assembly("Street Speeder - reduced")
    for stem, color, position, rotation in PARTS:
        piece = model.add(stem, color=color, pose=Pose(rot=rotation, t=position))
        # A recessed side stud plus one backing plate clears the chassis.
        if stem == "4070":
            right = position[0] > 0
            orientation = Pose(rot=(0,-1,0, 0,0,-1, 1,0,0) if right else (0,1,0, 0,0,1, 1,0,0))
            backing = model.attach("3023b", color="reddish brown", to=piece.open[0],
                                   by=("hole", 0), orient=orientation)
            model.attach("3020", color="green", to=backing.stud[0],
                         by=("hole", 3 if right else 2), orient=orientation)
    return model

if __name__ == "__main__":
    from brickagent import check
    model = build()
    check(model)
    model.write("model.mpd")
