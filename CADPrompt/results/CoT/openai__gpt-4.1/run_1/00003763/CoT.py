import cadquery as cq

# Dimensions
d1 = 0.192096  # Diameter of first cylinder
h1 = 0.248985  # Height of first cylinder
d2 = 0.13302   # Diameter of second cylinder
h2 = 0.220645  # Height of second cylinder
d3 = 0.250707  # Diameter of third cylinder
h3 = 0.070261  # Height of third cylinder
d_cut = 0.098666 # Diameter of cut-out
h_total = h1 + h2 + h3  # Total height for the cut-out

# Start with first (bottom) cylinder
result = cq.Workplane("XY").circle(d1 / 2).extrude(h1)

# Second (middle) cylinder on top of the first
result = result.union(
    cq.Workplane("XY")
      .workplane(offset=h1)
      .circle(d2 / 2)
      .extrude(h2)
)

# Third (top) cylinder on top of the second
result = result.union(
    cq.Workplane("XY")
      .workplane(offset=h1 + h2)
      .circle(d3 / 2)
      .extrude(h3)
)

# Cut-out: through all assembled cylinders (centered)
result = result.cut(
    cq.Workplane("XY")
      .circle(d_cut / 2)
      .extrude(h_total)
)

# Export to STL
result.val().exportStl("CoT.stl")