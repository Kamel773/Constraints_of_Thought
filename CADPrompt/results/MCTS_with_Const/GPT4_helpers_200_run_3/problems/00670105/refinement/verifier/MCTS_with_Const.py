import cadquery as cq

rect_length = 0.477273
rect_height = 0.2727275
tri_base = 0.204545
prism_width = 0.75

x0 = -rect_length / 2
x1 = rect_length / 2
y0 = 0
y1 = rect_height

tri_base_x0 = -tri_base / 2
tri_base_x1 = tri_base / 2
tri_base_y = y1

tri_height = (rect_length - tri_base) / 2
tri_apex_y = tri_base_y + tri_height

pts = [
    (x0, y0),
    (x1, y0),
    (x1, y1),
    (tri_base_x1, tri_base_y),
    (0, tri_apex_y),
    (tri_base_x0, tri_base_y),
    (x0, y1)
]

result = cq.Workplane("XY").polyline(pts).close().extrude(prism_width)
result.val().exportStl("MCTS_with_Const.stl")
