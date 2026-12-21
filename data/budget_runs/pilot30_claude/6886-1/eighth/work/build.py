from brickagent import Assembly, Pose, check

ID3 = (1, 0, 0, 0, 1, 0, 0, 0, 1)
TURN_Y = (0, 0, 1, 0, 1, 0, -1, 0, 0)       # quarter turn about the vertical
HALF_Y = (-1, 0, 0, 0, 1, 0, 0, 0, -1)      # half turn about the vertical
POD_L = (-1, 0, 0, 0, 0, 1, 0, 1, 0)        # side pod lying on its back, studs forward
POD_R = (0, 0, -1, -1, 0, 0, 0, 1, 0)
PANEL_L = (0, 0, -1, -1, 0, 0, 0, 1, 0)     # 1x2x3 panel lying along Z, studs forward
PANEL_R = (0, 0, 1, 1, 0, 0, 0, 1, 0)

# (part, colour, position in LDU, rotation)
LAYOUT = [
    # blue belly, tied together by a 1x8 spine plate
    ("3747a", "blue", (0, -24, -72), ID3),
    ("4854", "blue", (0, -24, -22), ID3),
    ("3460", "black", (-10, -32, -2), TURN_Y),
    # black nose
    ("4856", "black", (0, -48, -132), HALF_Y),
    ("4859", "black", (0, -56, -202), ID3),
    # canopy on a hinge, raised by a train window frame
    ("4033", "blue", (0, -104, 8), ID3),
    ("4315", "blue", (0, -112, 8), ID3),
    ("2507", "trans red", (0, -108, -6), ID3),
    # rear cross plate with two headlight bricks
    ("3034", "blue", (0, -40, 78), ID3),
    ("4070", "blue", (-50, -64, 88), ID3),
    ("4070", "blue", (50, -64, 88), ID3),
    # POLICE side pods on the headlight front studs
    ("2468p53", "black", (-50, -54, -54), POD_L),
    ("2468p54", "black", (50, -54, -54), POD_R),
    # POLICE rear-pod walls in the headlight back holes
    ("2362ap53", "black", (-50, -64, 98), PANEL_L),
    ("2362ap54", "black", (50, -64, 98), PANEL_R),
]


def build():
    model = Assembly("galactic peace keeper")
    for stem, colour, xyz, rot in LAYOUT:
        model.add(stem, pose=Pose(tuple(map(float, rot)), tuple(map(float, xyz))), color=colour)
    return model


if __name__ == "__main__":
    from brickagent import connections
    model = build()
    print(len(connections(model).components), "component(s)")
    check(model)
