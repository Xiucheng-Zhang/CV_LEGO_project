"""Reduced-piece First Order Stormtrooper display plaque."""
from brickagent import Assembly, Pose, ID, UP, spin, connectors, compatible


def build():
    panel = Assembly("Stormtrooper relief")
    placed = []

    def put(stem, colour, pos, rot=(1,0,0,0,1,0,0,0,1)):
        pose = Pose(rot, pos)
        # Seat on a matching connector whenever one is already present.
        for kind, targets in (("hole", ("stud", "open")), ("stud", ("hole",))):
            for source in connectors(stem, kind):
                point = pose(source.at)
                for parent in placed:
                    for target_kind in targets:
                        for target in getattr(parent, target_kind):
                            if sum((a-b)**2 for a,b in zip(point,target.at)) < 1e-8 and compatible(target,source):
                                item = panel.attach(stem, to=target, by=(kind,source.index), orient=Pose(rot), color=colour)
                                placed.append(item)
                                return item
        item = panel.add(stem, pose=pose, color=colour)
        placed.append(item)
        return item

    # White backing and reinforcing frame
    put('3029', 15, (0, 0, 0))
    put('3029', 15, (0, 0, -80))
    put('3029', 15, (0, 0, -160))
    put('3029', 15, (0, 0, -240))
    put('6111', 15, (0, 8, -270))
    put('2465', 15, (110, 8, -120), (0, 0, -1, 0, 1, 0, 1, 0, 0))
    put('2465', 15, (-110, 8, -120), (0, 0, -1, 0, 1, 0, 1, 0, 0))
    put('3710', 71, (0, 8, 10))
    put('44301a', 15, (30, 16, 20), (0, 0, 1, 0, 1, 0, -1, 0, 0))
    put('44301a', 15, (-30, 16, 20), (0, 0, 1, 0, 1, 0, -1, 0, 0))
    put('2654a', 15, (100, 32, -260), (0, 0, -1, 0, 1, 0, 1, 0, 0))
    put('2654a', 15, (-100, 32, -260), (0, 0, -1, 0, 1, 0, 1, 0, 0))

    # Red background
    put('26603', 4, (-30, -8, 20))
    put('26603', 4, (30, -8, 20))
    put('43723', 4, (90, -8, 20), (0, 0, -1, 0, 1, 0, 1, 0, 0))
    put('43723', 4, (-100, -8, 10), (-1, 0, 0, 0, 1, 0, 0, 0, -1))
    put('63864', 4, (90, -8, -10), (-1, 0, 0, 0, 1, 0, 0, 0, -1))
    put('63864', 4, (-70, -8, 10), (0, 0, -1, 0, 1, 0, 1, 0, 0))
    put('87079', 4, (-100, -8, -60), (0, 0, -1, 0, 1, 0, 1, 0, 0))
    put('87079', 4, (100, -8, -60), (0, 0, -1, 0, 1, 0, 1, 0, 0))
    put('63864', 4, (-110, -8, -130), (0, 0, -1, 0, 1, 0, 1, 0, 0))
    put('63864', 4, (110, -8, -130), (0, 0, -1, 0, 1, 0, 1, 0, 0))
    put('63864', 4, (110, -8, -210), (0, 0, -1, 0, 1, 0, 1, 0, 0))
    put('63864', 4, (-110, -8, -210), (0, 0, -1, 0, 1, 0, 1, 0, 0))
    put('3023b', 4, (-110, -8, -260), (0, 0, -1, 0, 1, 0, 1, 0, 0))
    put('3023b', 4, (110, -8, -260), (0, 0, -1, 0, 1, 0, 1, 0, 0))
    put('3031', 4, (-60, -8, -220))
    put('3031', 4, (60, -8, -220))
    put('4477', 4, (0, -8, -270))

    # Crown and forehead
    put('3666', 71, (0, -8, -10))
    put('3034', 3, (0, -8, -80))
    put('3832', 15, (0, -16, -80), (-1, 0, 0, 0, 1, 0, 0, 0, -1))
    put('30565', 15, (-60, -16, -20), (-1, 0, 0, 0, 1, 0, 0, 0, -1))
    put('30565', 15, (60, -16, -20), (0, 0, -1, 0, 1, 0, 1, 0, 0))
    put('87079', 15, (0, -16, -20), (0, 0, -1, 0, 1, 0, 1, 0, 0))

    # Black visor
    put('51739', 0, (-60, -24, -100))
    put('51739', 0, (60, -24, -100))
    put('87079', 0, (-40, -32, -100))
    put('87079', 0, (40, -32, -100))

    put("3795", 15, (0, -8, -140))
    put("24299", 15, (60, -16, -140))
    put("24307", 15, (-60, -16, -140))

    # Nose supports
    put('3020', 19, (0, -16, -140))
    put('3020', 19, (0, -24, -140), (0, 0, -1, 0, 1, 0, 1, 0, 0))
    put('3020', 19, (0, -32, -140))

    # Angular nose
    put('43722', 15, (-30, -40, -120), (0, 0, 1, 0, 1, 0, -1, 0, 0))
    put('43722', 15, (-30, -40, -160), (0, 0, -1, 0, 1, 0, 1, 0, 0))
    put('43723', 15, (30, -40, -120), (0, 0, -1, 0, 1, 0, 1, 0, 0))
    put('43723', 15, (30, -40, -160), (0, 0, 1, 0, 1, 0, -1, 0, 0))

    put("3023b", 4, (90, -8, -120), (0,0,-1,0,1,0,1,0,0))
    put("3023b", 4, (-90, -8, -120), (0,0,-1,0,1,0,1,0,0))

    # Cheek outline
    put('43722', 15, (100, -16, -130), (-1, 0, 0, 0, 1, 0, 0, 0, -1))
    put('43723', 15, (-100, -16, -130), (-1, 0, 0, 0, 1, 0, 0, 0, -1))
    put('87079', 0, (60, -24, -160))
    put('87079', 0, (-60, -24, -160))

    # Lower helmet and mouth
    put('87079', 0, (0, -8, -220), (0, 0, -1, 0, 1, 0, 1, 0, 0))
    put('43723', 15, (90, -16, -240), (0, 0, -1, 0, 1, 0, 1, 0, 0))
    put('43722', 15, (-90, -16, -240), (0, 0, 1, 0, 1, 0, -1, 0, 0))
    put('4477', 15, (0, -16, -270))
    put('87079', 15, (0, -24, -260))
    put('3795', 15, (0, -16, -200))
    put("3020", 19, (0, -24, -200))
    put('41769', 15, (-40, -32, -180), (0, 0, 1, 0, 1, 0, -1, 0, 0))
    put('41769', 15, (-40, -32, -220), (0, 0, -1, 0, 1, 0, 1, 0, 0))
    put('41770', 15, (40, -32, -180), (0, 0, -1, 0, 1, 0, 1, 0, 0))
    put('41770', 15, (40, -32, -220), (0, 0, 1, 0, 1, 0, -1, 0, 0))

    put("30565", 15, (80, -24, -220))
    put("30565", 15, (-80, -24, -220), (0,0,1,0,1,0,-1,0,0))

    # Dark mouth opening and the small grey cheek detail.
    put("6636", 0, (0, -16, -230))
    put("98138", 71, (70, -40, -210))

    # Locked rear easel: two axle legs joined by a rounded U-shaped foot.
    hinges = [p for p in placed if p.what == "44301a"]
    arms = []
    arm_orientation = spin((1, 0, 0), 45) @ spin(UP, 180)
    for hinge in hinges:
        arm = panel.attach("30553", to=hinge.hinge[0], by=("hinge", 0), orient=arm_orientation, color="white")
        arms.append(arm)
    axle_orientation = spin((1, 0, 0), 45) @ spin(UP, -90)
    axles = []
    for arm in arms:
        axles.append(panel.attach("23948", to=arm.cross[0], by=("axle", 0), orient=axle_orientation, slide=-100, color="light bluish grey"))
    # The elbow origins sit 120 LDU beyond the axle centres.
    for i, axle in enumerate(axles):
        elbow_rot = spin((1,0,0),45) @ (ID if i == 0 else spin(UP,-90))
        panel.attach("25214", to=axle.axle[0], by=("cross", 1 if i == 0 else 0), orient=elbow_rot, slide=-102, color="white")
    elbows = [p for p in panel.children if p.what == "25214"]
    panel.attach("32062", to=elbows[0].cross[0], by=("axle",0), orient=spin((1,0,0),45), slide=12, color="red")
    model = Assembly("Stormtrooper display")
    model.add(panel, pose=spin((1,0,0),60))
    return model


if __name__ == "__main__":
    from brickagent import check
    check(build())
