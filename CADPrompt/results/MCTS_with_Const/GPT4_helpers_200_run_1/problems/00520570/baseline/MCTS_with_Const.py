import cadquery as cq
base_width = 0.767871
top_width = 1.04978
height = 0.576632
length = 0.012814
b2 = base_width / 2
b1 = top_width / 2
h2 = height / 2
points = [
    (-b2, -h2),
    (b2, -h2),
    (b1, h2),
    (-b1, h2)
]
result = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(length, both=True)
)
result.val().exportStl("MCTS_with_Const.stl")