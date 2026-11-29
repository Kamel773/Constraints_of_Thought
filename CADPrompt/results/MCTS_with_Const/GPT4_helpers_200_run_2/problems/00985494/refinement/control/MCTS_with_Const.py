import cadquery as cq

base_len = 0.495408
top_len = 0.148743
trapezoid_height = 0.233091
prism_width = 0.744939

half_base = base_len / 2
half_top = top_len / 2
half_height = trapezoid_height / 2

pts = [
    (-half_base, -half_height),
    (half_base, -half_height),
    (half_top, half_height),
    (-half_top, half_height)
]

result = (
    cq.Workplane("XY")
    .polyline(pts)
    .close()
    .extrude(prism_width / 2, both=True)
)

result.val().exportStl("MCTS_with_Const.stl")
