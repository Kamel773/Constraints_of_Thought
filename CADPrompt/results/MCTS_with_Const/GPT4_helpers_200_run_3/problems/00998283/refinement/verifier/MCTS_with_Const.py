import cadquery as cq
base_length = 0.3
top_length = 0.225
height = 0.1875
extrusion = 0.75
base_y = -height / 2
top_y = height / 2
base_x1 = -base_length / 2
base_x2 = base_length / 2
top_x1 = -top_length / 2
top_x2 = top_length / 2
points = [
    (base_x1, base_y),
    (base_x2, base_y),
    (top_x2, top_y),
    (top_x1, top_y)
]
result = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(extrusion)
)
result.val().exportStl("MCTS_with_Const.stl")
