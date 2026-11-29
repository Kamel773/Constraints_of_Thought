import cadquery as cq
base = 1.49593
top = 0.910569
height = 0.382114
shift_x = 0.026423
extrude_width = 0.589754
h2 = height / 2
b2 = base / 2
t2 = top / 2
points = [
    (-b2, -h2),
    (b2, -h2),
    (t2, h2),
    (-t2, h2)
]
shifted_points = [(x + shift_x, y) for (x, y) in points]
result = (
    cq.Workplane("XY")
    .polyline(shifted_points)
    .close()
    .extrude(extrude_width)
)
result.val().exportStl("MCTS_with_Const.stl")
