"""143-piece Island Hopper using only the original part/color inventory.

The hull, wings, tail, and engine cowls retain their original proportions.
Cabin furniture and redundant supports are omitted. Each engine uses a
stud-mounted hub; the float supports are aligned to both attachment grids.
"""
from brickagent import Assembly, move, spin

# Grid-aligned structure, ordered from the hull upward.
# Columns: LDraw part, color, X/Y/Z in LDU, rotation about native +Y.
_STRUCTURE = """
50303      0    0    0 -110    0
3020       2 -140    0    0   90
3032       0    0    0    0  180
3020       2  140    0    0   90
50303      0    0    0  110  180
2626      15    0  -24 -140    0
3660b     15 -140  -24  -30    0
3660b     15  140  -24  -30    0
3003      15 -140  -24    0   90
3008      15  -50  -24    0   90
3008      15   50  -24    0   90
3003      15  140  -24    0   90
3660b     15 -140  -24   30  180
3660b     15  140  -24   30  180
2626      15    0  -24  140  180
50303      0    0  -32 -130    0
3795       4 -140  -32    0   90
3666      19  -50  -32    0   90
3666      19   50  -32    0   90
3795       4  140  -32    0   90
50303      0    0  -32  130  180
6564       4  -20  -56 -170    0
6565       4   20  -56 -170    0
6564       4  -40  -56 -110    0
3002       4    0  -56 -110  -90
6565       4   40  -56 -110    0
3004       4  -50  -56  -60   90
3004       4   50  -56  -60   90
3004       4  -50  -56   20   90
3004       4   50  -56   20   90
4287a      4  -50  -56   90  180
4287a      4   50  -56   90  180
3004       4  -30  -56  140   90
3004       4   30  -56  140   90
4856       4    0  -56  210    0
3023b      2    0  -56  230    0
3039       7    0  -64  210    0
3023b      7    0  -64  230    0
3068a      7    0  -64  260    0
3022      19    0  -72  220    0
3040b      4  -50  -80  -50    0
3040b      4   50  -80  -50    0
2377       4  -50  -80  -20   90
2377       4   50  -80  -20  -90
4864ap01   0 -150  -80    0   90
4864ap01   0 -130  -80    0  -90
4864ap01   0  130  -80    0   90
4864ap01   0  150  -80    0  -90
4287a      4  -50  -80   10   90
4287a      4   50  -80   10  -90
3008      15    0  -80   30    0
2377       4  -50  -80   60   90
2377       4   50  -80   60  -90
3004       4  -50  -80  100   90
3004       4   50  -80  100   90
2357       4  -30  -80  130  -90
2357       4   30  -80  130    0
3010       4  -30  -80  200   90
3010       4   30  -80  200   90
2437      40    0  -88  -90    0
30355      7 -280  -88    0   90
3795       4 -140  -88    0   90
3032       7  -80  -88    0   90
3032       7   80  -88    0   90
3795       4  140  -88    0   90
30356      7  280  -88    0  -90
3710       4    0  -88   30    0
2431       7  -50  -88  100   90
2431       7   50  -88  100   90
2431       7  -30  -88  160   90
4625       7   30  -88  160   90
3023b      7  -30  -88  220   90
3023b      7   30  -88  220   90
4856       4    0  -88  290    0
4625       7    0  -96  -90  180
2412b      6 -170  -96  -40  -90
2412b      6  170  -96  -40  -90
2431       7  -50  -96  -20   90
2431       7   50  -96  -20   90
30383      8 -180  -96  -10    0
3022      19 -220  -96    0   90
3022      19  220  -96    0   90
30383      8  180  -96   10  180
3460       8    0  -96   30    0
6232      14    0  -96  220  -90
3700       1    0  -96  250    0
3023b      2  -30  -96  260  -90
3023b      2   30  -96  260  -90
2413       7  -90  -96  320   90
2413       7   90  -96  320  -90
4213       7    0 -104  -60  180
3068a      7 -200 -104    0    0
3068a      7  200 -104    0    0
2431       7    0 -104   30    0
4070      15 -150 -112  -50    0
4070      15  150 -112  -50    0
2458       8 -110 -112  -40   90
3039       7  -90 -112  -40  -90
3039       7   90 -112  -40   90
2458       8  110 -112  -40  -90
3031       7    0 -112  -20  180
30365      0 -140 -112  -10  180
3039       7  -90 -112    0  -90
3039       7   90 -112    0   90
30365      0  140 -112   10    0
2458       8 -110 -112   40   90
3004       4  -90 -112   40   90
3004       4   90 -112   40   90
2458       8  110 -112   40  -90
2743       4 -150 -112   60  -90
2743       4 -130 -112   60  -90
2743       4  130 -112   60  -90
2743       4  150 -112   60  -90
32083      7    0 -112   80   90
4857       7    0 -112  160   90
3795       4 -140 -120    0   90
3795       4 -100 -120    0   90
2412b      6  -10 -120    0  -90
2412b      6   10 -120    0  -90
3795       4  100 -120    0   90
3795       4  140 -120    0   90
3039       7  -10 -120  220   90
3039       7   10 -120  220  -90
3037       7  -10 -120  280   90
3037       7   10 -120  280  -90
3039       7    0 -120  330  180
3068a      7    0 -128  240    0
2412b      6    0 -128  270  180
6239       0    0 -128  310    0
"""


def build():
    model = Assembly("Island Hopper - 143 pieces")
    engine_mounts = []
    for row in _STRUCTURE.splitlines():
        if not row.strip():
            continue
        part, color, x, y, z, angle = row.split()
        pose = move(float(x), float(y), float(z)) @ spin((0, 1, 0), float(angle))
        piece = model.add(part, color=int(color), pose=pose)
        if part == "4070":
            engine_mounts.append(piece)

    for mount in engine_mounts:
        # One round plate clears the headlight brick's recessed side stud.
        spacer = model.attach(
            "6141", to=mount.open[0], by=("tube", 0), color="light grey"
        )
        hub = model.attach(
            "4733", to=spacer.stud[0], by=("hole", 0),
            orient=spin((0, 0, 1), 45) @ spin((1, 0, 0), 90),
            color="light grey",
        )
        # Four radial cylinders preserve the distinctive engine silhouette.
        for stud in hub.open[1:]:
            model.attach("3062b", to=stud, by=("tube", 0), color="black")
        model.attach(
            "30332", to=hub.open[0], by=("hole", 1),
            orient=spin((0, 0, 1), -120), color="brown",
        )
    return model


if __name__ == "__main__":
    from brickagent import check

    model = build()
    check(model)
    model.write("model.mpd")
