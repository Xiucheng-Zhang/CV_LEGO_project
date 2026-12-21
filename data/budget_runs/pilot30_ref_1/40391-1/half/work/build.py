"""77-piece Stormtrooper relief using only the original set inventory.

The four backing plates and two long frame bricks preserve the display size.
The helmet uses shallow, overlapping plates in place of the original infill.
All coordinates are LDU in the panel frame; the finished display tilts 60 degrees.
"""
from math import sqrt
from brickagent import Assembly, Pose, spin, check


def build():
    panel = Assembly("Stormtrooper relief")

    identity = (1, 0, 0, 0, 1, 0, 0, 0, 1)
    quarter = (0, 0, -1, 0, 1, 0, 1, 0, 0)
    half = (-1, 0, 0, 0, 1, 0, 0, 0, -1)
    reverse_quarter = (0, 0, 1, 0, 1, 0, -1, 0, 0)

    def put(stem, color, xyz, rot=identity):
        return panel.add(stem, color=color, pose=Pose(tuple(rot), tuple(xyz)))

    # The rear frame connects all four backing plates.
    put('3029', 15, (0, 0, 0))
    put('3029', 15, (0, 0, -80))
    put('3029', 15, (0, 0, -160))
    put('3029', 15, (0, 0, -240))
    put('6111', 15, (0, 8, -270))
    put('2465', 15, (110, 8, -120), quarter)
    put('2465', 15, (-110, 8, -120), quarter)

    # Red surround
    put('26603', 4, (-30, -8, 20))
    put('26603', 4, (30, -8, 20))
    put('43723', 4, (90, -8, 20), quarter)
    put('43723', 4, (-100, -8, 10), half)
    put('63864', 4, (90, -8, -10), half)
    put('63864', 4, (-70, -8, 10), quarter)
    put('87079', 4, (-100, -8, -60), quarter)
    put('87079', 4, (100, -8, -60), quarter)
    put('63864', 4, (-110, -8, -130), quarter)
    put('63864', 4, (110, -8, -130), quarter)
    put('3031', 4, (-60, -8, -220))
    put('3031', 4, (60, -8, -220))
    put('3023b', 4, (-110, -8, -260), quarter)
    put('3023b', 4, (110, -8, -260), quarter)
    put('63864', 4, (110, -8, -210), quarter)
    put('63864', 4, (-110, -8, -210), quarter)
    put('4477', 4, (0, -8, -270))

    # Helmet crown
    put('30565', 15, (-60, -16, -20), half)
    put('30565', 15, (60, -16, -20), quarter)
    # Crown upper surface
    put('30565', 15, (-40, -24, -20), half)
    put('30565', 15, (40, -24, -20), quarter)
    # Brow foundation
    put('3832', 15, (0, -16, -80), half)
    # Visor surface
    put('87079', 0, (-40, -24, -100))
    put('87079', 0, (40, -24, -100))
    # Cheek backing
    put('11212', 71, (-30, -16, -170), half)
    put('11212', 71, (30, -16, -170), half)
    # Black cheek outline
    put('65429', 0, (80, -24, -180))
    put('65426', 0, (-80, -24, -180))
    # Nose support
    put('3020', 19, (0, -24, -140))
    # Raised nose
    put('43722', 15, (-30, -32, -120), reverse_quarter)
    put('43722', 15, (-30, -32, -160), quarter)
    put('43723', 15, (30, -32, -120), quarter)
    put('43723', 15, (30, -32, -160), reverse_quarter)
    # Lower face support
    put('3795', 15, (0, -24, -220))
    # Lower face
    put('41769', 15, (-40, -32, -200), reverse_quarter)
    put('41769', 15, (-40, -32, -240), quarter)
    put('41770', 15, (40, -32, -200), quarter)
    put('41770', 15, (40, -32, -240), reverse_quarter)
    # Chin edge
    put('24299', 15, (-60, -24, -260), half)
    put('24307', 15, (60, -24, -260), half)
    put('87079', 15, (0, -24, -260))
    # Chin base
    put('3666', 15, (-60, -16, -270))
    put('3666', 15, (60, -16, -270))
    # Stand bracket
    put('4477', 15, (0, 8, 30))
    # Concealed supports use wide plates instead of several small layers.
    put('3020', 19, (0, -16, -220))
    put('3666', 71, (0, -8, -70))
    put('3666', 71, (0, -8, -10))
    put('6636', 15, (0, -24, -70))
    put('3020', 19, (0, -8, -160))

    # Broad cheek guards and a continuous white mouth surround.
    put('3023b', 4, (90, -8, -120), quarter)
    put('3023b', 4, (-90, -8, -120), quarter)
    put('43722', 15, (100, -16, -130), half)
    put('43723', 15, (-100, -16, -130), half)
    put('43723', 15, (90, -16, -240), quarter)
    put('43722', 15, (-90, -16, -240), reverse_quarter)
    put('3795', 15, (0, -24, -180))

    put('3176', 15, (100, -16, -200), half)
    put('3176', 15, (-100, -16, -200), half)
    put('98138', 71, (70, -40, -230))

    put('11477', 15, (110, -16, -200), half)
    put('11477', 15, (-110, -16, -200), half)

    # Folding rear stand: the hinge pair, two long axles, and U-shaped foot.
    put('44301a', 15, (30.0, 16.0, 20.0), (0.0, 0.0, 1.0, 0.0, 1.0, 0.0, -1.0, 0.0, 0.0))
    put('44301a', 15, (-30.0, 16.0, 20.0), (0.0, 0.0, 1.0, 0.0, 1.0, 0.0, -1.0, 0.0, 0.0))
    put('25214', 15, (30.0, 187.7, -179.7), (1.0, 0.0, 0.0, 0.0, sqrt(0.5), -sqrt(0.5), 0.0, sqrt(0.5), sqrt(0.5)))
    put('32062', 4, (0.0, 187.7, -179.7), (1.0, 0.0, 0.0, 0.0, sqrt(0.5), -sqrt(0.5), 0.0, sqrt(0.5), sqrt(0.5)))
    put('25214', 15, (-30.0, 187.7, -179.7), (0.0, 0.0, 1.0, sqrt(0.5), sqrt(0.5), 0.0, -sqrt(0.5), sqrt(0.5), 0.0))
    put('23948', 71, (30.0, 102.86, -94.86), (0.0, 0.0, 1.0, sqrt(0.5), sqrt(0.5), 0.0, -sqrt(0.5), sqrt(0.5), 0.0))
    put('23948', 71, (-30.0, 102.86, -94.86), (0.0, 0.0, 1.0, sqrt(0.5), sqrt(0.5), 0.0, -sqrt(0.5), sqrt(0.5), 0.0))
    put('30553', 15, (30.0, 25.1, -17.1), (-1.0, 0.0, 0.0, 0.0, sqrt(0.5), sqrt(0.5), 0.0, sqrt(0.5), -sqrt(0.5)))
    put('30553', 15, (-30.0, 25.1, -17.1), (-1.0, 0.0, 0.0, 0.0, sqrt(0.5), sqrt(0.5), 0.0, sqrt(0.5), -sqrt(0.5)))

    model = Assembly("Stormtrooper display")
    model.add(panel, pose=spin((1, 0, 0), 60))
    return model


if __name__ == "__main__":
    model = build()
    check(model)
    model.write("model.mpd")
