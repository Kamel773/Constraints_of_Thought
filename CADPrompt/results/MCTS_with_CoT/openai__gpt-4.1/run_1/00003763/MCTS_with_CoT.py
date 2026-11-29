import cadquery as cq
# Dimensions
h1 = 0.248985  # First cylinder height
h2 = 0.220645  # Second cylinder height
h3 = 0.070261  # Third cylinder height
d1 = 0.192096  # First cylinder diameter
d2 = 0.13302   # Second cylinder diameter
d3 = 0.250707  # Third cylinder diameter
d_cut = 0.098666  # Cut-out diameter
total_height = h1 + h2 + h3  # 0.539891
# First cylinder (base)
result = cq.Workplane('XY').cylinder(h1, d1/2)
# Second cylinder (smaller, on base)
result = result.union(
    cq.Workplane('XY')
    .workplane(offset=-h2)
    .cylinder(h2, d2/2)
)
# Third cylinder (larger, on top of second)
result = result.union(
    cq.Workplane('XY')
    .workplane(offset=-(h2 + h3))
    .cylinder(h3, d3/2)
)
# Through cut-out, centered
result = result.cut(
    cq.Workplane('XY')
    .cylinder(total_height, d_cut/2)
)
result.val().exportStl("MCTS_with_CoT.stl")