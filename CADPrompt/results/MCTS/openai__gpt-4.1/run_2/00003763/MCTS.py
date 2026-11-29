import cadquery as cq

# Dimensions
h1 = 0.248985  # Height of first (main) cylinder
h2 = 0.220645  # Height of second (middle) cylinder
h3 = 0.070261  # Height of third (top) cylinder
d1 = 0.192096  # Diameter of first cylinder
r1 = d1 / 2

d2 = 0.13302   # Diameter of second cylinder
r2 = d2 / 2

d3 = 0.250707  # Diameter of third cylinder
r3 = d3 / 2

hole_d = 0.098666
hole_r = hole_d / 2

# Build first (bottom) cylinder
result = cq.Workplane("XY").circle(r1).extrude(h1)

# Build second cylinder, aligned to base of first, concentric
# Move to top of first cylinder, then add second cylinder
result = result.union(
    cq.Workplane("XY")
    .circle(r2).extrude(h2)
    .translate((0, 0, h1))
)

# Build third cylinder, aligned to top face of second, concentric
# Move to top of second cylinder, then add third cylinder
result = result.union(
    cq.Workplane("XY")
    .circle(r3).extrude(h3)
    .translate((0, 0, h1 + h2))
)

# Total height for through-hole
total_height = h1 + h2 + h3

# Cut through-hole, centered on assembly
result = result.cut(
    cq.Workplane("XY")
    .circle(hole_r).extrude(total_height + 0.01)  # add small overshoot to ensure cut-through
)

# Export as STL
result.val().exportStl("MCTS.stl")