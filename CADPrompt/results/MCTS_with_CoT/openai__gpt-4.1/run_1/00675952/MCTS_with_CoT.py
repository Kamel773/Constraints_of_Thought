import cadquery as cq
base_length = 1.49593
top_length = 0.910569
height = 0.382114
x_shift = 0.026423
extrude_width = 0.589754
y_top = height / 2
y_bottom = -height / 2
x_left_base = -base_length / 2
x_right_base = base_length / 2
x_left_top = -top_length / 2
x_right_top = top_length / 2
pts = [
    (x_left_base, y_bottom),
    (x_right_base, y_bottom),
    (x_right_top, y_top),
    (x_left_top, y_top)
]
pts_shifted = [(x + x_shift, y) for (x, y) in pts]
result = (
    cq.Workplane("XY")
    .polyline(pts_shifted)
    .close()
    .extrude(extrude_width)
)
result.val().exportStl("MCTS_with_CoT.stl")