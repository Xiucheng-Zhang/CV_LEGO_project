"""Redesigned 'Bricktober Theater': a compact theater facade in <=17 pieces.

The original is a small theater/museum diorama: a grey terrace with green
hedges, a red carpet and two plants in front of a tan building with a dark
blue roof, crowned by a white marquee tower hung with round lights.
"""
from brickagent import Assembly, at, spin, UP, ID, move, parts


def build():
    m = Assembly("theater")

    base = m.add("3036", color="black")            # foundation (6x8 plate)

    def stud(x, z):
        return base.stud.near((x, 0, z))

    # ---------------- terrace (front, +Z) ----------------
    m.attach("3023b", to=stud(-50, 50), by=("hole", 0), color="green")      # hedge L
    m.attach("3023b", to=stud(50, 50), by=("hole", 0), color="green")       # hedge R
    m.attach("3069b", to=stud(-10, 50), by=("hole", 0), color="red")        # red carpet

    # ---------------- building (back) ----------------
    lower = [m.attach("98283", to=stud(x, -30), by=("hole", 0), color="dark tan")
             for x in (-40, 0, 40)]
    upper = [m.attach("98283", to=b.stud[0], by=("hole", 0), color="dark tan")
             for b in lower]
    m.attach("87079", to=upper[0].stud[0], by=("hole", 5), color="dark blue")
    m.attach("87079", to=upper[2].stud[1], by=("hole", 6), color="dark blue")

    # ---------------- white marquee tower with a column of lights ----------------
    t0 = m.attach("87087", to=stud(0, 10), by=("hole", 0), color="white")
    t1 = m.attach("87087", to=t0.stud[0], by=("hole", 0), color="white")
    m.attach("6141", to=t0.open[0], by=("tube", 0), color="trans yellow")
    m.attach("6141", to=t1.open[0], by=("tube", 0), color="trans yellow")
    m.attach("6091", to=t1.stud[0], by=("hole", 0), orient=spin(UP, 90), color="white")
    return m


if __name__ == "__main__":
    print("pieces", len(parts(build())))
