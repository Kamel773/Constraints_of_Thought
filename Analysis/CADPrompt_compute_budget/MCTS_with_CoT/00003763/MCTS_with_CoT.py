import cadquery as cq
# Dimensions
h1 = 0.248985  # height of first cylinder
h2 = 0.220645  # height of second cylinder
d1 = 0.192096  # diameter of first cylinder
d2 = 0.13302   # diameter of second cylinder
h3 = 0.070261  # height of third cylinder
d3 = 0.250707  # diameter of third cylinder
cutout_d = 0.098666  # diameter of through cutout
cutout_h = h1 + h2 + h3  # total height: 0.539891
# First cylinder (main base), at Z=0
base = cq.Workplane("XY").circle(d1/2).extrude(h1)
# Second cylinder, attaches to base's bottom (Z=0), extends negative Z
second = cq.Workplane("XY").circle(d2/2).extrude(-h2)
# Third cylinder, attaches to second's bottom (Z= -h2), extends further negative Z
third = cq.Workplane("XY").workplane(offset=-(h2)).circle(d3/2).extrude(-h3)
# Combine all cylinders
result = base.union(second).union(third)
# Central cutout, centered, passes through all stacked cylinders
result = result.cut(cq.Workplane("XY").circle(cutout_d/2).extrude(cutout_h))
result.val().exportStl("MCTS_with_CoT.stl")