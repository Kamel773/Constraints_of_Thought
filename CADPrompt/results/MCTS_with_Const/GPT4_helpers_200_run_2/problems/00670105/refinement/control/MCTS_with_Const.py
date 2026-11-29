import cadquery as cq
rect_width = 0.477273
rect_height = 0.2727275
tri_base = 0.204545
prism_width = 0.75
half_rect_width = rect_width / 2
half_tri_base = tri_base / 2
triangle_height = tri_base / 2
pts = [
    (-half_rect_width, 0),
    (half_rect_width, 0),
    (half_rect_width, rect_height),
    (half_tri_base, rect_height),
    (0, rect_height + triangle_height),
    (-half_tri_base, rect_height),
    (-half_rect_width, rect_height)
]
result = cq.Workplane('XY').polyline(pts).close().extrude(prism_width)
result.val().exportStl("MCTS_with_Const.stl")