import cadquery as cq
import math
rect_length = 0.477273
rect_height = 0.2727275
tri_base = 0.204545
rect_x0 = -rect_length / 2
rect_x1 = rect_length / 2
rect_y0 = 0
rect_y1 = rect_height
tri_base_x0 = -tri_base / 2
tri_base_x1 = tri_base / 2
tri_side = rect_length / 2
tri_apex_height = math.sqrt(tri_side**2 - (tri_base/2)**2)
pts = [
    (rect_x0, rect_y0),
    (rect_x1, rect_y0),
    (rect_x1, rect_y1),
    (tri_base_x1, rect_y1),
    (0, rect_y1 + tri_apex_height),
    (tri_base_x0, rect_y1),
    (rect_x0, rect_y1),
    (rect_x0, rect_y0)
]
profile = cq.Workplane("XY").polyline(pts).close()
result = profile.extrude(0.75)
vertical_edges = result.edges("<Z").edges("|Y==%.6f" % rect_y1)
result = result.edges(vertical_edges.vals()).fillet(0.02)
result.val().exportStl("MCTS_with_CoT.stl")