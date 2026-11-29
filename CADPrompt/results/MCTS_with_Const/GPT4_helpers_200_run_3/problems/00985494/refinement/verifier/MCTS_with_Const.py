import cadquery as cq
base_length = 0.495408
top_length = 0.148743
trapezoid_height = 0.233091
extrude_width = 0.744939
b = base_length
a = top_length
h = trapezoid_height
y_bottom = -h/2
y_top = h/2
x_left_base = -b/2
x_right_base = b/2
x_left_top = -a/2
x_right_top = a/2
pts = [
    (x_left_base, y_bottom),
    (x_right_base, y_bottom),
    (x_right_top, y_top),
    (x_left_top, y_top)
]
result = (
    cq.Workplane("XY")
    .polyline(pts)
    .close()
    .extrude(extrude_width/2, both=True)
)
result.val().exportStl("MCTS_with_Const.stl")
