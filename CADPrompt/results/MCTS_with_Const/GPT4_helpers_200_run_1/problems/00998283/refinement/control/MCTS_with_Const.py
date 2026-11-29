import cadquery as cq
base_len = 0.3
top_len = 0.225
height = 0.1875
extrude_len = 0.75
base_x1 = -base_len / 2
base_x2 = base_len / 2
top_x1 = -top_len / 2
top_x2 = top_len / 2
base_y = -height / 2
top_y = height / 2
pts = [
    (base_x1, base_y),
    (base_x2, base_y),
    (top_x2, top_y),
    (top_x1, top_y)
]
result = (
    cq.Workplane("XY")
    .polyline(pts)
    .close()
    .extrude(extrude_len)
)
result.val().exportStl("MCTS_with_Const.stl")
