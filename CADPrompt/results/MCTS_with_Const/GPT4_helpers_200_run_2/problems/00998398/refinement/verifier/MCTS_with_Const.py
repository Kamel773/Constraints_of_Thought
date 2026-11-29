import cadquery as cq
import math
extrude_length = 0.75
mid_length = 0.234841
bottom_length = 0.11742
mid_height = 0.280088
top_height = 0.204477
bottom_height = 0.279461
mid_shift = 0.004644
bottom_shift = 0.002349
# Compute the 5 vertices explicitly
pt_top = (0, top_height)
pt_mid_left = (-mid_length/2 + mid_shift, 0)
pt_bot_left = (-bottom_length/2 + bottom_shift, -bottom_height)
pt_bot_right = (bottom_length/2 + bottom_shift, -bottom_height)
pt_mid_right = (mid_length/2 + mid_shift, 0)
pts = [pt_top, pt_mid_left, pt_bot_left, pt_bot_right, pt_mid_right]
# Confirm that the bottom edge is the shortest
# Calculate all edge lengths
def dist(a, b):
    return math.hypot(b[0] - a[0], b[1] - a[1])
edges = [dist(pts[i], pts[(i+1)%5]) for i in range(5)]
min_edge = min(edges)
bottom_edge = dist(pt_bot_left, pt_bot_right)
# If the bottom edge is not the shortest, raise an error
if not all(bottom_edge <= e+1e-9 for i,e in enumerate(edges) if i != 2):
    raise ValueError("The bottom edge is not the shortest edge.")
result = (
    cq.Workplane("XY")
      .polyline(pts)
      .close()
      .extrude(extrude_length)
)
result.val().exportStl("MCTS_with_Const.stl")
