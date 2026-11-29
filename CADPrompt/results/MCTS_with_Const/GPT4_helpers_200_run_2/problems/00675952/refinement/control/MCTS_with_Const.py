import cadquery as cq
base_length = 1.49593
_top_length = 0.910569
height = 0.382114
x_shift = 0.026423
extrude_width = 0.589754
half_base = base_length / 2
half_top = _top_length / 2
pts = [
    (-half_base, 0),
    (half_base, 0),
    (half_top, height),
    (-half_top, height)
]
pts_shifted = [(x + x_shift, y) for (x, y) in pts]
result = (
    cq.Workplane("XY")
    .polyline(pts_shifted)
    .close()
    .extrude(extrude_width)
)
result.val().exportStl("MCTS_with_Const.stl")