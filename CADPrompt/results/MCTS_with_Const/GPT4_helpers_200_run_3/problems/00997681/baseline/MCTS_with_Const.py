import cadquery as cq
length = 0.058594
width = 0.75
height = 0.216797
fillet_radius = height - 0.1875
wp = cq.Workplane("XY")
half_l = length / 2
half_w = width / 2
rect_pts = [(-half_l, -half_w), (half_l, -half_w), (half_l, half_w), (-half_l, half_w)]
sketch = wp.polyline(rect_pts + [rect_pts[0]]).close()
solid = sketch.extrude(height)
# Identify the two corners on one longer edge (choose -width/2 edge)
top_face = solid.faces("<Z")
edge_selector = lambda e: all(abs(v.y + half_w) < 1e-6 for v in e.Vertices())
corners = [e for e in top_face.edges("|Z and <Y") if edge_selector(e)]
# If not found, try the bottom face (in case orientation flips)
if len(corners) != 2:
    bottom_face = solid.faces(">Z")
    corners = [e for e in bottom_face.edges("|Z and <Y") if edge_selector(e)]
result = solid.edges(cq.selectors.NearestToPointSelector((half_l, -half_w, 0))).fillet(fillet_radius)
result = result.edges(cq.selectors.NearestToPointSelector((-half_l, -half_w, 0))).fillet(fillet_radius)
result.val().exportStl("MCTS_with_Const.stl")