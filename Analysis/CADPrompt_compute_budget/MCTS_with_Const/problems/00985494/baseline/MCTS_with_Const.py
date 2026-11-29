import cadquery as cq

base_length = 0.495408
# base (bottom edge) width
top_length = 0.148743
# top (upper edge) width
height = 0.233091
# vertical distance between top and bottom edges
prism_width = 0.744939
# extrusion width

half_base = base_length / 2
half_top = top_length / 2
half_height = height / 2

trapezium_pts = [
    (-half_base, -half_height),
    (half_base, -half_height),
    (half_top, half_height),
    (-half_top, half_height)
]

result = (
    cq.Workplane("XY")
    .polyline(trapezium_pts)
    .close()
    .extrude(prism_width, both=True)
)

result.val().exportStl("MCTS_with_Const.stl")