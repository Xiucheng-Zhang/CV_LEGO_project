"""Shell tanker: tractor unit and tank trailer, rebuilt with 76 of the original's 101 pieces.

Every kept piece sits at its original pose on the stud grid. Left out: the six tyres (their
collider always overlaps the built-in wheels of the 2x2 wheel holders), the hose reel and its
side post, the hinged mud flap under the trailer, the steering wheel, one grille plate, and
chassis plates hidden inside the model.
"""
from brickagent import Assembly, Pose

# (part, color, (x, y, z) in LDU, row-major rotation)
I = (1, 0, 0, 0, 1, 0, 0, 0, 1)        # identity
R180 = (-1, 0, 0, 0, 1, 0, 0, 0, -1)   # half turn about the vertical
QL = (0, 0, 1, 0, 1, 0, -1, 0, 0)      # quarter turn: long axis along Z
QR = (0, 0, -1, 0, 1, 0, 1, 0, 0)      # opposite quarter turn

PIECES = [
    # Tractor: chassis, wheels and fifth-wheel turntable
    ("3020", "black", (70, -40, -60), QL),
    ("3020", "black", (70, -40, 40), QL),
    ("4081a", "black", (60, -40, -10), QL),
    ("4081a", "black", (80, -40, -10), QR),
    ("3062b", "yellow", (100, -38, 16), (1, 0, 0, 0, 0, 1, 0, -1, 0)),
    ("3062b", "yellow", (40, -38, 16), (1, 0, 0, 0, 0, 1, 0, -1, 0)),
    ("3034", "black", (70, -48, -20), QL),
    ("122c01", "black", (70, -32, -60), R180),
    ("122c01", "black", (70, -32, 60), R180),
    ("3787", "black", (70, -64, 60), I),
    ("3680c01", "black", (70, -64, 60), I),
    # Tractor: cab base, bumper, grille and headlights
    ("4211", "red", (70, -64, -60), I),
    ("3710", "red", (70, -64, -90), I),
    ("3023b", "red", (40, -64, -20), QL),
    ("3023b", "red", (100, -64, -20), QL),
    ("3023b", "black", (70, -72, -90), R180),
    ("4175", "black", (70, -88, -90), I),
    ("4070", "white", (40, -88, -90), I),
    ("4070", "white", (100, -88, -90), I),
    ("3024", "trans yellow", (40, -78, -104), (0, 0, 1, 1, 0, 0, 0, 1, 0)),
    ("3024", "trans yellow", (100, -78, -104), (0, 0, 1, 1, 0, 0, 0, 1, 0)),
    # Tractor: cab walls, Shell doors, windscreen and roof
    ("3010", "white", (70, -88, -10), I),
    ("3822p60", "white", (100, -88, -70), I),
    ("3821p60", "white", (40, -88, -70), I),
    ("3823", "trans clear", (70, -136, -70), I),
    ("4213", "white", (70, -144, -40), I),
    ("4214", "white", (70, -136, -10), I),
    # Trailer: chassis, rear axle and tail lights
    ("3832", "black", (70, -47, 240), QL),
    ("3787", "black", (70, -63, 280), I),
    ("3022", "black", (70, -39, 280), I),
    ("122c01", "black", (70, -31, 280), R180),
    ("4081a", "black", (60, -55, 330), QL),
    ("4081a", "black", (80, -55, 330), QR),
    ("3024", "trans red", (100, -53, 340), (1, 0, 0, 0, 0, 1, 0, -1, 0)),
    ("3024", "trans red", (40, -53, 340), (1, 0, 0, 0, 0, 1, 0, -1, 0)),
    ("3795", "yellow", (70, -71, 100), QL),
    ("3020", "yellow", (70, -71, 280), QL),
    ("3023b", "yellow", (70, -71, 330), R180),
    ("3010", "yellow", (80, -71, 200), QL),
    # Trailer: yellow lower tank (inverted slopes)
    ("3660b", "yellow", (80, -95, 160), QR),
    ("3660b", "yellow", (60, -95, 320), QL),
    ("3660b", "yellow", (60, -95, 280), QL),
    ("3665a", "yellow", (60, -95, 250), QL),
    ("3665a", "yellow", (60, -95, 50), QL),
    ("3660b", "yellow", (60, -95, 80), QL),
    ("3660b", "yellow", (60, -95, 120), QL),
    ("3665a", "yellow", (80, -95, 50), QR),
    ("3660b", "yellow", (80, -95, 80), QR),
    ("3660b", "yellow", (80, -95, 120), QR),
    ("3660b", "yellow", (80, -95, 280), QR),
    ("3660b", "yellow", (80, -95, 320), QR),
    ("3660b", "yellow", (80, -95, 200), QR),
    ("3660b", "yellow", (80, -95, 240), QR),
    # Trailer: red stripe
    ("3460", "red", (100, -103, 120), QR),
    ("3460", "red", (40, -103, 120), QR),
    ("3666", "red", (100, -103, 260), QR),
    ("3666", "red", (40, -103, 260), QR),
    ("3710", "red", (70, -103, 330), I),
    ("3023b", "red", (70, -103, 50), R180),
    # Trailer: white tank walls, sloped roof and hatches
    ("3010", "white", (70, -127, 50), R180),
    ("3001", "white", (70, -127, 200), I),
    ("3009", "white", (100, -127, 120), QR),
    ("3009", "white", (40, -127, 120), QR),
    ("3009", "white", (100, -127, 280), QR),
    ("3009", "white", (40, -127, 280), QR),
    ("3004", "white", (70, -127, 330), I),
    ("3037", "white", (80, -151, 80), QR),
    ("3037", "white", (60, -151, 80), QL),
    ("3037", "white", (80, -151, 160), QR),
    ("3037", "white", (60, -151, 160), QL),
    ("3037", "white", (80, -151, 300), QR),
    ("3037", "white", (60, -151, 300), QL),
    ("3038", "white", (80, -151, 230), QR),
    ("3038", "white", (60, -151, 230), QL),
    ("4032a", "black", (70, -159, 260), QL),
    ("4032a", "black", (70, -159, 120), QL),
]


def build():
    model = Assembly("shell_tanker")
    for part, color, at, rot in PIECES:
        model.add(part, pose=Pose(rot=tuple(float(v) for v in rot), t=at), color=color)
    return model


if __name__ == "__main__":
    from brickagent import check, connections, parts, view
    m = build()
    print(len(parts(m)), "parts;", len(connections(m).components), "component(s)")
    check(m)
    view(m, "preview.png")
