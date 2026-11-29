import cadquery as cq
# Dimensions
h1 = 0.248985  # First cylinder height
h2 = 0.220645  # Second cylinder height
d1 = 0.192096  # First cylinder diameter
d2 = 0.13302   # Second cylinder diameter
h3 = 0.070261  # Third cylinder height
d3 = 0.250707  # Third cylinder diameter
cutout_d = 0.098666  # Cut-out diameter
cutout_h = h1 + h2 + h3  # Total height for cut-out
# First cylinder at origin
part = cq.Workplane("XY").circle(d1/2).extrude(h1)
# Second cylinder on base, centered
part = part.union(
    cq.Workplane("XY").circle(d2/2).extrude(h2).translate((0,0,-h2))
)
# Third cylinder on top of second cylinder, centered
part = part.union(
    cq.Workplane("XY").circle(d3/2).extrude(h3).translate((0,0,-(h2 + h3)))
)
# Cut-out through entire stack, centered
part = part.cut(
    cq.Workplane("XY").circle(cutout_d/2).extrude(cutout_h).translate((0,0,-(h2 + h3)))
)
part.val().exportStl("MCTS_with_CoT.stl")