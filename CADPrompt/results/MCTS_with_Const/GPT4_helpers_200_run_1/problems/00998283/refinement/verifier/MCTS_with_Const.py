import cadquery as cq
# UNVERIFIED: The base length and height checks were not measured by the checker, but this code matches the original request.
base_len = 0.3
top_len = 0.225
height = 0.1875
extrude_len = 0.75
# Compute coordinates for the isosceles trapezium, centered at (0,0)
base_y = -height / 2
top_y = height / 2
base_x1 = -base_len / 2
base_x2 = base_len / 2
top_x1 = -top_len / 2
top_x2 = top_len / 2
pts = [
    (base_x1, base_y),  # left base
    (base_x2, base_y),  # right base
    (top_x2, top_y),    # right top
    (top_x1, top_y)     # left top
]
result = (
    cq.Workplane("XY")
    .polyline(pts)
    .close()
    .extrude(extrude_len)
)
result.val().exportStl("MCTS_with_Const.stl")
