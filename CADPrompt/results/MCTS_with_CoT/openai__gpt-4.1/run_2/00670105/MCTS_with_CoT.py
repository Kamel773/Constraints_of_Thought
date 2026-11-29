import cadquery as cq
rect_length = 0.477273
rect_height = 0.2727275
tri_base = 0.204545
prism_width = 0.75
rect_x0 = -rect_length/2
rect_x1 = rect_length/2
rect_y0 = 0
rect_y1 = rect_height
tri_base_x0 = -tri_base/2
tri_base_x1 = tri_base/2
tri_base_y = rect_height
tri_apex_x = 0
tri_height = tri_base
tri_apex_y = rect_height + tri_height
p1 = (rect_x0, rect_y0)
p2 = (rect_x1, rect_y0)
p3 = (rect_x1, rect_y1)
p4 = (tri_base_x1, tri_base_y)
p5 = (tri_apex_x, tri_apex_y)
p6 = (tri_base_x0, tri_base_y)
p7 = (rect_x0, rect_y1)
points = [p1, p2, p3, p4, p5, p6, p7, p1]
result = cq.Workplane("XY").polyline(points).close().extrude(prism_width)
vertical_edges = result.edges("|Z")
def is_rect_triangle_edge(e):
    sp = e.startPoint()
    ep = e.endPoint()
    pairs = [(rect_x0, rect_y1), (rect_x1, rect_y1)]
    for (x, y) in pairs:
        if (abs(sp.x - x) < 1e-6 and abs(sp.y - y) < 1e-6) or (abs(ep.x - x) < 1e-6 and abs(ep.y - y) < 1e-6):
            return True
    return False
selected_edges = [e for e in vertical_edges.vals() if is_rect_triangle_edge(e)]
if selected_edges:
    result = result.edges().filter(lambda e: e in selected_edges).fillet(0.01)
result.val().exportStl("MCTS_with_CoT.stl")