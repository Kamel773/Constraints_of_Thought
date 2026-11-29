import cadquery as cq

length = 0.058594
width = 0.75
height = 0.216797
fillet_radius = height - 0.1875

half_l = length / 2
half_w = width / 2

rect_pts = [(-half_l, -half_w), (half_l, -half_w), (half_l, half_w), (-half_l, half_w)]

wp = cq.Workplane("XY")
sketch = wp.polyline(rect_pts).close()

# Fillet the two corners on the bottom edge (y == -half_w)
sketch = sketch.vertices("<Y==-{:.6f}>".format(-half_w)).fillet(fillet_radius)

result = sketch.extrude(height)

result.val().exportStl("MCTS_with_Const.stl")