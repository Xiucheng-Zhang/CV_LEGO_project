from brickagent import Assembly, at, spin, UP


def _corner():
    model = Assembly("pizza corner")
    T = "medium nougat"

    base = model.add("3036", pose=at(x=-1, y=0, z=2), color="black")

    # front wall (x in [0,1]) along Z
    model.add("15533", pose=at(x=0.5, y=-3, z=2) @ spin(UP, 90), color=T)
    model.add("98283", pose=at(x=0.5, y=-6, z=1) @ spin(UP, 90), color=T)
    sign_brick = model.add("11211", pose=at(x=0.5, y=-6, z=3) @ spin(UP, -90), color="red")

    # back wall (x in [1,2]) along Z
    model.add("15533", pose=at(x=1.5, y=-3, z=2) @ spin(UP, 90), color=T)
    model.add("98283", pose=at(x=1.5, y=-6, z=1) @ spin(UP, 90), color=T)
    model.add("98283", pose=at(x=1.5, y=-6, z=3) @ spin(UP, 90), color=T)

    roof = model.add("3795", pose=at(x=1, y=-7, z=2) @ spin(UP, 90), color="light bluish grey")

    # pizza sign on the shop front
    model.attach("4150p02", to=sign_brick.open[0], by=("hole", 0), color="yellow")

    # striped awning canopy over the front
    model.attach("11477", to=roof.stud.near((10.0, -56.0, 10.0)), by=("hole", 1),
                 orient=spin(UP, 90), color="green")
    model.attach("11477", to=roof.stud.near((10.0, -56.0, 90.0)), by=("hole", 1),
                 orient=spin(UP, 90), color="red")

    # patio: parasol and greenery
    post = model.attach("64644", to=base.stud.near((-60.0, 0.0, 40.0)), by=("tube", 0), color="black")
    model.attach("4740", to=post.open[0], by=("tube", 0), color="red")
    model.attach("33291", to=base.stud.near((-60.0, 0.0, 100.0)), by=("tube", 0), color="bright green")
    return model


def build():
    scene = Assembly("pizza corner shop")
    scene.add(_corner(), pose=spin(UP, 180))
    return scene


if __name__ == "__main__":
    import sys
    from brickagent import check, view
    m = build()
    if "--render" in sys.argv:
        view(m, "render.png")
    print(check(m))
