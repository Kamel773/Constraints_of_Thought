import cadquery as cq

bottom_width = 0.767871
top_width = 1.04978
height = 0.576632
length = 0.012814

b2 = bottom_width / 2
b1 = top_width / 2
h2 = height / 2

points = [
    (-b2, -h2),
    (b2, -h2),
    (b1, h2),
    (-b1, h2)
]

profile = cq.Workplane("XY").polyline(points).close()
solid = profile.extrude(length, both=True)
solid = solid.rotate((0, 0, 0), (1, 0, 0), 90)
solid.val().exportStl("MCTS_with_CoT.stl")